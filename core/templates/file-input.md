<!--
When to use: when a form needs the user to attach a file — an avatar, a document, an attachment — with types, size, drag-and-drop, and preview specified.
When not to use: for picking a file the app already stores (use a select or search instead); for a plain text field (use the input-field template); for bulk multi-file import (specify that as its own upload flow).
-->

# File input spec: <Field name>

One file input for <the upload, e.g. the user's profile photo>. The user picks a file, sees what they picked, and gets a clear error when it is wrong — before anything uploads.

## Accepted types

- Types: `<e.g. image/jpeg, image/png — list MIME types, not just extensions>`
- Extensions shown: `<e.g. ".jpg, .png" — what the file dialog shows>`
- Rejected types: `<any other type is refused with the error below — never silently accepted>`
- Multiple files: `<one file only | up to <n> files — pick one>`

## Size limit

- Maximum: `<e.g. 5 MB per file>`
- Size check: `<checked before upload, in the browser — a too-large file never starts uploading>`
- Limit display: `<the limit is printed under the field, e.g. "JPG or PNG, up to 5 MB">`

## Drag-and-drop

- Drop zone: `<a bordered area with the text, e.g. "Drag a file here, or browse">`
- Drag state: `<the zone highlights while a file is dragged over it>`
- Browse: `<a "Browse" button opens the file dialog; the whole zone is clickable>`

## Preview

- Preview: `<image thumbnail | file name + size + icon — pick one for the file type>`
- Preview size: `<e.g. 96×96px thumbnail for images>`
- Replace: `<a "Replace" action lets the user pick a different file>`
- Remove: `<a "Remove" action clears the selection; the field returns to empty>`

## Errors

- Wrong type: `<exact text, e.g. "Only JPG or PNG files are accepted.">`
- Too large: `<exact text, e.g. "That file is <size> — the limit is 5 MB.">`
- Upload failed: `<exact text, e.g. "Upload failed. Check your connection and try again.">`
- Error display: `<below the field, linked with aria-describedby; the bad file is not kept as the selection>`

## Upload behaviour

- When it uploads: `<on selection | on form submit — pick one>`
- Progress: `<a progress bar with a percentage while uploading>`
- Cancel: `<a cancel action stops the upload and clears the selection>`

## Accessibility

- Label: `<a real <label> linked to the input>`
- Keyboard: `<the browse button and the zone are reachable and operable by keyboard>`
- Announcement: `<selection, progress, and errors are announced via an aria-live region>`

## Done means

- [ ] Accepted types, size limit, and multiple-file rule are written down.
- [ ] Drag-and-drop, preview, replace, and remove are specified.
- [ ] Every error has exact text.
- [ ] A wrong file is refused before it uploads.
