# SEO baseline

Search engines are a major way people find a site. These rules make sure each page can be found, understood, and shown correctly — and that internal or broken pages stay out of the index.

## Metadata per page

- Every public page has its own metadata: a title and a description written for that page, not copied from the homepage.
- Why: search results show the title and description. A page with the site's generic title competes with every other page on the same site, and loses.
- Metadata matches the page's actual content. A description that promises what the page does not deliver earns a click and loses the visitor.

## Canonical URLs and sitemap

- Every public page has one canonical URL, and every link to that page uses it. No page is reachable at two addresses that mean the same thing.
- Why: two addresses for one page split its ranking between them, and search engines may pick the wrong one to show.
- The sitemap lists every public page and nothing else. When a page is added or removed, the sitemap changes in the same change.
- Why: a sitemap that lists dead pages wastes the search engine's attention on pages that no longer exist, and a missing page may never be found.

## No index on internal pages

- Internal pages, error pages, admin pages, and search-result pages are marked no-index. They never appear in search results.
- Why: an admin login page in search results is a security problem, and an error page in search results is a dead end for the person who clicks it.
- After any change to metadata, canonical URLs, or the sitemap, verify the result on the live page — view the source or fetch it — before calling the change done.
