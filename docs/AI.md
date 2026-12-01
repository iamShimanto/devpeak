# AI and LLM

DevPeak's AI and LLM family is the workflow for building features
that use a language model — designed with evidence, bounded by
guardrails, and proven by eval sets. It is 20 skills, in
`core/skills/`, plus 10 templates in `core/templates/`, and the
`scripts/peak_rag.py` tool for local retrieval.

## The rule that governs everything

Prompt, evals, guardrails first — then the endpoint. A feature
built endpoint-first is a feature whose prompt was never tested and
whose failures were never named. The `/ai-feature` command runs the
order: llm-engineer owns the design, llm-feature designs the
feature, prompt-design writes the prompt, eval-set writes the eval
set, guardrails designs the runtime bounds, and only then does the
endpoint get built.

## The crew

- `llm-engineer` (strong) — owns the LLM feature end to end:
  prompt, evals, guardrails, endpoint, model choice, and the
  failures.
- `rag-engineer` — owns the path from the project's documents to a
  grounded answer: chunks, index, retrieval, evals.
- `prompt-engineer` — owns the prompts: wording, examples,
  versions, and the eval score that decides each one.
- `agent-engineer` (strong) — owns the agents: the loop, the tools,
  the stop rules, and the handoff.
- `product-analyst` — owns the evidence behind product decisions.
- `growth-engineer` — owns the experiments that move the numbers.

## LLM features

- `llm-feature` — the design: job, input, output shape, and the
  list of things it must never do, written down and tested.
- `prompt-design` — the prompt as a specification: role, job,
  rules, examples, output shape. Examples are the prompt — a model
  shown three good answers writes a fourth.
- `prompt-versioning` — every prompt versioned like code: a
  registry, a change log with eval scores, and a one-step rollback.
  A version ships only when its eval score beats the old one.
- `llm-endpoint` — the wall between the user and the model:
  contract, validation on both sides, a timeout, and a retry rule
  that never duplicates a call — a timeout is never retried blindly,
  because a timed-out call may still have run.
- `llm-streaming` — tokens as they arrive, a stop button that
  actually stops, and a final answer validated whole before it is
  marked complete.
- `llm-caching` — the repeats answered from the cache: exact match
  first, near match by a written threshold, every entry tied to its
  source and retired when the source changes.

## RAG

`rag-setup` makes the model answer from your documents: chunked,
indexed, retrieved for every question, and cited — an answer with
no source is a failure, not a guess. The tool is
`scripts/peak_rag.py` (stdlib only, no external service, no model
call, no network):

```bash
python3 scripts/peak_rag.py index --docs docs/
python3 scripts/peak_rag.py ask --query "How do I deploy?"
python3 scripts/peak_rag.py eval --eval-set core/ai/rag-eval-set.json --docs docs/
python3 scripts/peak_rag.py self-test
```

Chunking follows `rag-chunking`: splits at the document's joints
(headings, paragraph breaks), never mid-sentence, every chunk
carrying file, line, and heading. Retrieval (`rag-retrieval`) is
TF-IDF with a light stemmer, number-word normalisation, and a
heading boost, tuned by the eval set — the Phase 10 proof tuned it
on the studio's own docs (8/10, then 9/10, then 10/10), each time
fixing the retrieval or the question, never the expected answer;
one tuning round, a table split, regressed another question and was
reverted. A question the documents cannot answer returns nothing:
the answer is "I do not know".

The default eval set (`core/ai/rag-eval-set.json`) asks ten
questions about the studio's own docs, each with the doc file the
answer must come from. It runs as a global in `run_evals.py` and as
a step in CI.

## Agents

`agent-build` designs the loop — read, plan, act, check — with the
tools defined first (`agent-tools`: input, output, failure, cost,
and the tools it must never call) and the stop rules written first:
done, stuck, ask-a-human. `agent-handoff` moves work between agents
or to a human with the state, the evidence, and the next step, so
nothing restarts from zero. An agent's memory keeps nothing the
memory-etiquette rule forbids: no secrets, no credentials, no
personal data.

## Choosing and running models

- `model-compare` — the same eval set on every candidate, quality,
  cost, and latency side by side, the winner chosen by the weights.
- `model-fallback` — the chain for when the model fails: next model,
  degraded answer (labelled as degraded), and the moment a human is
  called.
- `eval-set` — the exam, written before the feature: ordinary,
  edge, and trap cases, exact expected answers or sources, a pass
  bar, and the must-never-fail cases. A failing case is fixed in the
  feature, never by editing the case.

## Guardrails, privacy, cost, incidents

- `guardrails` — the runtime bounds: input checked before the model
  is called, output checked before the user sees it, every trip with
  a designed response (refusal, retry, human) and logged. This is
  not `prompt-injection-review` (Phase 7 Security), which scans
  prompts for injection — the two name each other so they are never
  confused.
- `ai-privacy` — what the model does not need never leaves; what it
  needs arrives as a token. Redaction is tested in every format the
  data takes.
- `ai-telemetry` — every call logged with latency, tokens, cost,
  and outcome — never the user's data in full. The aggregates feed
  `cost-audit-ai`, which names the spend per feature and the waste
  that buys nothing.
- `ai-incident` — the failure runbook: stop the harm, tell the user,
  fix the cause, the failure joining the eval set, and a postmortem.

## Commands

- `/ai-feature` — build one AI-powered feature the standard way.
- `/team-ai` — run the AI crew for one AI-powered feature.
- `/golden` — run a skill's golden run and record it; for AI and
  RAG skills it chains `eval-set`.

## Honest limits

The RAG tool is retrieval-only: it finds the chunks, it does not
call a model, and the answers in the proof are the retrieved chunks
themselves. No live LLM calls were made in this phase — there is no
model key on this machine, and the evals are static (structure,
references, retrieval) plus the executed RAG tool. A live-harness
run of an LLM feature — a real model answering through the endpoint
— still needs a harness and a model account. The `ai-code` rule is
always on for this work: AI output is reviewed like human code.
