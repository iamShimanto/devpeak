<!--
When to use: when two modules share a boundary inside one service — write down what the interface takes, returns, and guarantees, so either side can change internally without breaking the other.
When not to use: do not use it for a call across services; that is the service contract. This is the boundary between modules in the same codebase.
-->

# Interface contract — <Module> / <Interface name>

<One or two sentences: the two sides of this boundary, and the job the interface exists to do.>

## Inputs

| Input | Type | Rules |
| ----- | ---- | ----- |
| `<parameter>` | <e.g. string, object> | <e.g. required, must be a valid <id>, never null> |
| `<parameter>` | <…> | <…> |

## Outputs

| Output | Type | Meaning |
| ------ | ---- | ------- |
| `<return value>` | <e.g. object, list> | <what the caller gets on success> |
| `<error>` | <e.g. thrown <ErrorType>> | <when it is raised, and what it carries> |

## Invariants

- <Invariant 1 — what is always true after a call, e.g. the result is never a partial write>
- <Invariant 2 — e.g. the interface never mutates its inputs>

## What it never does

<The hard limits — e.g. never touches the network, never reads the filesystem, never calls the database directly, never logs personal data.>

## Change rules

<How this interface changes: additive changes are fine; changing a signature needs the caller updated in the same change, and a breaking change is announced to the module's owner first.>

## Owner

- Owner: <name or team>
- Used by: <the modules that call it>
