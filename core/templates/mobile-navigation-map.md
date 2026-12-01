<!--
When to use: for the app's navigation — copy it, list every screen and route, and prove the map matches the app.
When not to use: for a single flow in isolation; the map covers the whole app, and a flow is one part of it.
-->

# Navigation map — <app>

## Screens

| Screen | Route | Entry points |
| --- | --- | --- |
| <screen> | `<route>` | <where it is entered from> |

## Flows

- <Flow name>: <screen> -> <screen> -> <screen>
  - Back behaviour: <where back goes at each step>
  - Exit: <where leaving the flow lands>

## Deep links

| Link pattern | Screen | Parameters | Fallback |
| --- | --- | --- | --- |
| <pattern> | <screen> | <params> | <fallback screen> |

## Check

- [ ] Every screen has a route, and every route has a screen.
- [ ] Back behaviour is named for every flow.
- [ ] Every deep link lands on the right screen, or on its fallback.
