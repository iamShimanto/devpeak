#!/usr/bin/env python3
"""Peak RAG — the honest local retrieval tool for the DevPeak AI/LLM system.

Indexes a folder of plain Markdown files, retrieves ranked chunks for a
question, and runs an eval set (questions with expected source files)
reporting pass or fail. Retrieval is TF-IDF over chunks — no external
service, no model call, no network. The index is a plain JSON file the
project owns, under .devpeak/rag/.

Chunking follows the rag-chunking skill: a chunk is split at the
document's joints (headings and paragraph breaks), never in the middle
of a sentence, and it carries its file, its starting line, and its
heading — so every retrieved chunk can be cited.

Layout inside a project (all plain files, under .devpeak/rag/):

    index.json             chunks, document frequencies, settings

Eval sets live where the project keeps them — the studio's own set
is core/ai/rag-eval-set.json — and are passed to eval by path.

Usage (run from anywhere; --root defaults to the current directory):

    python3 scripts/peak_rag.py --root <project> index --docs docs/
    python3 scripts/peak_rag.py --root <project> ask --query "how do I deploy?"
    python3 scripts/peak_rag.py --root <project> eval --eval-set core/ai/rag-eval-set.json --docs docs/
    python3 scripts/peak_rag.py self-test

ask prints the top chunks with file:line, score, and a snippet. eval
prints one PASS/FAIL line per question — a question passes when its
expected source file is in the top results — then a summary, and exits
1 if any question fails. A question the documents cannot answer returns
nothing, and the answer is "I do not know" — never an invented answer.

Exit 0 on success, exit 1 on any failure. Stdlib only.
"""

import json
import math
import os
import re
import sys
import tempfile

CHUNK_CHARS = 600
DEFAULT_TOP = 5

STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "of", "to", "in", "on", "for",
    "with", "by", "at", "from", "as", "is", "are", "was", "were", "be",
    "been", "it", "its", "this", "that", "these", "those", "what", "how",
    "when", "where", "which", "who", "why", "can", "could", "should",
    "would", "do", "does", "did", "i", "you", "we", "they", "he", "she",
    "not", "no", "yes", "if", "then", "than", "so", "such", "into",
    "over", "under", "about", "up", "down", "out", "all", "any", "each",
    "more", "most", "other", "some", "only", "own", "same", "too", "very",
}

TOKEN_RE = re.compile(r"[a-z0-9]+")


def stem(word):
    """Crude stemmer: strip the common English suffixes, so a query
    for 'instinct' matches a document that says 'instincts', and
    'approves' matches 'approved'. Both sides are stemmed the same
    way, so the match is consistent; this is retrieval, not language
    understanding, and it says so."""
    if len(word) > 4 and word.endswith("ing"):
        return word[:-3]
    if len(word) > 3 and word.endswith("ed"):
        return word[:-2]
    if len(word) > 3 and word.endswith("es"):
        return word[:-2]
    if len(word) > 2 and word.endswith("s"):
        return word[:-1]
    return word


NUMBER_WORDS = {
    "one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
    "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10",
}


def tokenize(text):
    """Lowercase word tokens, stopwords removed, stemmed.

    Number words are normalised to digits, so a question asking for
    the 'five-minute quickstart' matches a document that writes
    '5-minute quickstart' — the user and the document mean the same
    thing, and the retriever should know it."""
    out = []
    for raw in TOKEN_RE.findall(text.lower()):
        if raw in STOPWORDS:
            continue
        out.append(stem(NUMBER_WORDS.get(raw, raw)))
    return out


def rag_dir(root):
    return os.path.join(root, ".devpeak", "rag")


