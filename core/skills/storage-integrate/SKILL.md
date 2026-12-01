---
name: storage-integrate
description: Integrate one object storage provider — uploads, downloads, and access rules — so files are stored safely and served only to those allowed; use it when a product stores user files.
invoked-by: model
cost: medium
---

## Purpose

User files are data with weight: they are large, they are
personal, and they are served to the wrong person if the access
rule is wrong. This skill integrates the storage provider so
uploads are validated, files live in the right bucket with the
right rules, and downloads are signed and short-lived — never a
public URL to a private file.

It integrates one provider for one product. It never trusts the
client's claim about a file, and never serves a private file from
a public link.

## Inputs

- The provider: its buckets, its signed URLs, and its access
  rules.
- The files: what users upload, the size and type limits, and who
  may see each one.
- The lifecycle: how long files live, and how they are deleted.

## Steps

1. Read the provider's official docs — version-checked — for
   uploads, signed URLs, and access rules, and record the
   citations.
2. Validate every upload on the server: size, type by content —
   not by extension — and the owner's permission to upload it.
3. Store each file under the owner's path, in a private bucket.
   A file stored where anyone can list it is a file already
   leaked.
4. Serve downloads through signed URLs with a short expiry, for
   the requesting user only. A permanent public URL to a private
   file is a breach with a bookmark.
5. Write the lifecycle: when files are deleted, what happens when
   the owner is deleted, and how a deletion is proved.

## Outputs

- The storage integration: uploads, downloads, access, lifecycle.
- The test evidence: a bad file rejected, a stranger's file
  refused, an expired link refused.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The client checked the file type." | The client checks what the user claims. The server checks what the file is. |
| "The bucket is private enough." | Private enough is not a rule. The rule is: signed URL, short expiry, owner only. |
| "Signed URLs are overkill." | A permanent link is a permanent leak the moment it is shared. |
| "Deletion can wait." | Deletion that can wait is data kept past its promise — and a privacy failure. |

## Red flags

- A file validated by extension instead of by content.
- A private file served from a permanent public URL.
- An upload path the user controls.
- No lifecycle: files kept forever, owners never purged.
- A stranger able to download another user's file.

## Golden run

- **Input:** the loans service stores uploaded documents: PDFs
  up to 5 MB, visible only to the loan's owner and its manager.
- **Expected output:** a bad file is rejected server-side, a
  stranger's download is refused, an expired link is refused,
  and the owner's download works through a signed URL.
- **Pass criteria:** validation by content; private bucket;
  signed short-lived URLs; lifecycle written.
- **Cost:** medium — one provider, one upload flow, three refusals proved.
- **Context:** ~877 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] Uploads are validated server-side, by content.
- [ ] Files live in a private bucket under the owner's path.
- [ ] Downloads use signed, short-lived URLs, owner only.
- [ ] A stranger's download and an expired link are refused.
- [ ] The lifecycle and the deletion proof are written.
