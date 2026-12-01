<!--
When to use: when one shape crosses a boundary — request to service, service to storage, service to response — and its fields need pinning down.
When not to use: for the database schema itself — use the migration template; for a whole endpoint contract, use the api-endpoint template.
-->

# Data-transfer object: <DtoName>

This spec defines one data-transfer object, `<DtoName>` — its fields, types, which fields are writable, and how it maps to storage.

## Purpose

- `<DtoName>` carries `<what, e.g. a <Resource> between the route and the service>`; it is the only shape those two layers share.
- It is used by `<producers>` and read by `<consumers>`; no other layer constructs or parses it by hand.
- It is plain data: no methods that call the database, no HTTP knowledge, no framework types.
- If two callers need different fields, they get different DTOs — this one is not stretched to fit both.

## Fields

- `<field>` (`<type>`, writable: `<yes|no>`) — `<meaning>`.
- `<field>` (`<type>`, writable: `<yes|no>`) — `<meaning>`.
- `<field>` (`<type>`, writable: `<yes|no>`) — `<meaning>`.
- `<field>` (`<type>`, writable: `<yes|no>`) — `<meaning>`.
- `<field>` (`<type>`, writable: `<yes|no>`) — `<meaning>`.
- A field marked writable `no` is set only by the server; a client-sent value for it is rejected, never ignored.

## Types and formats

- Dates are `<format, e.g. ISO 8601 strings in UTC>`; numbers are `<integers | decimals>` with `<range>`; ids are `<id-format>`.
- An enum field holds exactly one of `<allowed-values>`; anything else is a validation error, not a default.
- Optional fields are absent, never explicit null, unless this spec says a field allows null and what null means.
- Nested objects are listed as their own DTO (`<NestedDto>`) with a link to its spec, not inlined and redefined here.

## Mapping to storage

- `<DtoName>.<field>` maps to `<table>.<column>`; `<DtoName>.<field>` maps to `<table>.<column>`.
- Fields with no storage column are derived: `<field>` is computed as `<derivation>` at read time and never stored.
- Fields the DTO omits are stored but never exposed: `<stored-not-exposed, e.g. <internal-field>>`.
- Renames go through this mapping table: a storage rename changes the mapping, never the DTO field name the callers use.

## Validation

- The DTO is validated by the validator-spec for its endpoint; the DTO itself enforces no rules beyond its types.
- A value that fits the type but breaks a business rule is caught by the service, not by the DTO.
- Construction fails loudly on a missing required field; it never builds a half-filled DTO with undefined fields.
- Serialisation drops unknown fields and never emits a field marked writable `no` unless the consumer is allowed to see it.

## Tests to write

- Build the DTO from a valid payload, from a stored row, and from a minimal payload — each produces the expected shape.
- A client-sent value for a server-only field is rejected; a missing required field fails construction.
- A round trip (DTO → storage → DTO) returns the same field values, including the derived field recomputed correctly.