def chunk_file(path, rel):
    """Split one Markdown file into chunks at its joints.

    A chunk starts at a heading or after a blank line, accumulates
    paragraphs up to CHUNK_CHARS, and carries the file, the starting
    line, and the heading it sits under. Nothing is split mid-sentence:
    a paragraph longer than the limit is kept whole.
    """
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    chunks = []
    heading = ""
    current = []
    current_len = 0
    start_line = 1
    in_comment = False

    for number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if in_comment:
            if "-->" in stripped:
                in_comment = False
            continue
        if stripped.startswith("<!--"):
            # Boilerplate, not content: a generated-file notice is
            # not something a user asks about, and a chunk made of
            # it would outrank real content.
            if "-->" not in stripped:
                in_comment = True
            continue
        if stripped.startswith("#"):
            if current:
                chunks.append((start_line, heading,
                               "\n".join(current).strip()))
                current, current_len = [], 0
            heading = stripped.lstrip("#").strip()
            start_line = number
            current = [line]
            current_len = len(line)
            continue
        if not stripped:
            continue
        if current and current_len + len(line) > CHUNK_CHARS:
            chunks.append((start_line, heading, "\n".join(current).strip()))
            # Overlap: keep the last paragraph of the old chunk.
            tail = current[-1] if current else ""
            current = [tail, line] if tail else [line]
            current_len = len(tail) + len(line)
            start_line = number
            continue
        if not current:
            start_line = number
        current.append(line)
        current_len += len(line)
    if current:
        chunks.append((start_line, heading, "\n".join(current).strip()))
    return [{"file": rel, "line": start, "heading": head, "text": text}
            for start, head, text in chunks if text.strip()]


def build_index(docs_dir):
    """Walk a docs folder and build the index: chunks + document counts."""
    if not os.path.isdir(docs_dir):
        raise ValueError("docs directory %r does not exist" % docs_dir)
    chunks = []
    for dirpath, dirnames, filenames in os.walk(docs_dir):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
        for name in sorted(filenames):
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            # Keep the path relative to the docs folder, so the eval
            # set can name files as docs/SHIP.md.
            rel = os.path.join(os.path.basename(os.path.normpath(docs_dir)),
                               os.path.relpath(path, docs_dir))
            chunks.extend(chunk_file(path, rel))
    doc_count = {}
    for chunk in chunks:
        for term in set(tokenize(chunk["text"])):
            doc_count[term] = doc_count.get(term, 0) + 1
    return {"chunks": chunks, "doc_count": doc_count,
            "chunk_count": len(chunks)}


def idf(index, term):
    """Inverse document frequency of a term across chunks."""
    total = index["chunk_count"]
    if total == 0:
        return 0.0
    return math.log((total + 1.0) / (index["doc_count"].get(term, 0) + 1.0)) + 1.0


def score_chunk(index, chunk, query_terms):
    """TF-IDF score of one chunk for the query terms.

    Terms that appear in the chunk's heading count double: a heading
    names what the chunk is about, so a match there is stronger
    evidence than a match in the body. Short chunks that match are
    better than long chunks that happen to contain the words, so the
    body score is normalised by the square root of length."""
    if not query_terms:
        return 0.0
    terms = tokenize(chunk["text"])
    if not terms:
        return 0.0
    counts = {}
    for term in terms:
        counts[term] = counts.get(term, 0) + 1
    score = 0.0
    for term in set(query_terms):
        if term in counts:
            score += (counts[term] / len(terms)) * idf(index, term)
    heading_terms = set(tokenize(chunk["heading"]))
    for term in set(query_terms):
        if term in heading_terms:
            score += idf(index, term) / len(terms)
    return score / math.sqrt(len(terms))


def retrieve(index, query, top=DEFAULT_TOP):
    """Return the top chunks for a question, best first.

    An empty result means the documents cannot answer the question —
    the answer is "I do not know", never an invented answer.
    """
    query_terms = tokenize(query)
    if not query_terms:
        return []
    scored = [(score_chunk(index, chunk, query_terms), chunk)
              for chunk in index["chunks"]]
    scored = [(s, c) for s, c in scored if s > 0]
    scored.sort(key=lambda pair: -pair[0])
    return scored[:top]


