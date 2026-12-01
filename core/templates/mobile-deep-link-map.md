<!--
When to use: for the app's deep links — copy it, map every link to a screen, and prove each one by tapping it.
When not to use: for an app with no links from outside; if nothing outside the app opens a screen, the map is one line saying so.
-->

# Deep-link map — <app>

## Links

| Pattern | Screen | Parameters | Fallback |
| --- | --- | --- | --- |
| <scheme://host/path> | <screen> | <params> | <fallback screen> |

## Registration

- iOS: <where the link is registered>
- Android: <where the link is registered>
- [ ] Proven on both platforms by tapping from outside the app.

## Failures

| Failure | Lands on |
| --- | --- |
| Deleted target | <fallback> |
| Bad parameters | <fallback> |
| App not installed | <store page> |

## Check

- [ ] Every link lands on the right screen with validated parameters.
- [ ] Links and in-app routes agree on the same screens.
