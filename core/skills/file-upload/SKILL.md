---
name: file-upload
description: Add one file upload — size and type limits, validation, safe storage, and a test with a bad file on Next.js + Node with PostgreSQL; use it when the spec calls for users uploading a file.
invoked-by: model
cost: medium
---

## Purpose

A file upload is an untrusted file arriving from the internet and being written to your storage, so this skill treats it as a security boundary, not a form field. It builds exactly one upload in one run — one file type, one destination, one set of limits. Size limits, type checks, a safe filename, and storage that cannot be escaped by a crafted path are all part of the job, and the test with a bad file is what proves the boundary holds.

The upload's metadata — who uploaded it, what it is, where it is stored — belongs in the database; the file itself belongs in storage, not in a database column. If the feature needs several file types or several destinations, run this skill once per upload.

## Inputs

- The approved spec, with the upload's file type, size limit, destination, and who may upload.
- The data model for the upload's metadata, from the schema-design skill or the data lead.
- The project's storage choice: where files live and how they are served back.
- The project's security rules for untrusted input.
- The project's stack: Next.js API routes, a Node service layer, PostgreSQL.

## Steps

1. Read the spec section for this upload. Note the allowed file types, the size limit, who may upload, and where the file goes. If any of those are missing, stop and raise it — do not pick a limit by guessing.
2. Decide the storage layout: one directory per upload owner or per feature, files stored under generated names, never under a name the uploader supplied. Write the layout down before building.
3. Build the validation: reject files over the size limit, reject types outside the allowed list, and check the file's actual content type, not just its extension — an extension is a claim, not a fact.
4. Generate the stored filename on the server: a random value plus the validated extension. Never use the uploader-supplied filename as the stored name or as any part of the storage path.
5. Write the upload route: accept the file, run the validation, store it, and record its metadata in the database — the stored name, the owner, the size, and the type. A failed validation returns a clear error and stores nothing.
6. Guard the storage path: resolve the final path and check it stays inside the upload directory. Any path that escapes the directory is rejected, including names containing `..`, slashes, or absolute paths.
7. Add the download path if the spec asks for one: serve the file by its stored name, only to a caller allowed to see it, with the right content type. Never serve a file by a user-supplied path.
8. Write the tests: a valid upload, an oversized file, a disallowed type, a file with a lying extension, and a filename attempting path traversal. The bad-file tests are mandatory, not optional.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
10. Hand the upload to code-review with the test results attached, including the bad-file tests. Do not merge, and do not build features on top of it, until the review verdict is in.

## Outputs

- One working upload: validation, safe storage, metadata in the database, and a clear error for bad files.
- A download path, if the spec asks for one, that serves by stored name and checks access.
- Passing tests for the valid upload and for every bad-file case.
- Passing lint and type checks on the new files.
- A handoff to code-review, with the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Checking the extension is enough | An extension is a label the uploader chose; the content check is what stops a renamed executable |
| The size limit can be added later | Without a limit, one oversized upload fills the disk for everyone |
| Using the original filename is friendlier | The original filename is untrusted input in the storage path — it is how traversal happens |
| The bad-file test is overkill | The bad file is the attack; an untested rejection is a hole nobody has proven closed |

## Red flags

- The stored filename comes from the uploader.
- The file type is checked by extension only.
- There is no size limit, or the limit is enforced only in the browser.
- A user-supplied path reaches the filesystem without a containment check.
- A failed upload leaves a partial file in storage.
- The upload route has no test with a bad file.

## Golden run

- **Brief/input:** the spec asks for one avatar upload, images only, maximum 2 MB, stored under a generated name, with metadata in the database.
- **Expected output shape:** an upload route with size and content-type validation, a server-generated stored name, a containment check on the storage path, metadata recorded, and tests for a valid image, an oversized file, a non-image file, a lying extension, and a traversal filename.
- **Pass criteria:** every test passes, including all bad-file tests; no file is stored under a user-supplied name; no path escapes the upload directory; lint and type checks pass.
- **Cost:** medium — one focused run, one focused run, local only, no external calls.
- **Context:** ~1624 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] The allowed types and size limit come from the spec, not from a guess.
- [ ] Files over the size limit are rejected and nothing is stored.
- [ ] The file's actual content type is checked, not just its extension.
- [ ] The stored filename is generated on the server, never taken from the uploader.
- [ ] The storage path is checked to stay inside the upload directory.
- [ ] Metadata is recorded in the database; the file itself is not stored in a column.
- [ ] A failed upload leaves no partial file behind.
- [ ] Tests cover the valid upload and every bad-file case — and they pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The upload has been handed to code-review and not merged before its verdict.