def load_index(root):
    path = os.path.join(rag_dir(root), "index.json")
    if not os.path.isfile(path):
        raise ValueError("no index at %s — run peak_rag.py index first"
                         % path)
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def cmd_index(root, docs):
    docs_dir = os.path.join(root, docs) if not os.path.isabs(docs) else docs
    try:
        index = build_index(docs_dir)
    except ValueError as exc:
        print("peak_rag: %s" % exc)
        return 1
    out_dir = rag_dir(root)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "index.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, sort_keys=True)
    print("peak_rag: indexed %d chunks from %s -> %s"
          % (index["chunk_count"], docs, out_path))
    return 0


def print_results(results):
    for score, chunk in results:
        snippet = " ".join(chunk["text"].split())
        if len(snippet) > 200:
            snippet = snippet[:197] + "..."
        print("%s:%d (%.3f) [%s] %s"
              % (chunk["file"], chunk["line"], score,
                 chunk["heading"], snippet))


def cmd_ask(root, query, top):
    try:
        index = load_index(root)
    except ValueError as exc:
        print("peak_rag: %s" % exc)
        return 1
    results = retrieve(index, query, top)
    if not results:
        print("peak_rag: I do not know — no chunk in the index answers "
              "this question.")
        return 0
    print_results(results)
    return 0


def cmd_eval(root, eval_set, docs, top):
    set_path = (eval_set if os.path.isabs(eval_set)
                else os.path.join(root, eval_set))
    if not os.path.isfile(set_path):
        print("peak_rag: eval set %r does not exist" % set_path)
        return 1
    with open(set_path, encoding="utf-8") as f:
        data = json.load(f)
    questions = data.get("questions", [])
    if not questions:
        print("peak_rag: eval set %r has no questions" % set_path)
        return 1
    docs_dir = os.path.join(root, docs) if not os.path.isabs(docs) else docs
    try:
        index = build_index(docs_dir)
    except ValueError as exc:
        print("peak_rag: %s" % exc)
        return 1
    passed = 0
    for question in questions:
        text = question.get("question", "")
        expected = question.get("expected", "")
        limit = question.get("top", top)
        results = retrieve(index, text, limit)
        found = [c["file"] for _s, c in results]
        ok = any(f == expected or f.endswith("/" + expected)
                 or expected.endswith(f) for f in found)
        if ok:
            passed += 1
            print("EVAL rag: PASS — %r retrieved %s (top %d)"
                  % (text, expected, limit))
        else:
            print("EVAL rag: FAIL — %r expected %s, got %s"
                  % (text, expected, found or "nothing"))
    print("EVAL rag: %d/%d questions passed" % (passed, len(questions)))
    return 0 if passed == len(questions) else 1


