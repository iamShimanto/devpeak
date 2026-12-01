# WordPress

When to use WordPress, how this studio uses it, and the mistakes to avoid. This is the stack doc the WordPress lead and the WordPress specialists work from — the conventions live here, the step-by-step work lives in the skills.

## When to use it

Use WordPress when the product is a content-shaped site — a blog, a news site, a company site, a catalogue — where the content team needs to publish without a developer, and where the theme and plugin ecosystem already covers most of what the site needs. It fits sites whose shape is content first and custom behaviour second.

Do not reach for it for a product whose core is a custom web application with signed-in workflows, complex state, and an API of its own. In that case WordPress is a content system carrying an application it was not built for, and the custom code will fight the platform at every step.

The stack this doc assumes is the one the studio standardises on: WordPress with a custom theme and custom plugins, PHP, and a database behind it.

## Conventions

### Theme versus plugin

- Presentation lives in the theme. Behaviour that must survive a theme change lives in a plugin. Nothing custom is ever edited into core files.
- Decide theme versus plugin in writing before building, for every custom feature. A feature whose home is unclear is a feature that will break on the next theme change.

### Content model

- The content model is decided before the templates: the post type, its taxonomies, and its fields. Structured data lives in fields, never in a free-text box.
- A field the editor cannot fill in without a developer is a field that is not finished. The editor's experience is part of the feature.

### Templates

- One template per view. Shared markup lives in template parts, not copied into every template.
- Queries stay in the template or the hook that owns them. A template that runs a query it does not understand is a performance bug waiting for traffic.

### Security

- Escape on output, sanitise on input — every value, every template, no exceptions.
- Every form carries a nonce, and every privileged action checks the user's capability. A form without a nonce is a form anyone can submit on someone else's behalf.

### Updates

- Core, themes, and plugins are kept updated. An unpatched site is a security finding, not a stable site.
- Every update is tested on staging before it touches production.

## Testing approach

- Test with realistic content, not one perfect post. Long titles, empty fields, and missing images are the content editors really publish.
- Test what the visitor sees, not the query internals.
- The full procedure is in the [wordpress-setup skill](../skills/wordpress-setup/SKILL.md).

## Deployment notes

- Deploy files, database, and configuration together, in the right order. A theme without its database change is a broken site.
- Take a backup before the deploy, and prove the restore works. An untested backup is not a safety net.
- Never edit files directly on the live site. A live edit is a change with no review, no test, and no way back.
- A deploy is not done until the live site has been checked: the pages render, the forms work, and the content is the content that was meant to ship.

## Common pitfalls

- Editing core files, or copying core files into the theme to change them.
- Putting behaviour that must survive a theme change into the theme.
- Printing raw user data without escaping.
- Storing structured data in a free-text field.
- Testing a template with one perfect post only.
- Deploying to production without staging first, or without a backup.
- Letting core, theme, and plugin updates pile up until the site cannot be updated safely.
