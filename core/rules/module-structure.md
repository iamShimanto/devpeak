# Module structure

One module is one feature, built the same way every time: route, service, repository, schema, and test. A reader who has seen one module can find their way around any other.

## One module, one feature

- Each module owns one feature: its routes, its service, its repository, its schema, and its tests. A new feature starts as a new module, not as extra code inside an old one.
- Why: when a feature lives in one place, changing it is one job. When it is spread across three modules, every change is a hunt.
- A module's files are named by the job they do, in plain words. A reader should know what a file holds before opening it.

## Layer boundaries

- Route calls service, service calls repository, repository talks to the database. A route never queries the database directly, and a repository never holds business rules.
- Why: the day the storage changes, or the same rule is needed from a second entry point, only one layer has to move — not every route that reached past it.
- Business rules live in the service layer, and nowhere else. If a rule is written in a route handler, it will be written twice, and the two copies will disagree.

## Cross-module imports

- No module imports another module's internals. A module talks to another module only through that module's service — its public surface.
- Why: reaching into another module's internals couples the two together. A change inside one module then breaks the other, and nobody can tell which module owns the bug.
- If two modules keep needing each other's internals, they are probably one module. Merge them, or draw a cleaner line between them, and say which you chose.