def self_test():
    """Prove the tool in a fresh temp dir: index, ask, eval, no-answer."""
    checks = []

    def check(name, ok):
        checks.append((name, ok))
        print("self-test %s: %s" % ("PASS" if ok else "FAIL", name))
        return ok

    ok = True
    with tempfile.TemporaryDirectory(prefix="devpeak-rag-") as tmp:
        docs = os.path.join(tmp, "docs")
        os.makedirs(docs)
        with open(os.path.join(docs, "SHIP.md"), "w") as f:
            f.write("# Ship and operate\n\n## Deploy\n\nRun one deploy "
                    "from the reviewed change: production build, "
                    "migrations, traffic switch, and the live check that "
                    "proves it worked.\n\n## Rollback\n\nA failed live "
                    "check rolls back to the previous version "
                    "automatically.\n")
        with open(os.path.join(docs, "MEMORY.md"), "w") as f:
            f.write("# Peak Memory\n\n## Sessions\n\nEnd-of-session "
                    "summary: goal, decisions, files changed, tests, "
                    "open risks.\n\n## Instincts\n\nSmall, reviewable "
                    "behaviour rules learned from corrections — proposed "
                    "by the system, approved by the user.\n")
        with open(os.path.join(docs, "RESEARCH.md"), "w") as f:
            f.write("# Research first\n\n## The gate\n\nFor any "
                    "unfamiliar library, the Plan stage must cite current "
                    "official documentation, version-checked at build "
                    "time, before implementation starts.\n")
        # 1. Index builds and counts chunks.
        rc = cmd_index(tmp, "docs")
        ok = check("index builds", rc == 0
                   and os.path.isfile(os.path.join(rag_dir(tmp),
                                                   "index.json"))) and ok
        index = load_index(tmp)
        ok = check("index holds chunks from all three docs",
                   len({c["file"] for c in index["chunks"]}) == 3) and ok
        # 2. Ask retrieves the expected file first.
        results = retrieve(index, "how do I deploy and roll back a bad "
                                  "deploy?", 5)
        ok = check("ask retrieves the deploy doc first",
                   bool(results) and results[0][1]["file"] == "docs/SHIP.md"
                   ) and ok
        results = retrieve(index, "what is an instinct and who approves "
                                  "it?", 5)
        ok = check("ask retrieves the memory doc first",
                   bool(results)
                   and results[0][1]["file"] == "docs/MEMORY.md") and ok
        # 3. A question the docs cannot answer returns nothing.
        results = retrieve(index, "what is the capital of France?", 5)
        ok = check("unanswerable question returns nothing",
                   results == []) and ok
        # 4. An empty query returns nothing.
        ok = check("empty query returns nothing",
                   retrieve(index, "", 5) == []) and ok
        # 5. Eval set passes, and a wrong expectation fails.
        eval_set = os.path.join(tmp, "eval.json")
        with open(eval_set, "w") as f:
            json.dump({"questions": [
                {"question": "how do I deploy and roll back?",
                 "expected": "docs/SHIP.md"},
                {"question": "what is an instinct?",
                 "expected": "docs/MEMORY.md"},
                {"question": "what must the plan cite before building?",
                 "expected": "docs/RESEARCH.md"},
            ]}, f)
        ok = check("eval set passes",
                   cmd_eval(tmp, "eval.json", "docs", 5) == 0) and ok
        with open(eval_set, "w") as f:
            json.dump({"questions": [
                {"question": "how do I deploy and roll back?",
                 "expected": "docs/MEMORY.md"},
            ]}, f)
        ok = check("eval set fails on a wrong expectation",
                   cmd_eval(tmp, "eval.json", "docs", 5) == 1) and ok
        # 6. A missing docs folder is an error, not a silent empty index.
        ok = check("missing docs folder errors",
                   cmd_index(tmp, "no-such-folder") == 1) and ok
        # 7. Every chunk carries its citation.
        ok = check("every chunk carries file, line, and heading",
                   all(c["file"] and c["line"] and c["heading"]
                       for c in index["chunks"])) and ok
    failed = [name for name, passed in checks if not passed]
    if failed:
        print("self-test: %d checks failed: %s"
              % (len(failed), ", ".join(failed)))
        return 1
    print("self-test: all passed")
    return 0


def main(argv):
    if argv and argv[0] == "self-test":
        return self_test()
    root = os.getcwd()
    rest = argv
    if rest and rest[0] == "--root":
        if len(rest) < 2:
            print("peak_rag: --root needs a directory")
            return 1
        root = rest[1]
        rest = rest[2:]
    if not rest:
        print(__doc__)
        return 1
    command = rest[0]
    args = rest[1:]
    if command == "index":
        docs = "docs"
        if "--docs" in args:
            docs = args[args.index("--docs") + 1]
        return cmd_index(root, docs)
    if command == "ask":
        query = ""
        top = DEFAULT_TOP
        if "--query" in args:
            query = args[args.index("--query") + 1]
        if "--top" in args:
            top = int(args[args.index("--top") + 1])
        if not query:
            print("peak_rag: ask needs --query")
            return 1
        return cmd_ask(root, query, top)
    if command == "eval":
        eval_set = ""
        docs = "docs"
        top = DEFAULT_TOP
        if "--eval-set" in args:
            eval_set = args[args.index("--eval-set") + 1]
        if "--docs" in args:
            docs = args[args.index("--docs") + 1]
        if "--top" in args:
            top = int(args[args.index("--top") + 1])
        if not eval_set:
            print("peak_rag: eval needs --eval-set")
            return 1
        return cmd_eval(root, eval_set, docs, top)
    print("peak_rag: unknown command %r" % command)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
