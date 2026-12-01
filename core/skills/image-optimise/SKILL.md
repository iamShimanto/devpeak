---
name: image-optimise
description: Optimise images on one page or feature — the built-in image component, responsive sizes, lazy loading below the fold, modern formats, and no layout shift; use it when a page's images are slow, heavy, or shifting the layout.
invoked-by: model
cost: low
---

## Purpose

Images are usually the heaviest thing on a page, and the easiest weight to cut. A single unoptimised photo can cost more than the rest of the page combined, and a page full of them loads slowly, shifts as each one arrives, and burns data the user never asked to spend. This skill optimises the images on one page or feature in a single run: the framework's built-in image component, responsive sizes for each viewport, lazy loading below the fold, modern formats where the platform supports them, and no layout shift as images load.

The distinction matters: build-page builds the page itself — its structure, its data, its loading and error states. This skill is image-optimise, and it works on the images inside a page build-page already owns. It does not redesign the page or change what the page shows; it makes the images on it fast and stable. If the page does not exist yet, build it first, then optimise its images.

The neighbour seo-page cares about images too, because image size, alternative text, and file names feed into how a page is found and how it appears in search results. This skill is the performance side of the same images: the bytes, the sizes served, and the shift they cause. The two meet on alternative text — this skill keeps it, because an optimised image that loses its description has traded one failure for another — but seo-page owns the search-facing decisions, and this skill owns the loading ones.

An image that shifts the layout is a bug even when it loads fast. The user reads a paragraph, the image arrives, the text jumps, and the user loses their place. Reserve the space first, then fill it.

## Inputs

- The page or feature to optimise, and the images on it, with their current sizes and formats.
- The project's framework built-ins: the image component, its sizing props, and the image pipeline it provides.
- The design: the display size of each image at each viewport, so the right size is served.
- The performance bar the page must meet, and how it is measured.
- The existing alternative text for each image, so optimisation never drops it.

## Steps

1. List every image on the page: its source, its file size, its displayed size, and whether it is above or below the fold. An image nobody measured is an image nobody optimised.
2. Replace every raw image tag with the framework's built-in image component — in Next.js, `next/image` — and set the width and height, or the fill behaviour, so the browser reserves the space before the image arrives.
3. Give each image responsive sizes: the `sizes` value must match the layout at each viewport, so a phone is not served the desktop image and a desktop is not served a thumbnail stretched wide.
4. Choose the format the pipeline can serve: a modern format such as WebP or AVIF where the platform supports it, with a fallback the browser can use. Do not hand-optimise each file when the pipeline does it on demand.
5. Lazy-load every image below the fold, and never lazy-load the hero or the first image the user sees. A lazy hero is a blank space where the page's first impression should be.
6. Set the hero image to load first: mark it as a priority image so it is fetched before the rest, and confirm it is the largest contentful paint the page is measured by.
7. Check layout shift: load the page on a slow connection and watch each image arrive. If anything moves, the space was not reserved, and the sizing is wrong.
8. Check the file sizes the pipeline actually serves at each viewport, not the source files on disk. A source file of 2 MB that is served at 80 KB is fine; a source file of 80 KB served at full size on a phone is not.
9. Keep the alternative text: every informative image keeps a description of what it shows, and decorative images keep empty alternative text so assistive technology skips them. Optimisation must never strip it.
10. Measure before and after with the project's performance check, record both numbers, and hand the change to code-review with the sizes served at each viewport. Do not claim it is faster without the second measurement.

## Outputs

- Every image on the page served through the built-in image component.
- Responsive sizes matching the layout at each viewport.
- Lazy loading below the fold, and a priority load for the hero image.
- Modern formats served where the platform supports them.
- No layout shift as images load, on a slow connection.
- Before-and-after performance measurements, and a handoff to code-review.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| A raw image tag is fine for one small image | One raw tag opts out of sizing, formats, and lazy loading for no gain, and the next image copies it |
| The source files are already small | The browser is served what the tag asks for, not what the file is; a small source served at desktop size on a phone is still waste |
| Lazy-loading everything is fastest | A lazy hero leaves a blank space where the first impression should be, and delays the page's main paint |
| Layout shift is a minor visual quirk | The user loses their place mid-read, and the shift is measured against the page whether anyone notices it or not |
| Alternative text can be dropped while optimising | An optimised image without a description is invisible to a screen reader, and the optimisation traded one failure for another |

## Red flags

- A raw image tag remains on the page instead of the built-in component.
- The `sizes` value does not match the layout, so phones get desktop images.
- The hero image is lazy-loaded, or no image is marked priority.
- Text or buttons move as images arrive on a slow connection.
- The served size at a viewport is far larger than the displayed size.
- Alternative text was lost or left empty on an informative image.
- The change claims to be faster with no before-and-after measurement.

## Golden run

- **Input:** the loans list page shows a borrower avatar and a document thumbnail per loan; the avatars are 800 KB each, served full-size on phones, and the list shifts as they load.
- **Expected output:** all images through the built-in image component, responsive sizes per viewport, lazy loading below the fold, a priority hero where one exists, no layout shift, and before-and-after measurements.
- **Pass criteria:** served sizes match displayed sizes at phone and desktop widths, nothing moves on a slow load, alternative text is intact, and the measured load improves.
- **Cost:** low — one page's images, no new behaviour, one measurement pass.
- **Context:** ~1913 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] Every image on the page uses the built-in image component.
- [ ] Width and height, or fill behaviour, reserve the space before the image arrives.
- [ ] Responsive sizes match the layout at phone, tablet, and desktop widths.
- [ ] Modern formats are served where the platform supports them.
- [ ] Images below the fold are lazy-loaded; the hero image is not.
- [ ] The hero image loads first and is the page's main paint.
- [ ] Nothing shifts on a slow connection as images arrive.
- [ ] Served sizes were checked at each viewport, not just source file sizes.
- [ ] Alternative text is intact on informative images and empty on decorative ones.
- [ ] Before-and-after measurements are recorded and the change is handed to code-review.
