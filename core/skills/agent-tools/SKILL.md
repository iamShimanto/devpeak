---
name: agent-tools
description: Define the tools an agent may call — each one's input, output, failure, and cost — so the agent's hands are known before it moves; use it when an agent gains a tool.
invoked-by: both
cost: medium
---

## Purpose

An agent's tools are its hands, and hands it was never given are hands it must not use. Agent-tools defines each tool before the agent runs: what it takes, what it returns, how it fails, and what it costs — so the agent's actions are reviewable, and a tool's failure is a named event instead of a mystery.

The cost is part of the definition. A tool that writes to a database, sends a message, or spends money is a tool the agent must use sparingly, and the definition says so — because the agent cannot judge cost it was never told.

## Inputs

- The tools the agent needs, and what each one must do.
- The cost of each tool: time, money, and side effects.
- The failures each tool can have, and what the agent must do then.
- The tools the agent must never call.

## Steps

1. List the tools from the agent-spec template's tools section: name, purpose, and the job it serves.
2. Define each tool's input and output shapes — the agent passes exactly what is defined, and nothing it invents.
3. Name each tool's failures: what it returns when it fails, and whether the agent retries, skips, or stops.
4. Mark the cost of each tool: read-only, write, spend — and the tools that need the agent to ask a human first.
5. Name the tools the agent must never call, in the spec, so a request to use one is refused instead of obeyed.
6. Test each tool alone before the agent uses it: the good call, the bad input, and the failure.

## Outputs

- A tool list with input, output, failure, and cost for each tool.
- A named set of tools the agent must never call.
- Each tool tested alone before the agent runs.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The agent can figure out the tool from its name." | A name is not a contract; the input shape, the failure, and the cost are the contract, and the agent needs all three. |
| "A write tool is just like a read tool." | A write tool changes the world and a read tool does not; the cost is marked, and the expensive tools ask first. |
| "The agent will not call a tool it was not given." | An agent asked to do a job will reach for whatever it can; the forbidden tools are named, so the reach is refused. |

## Red flags

- A tool with no defined input or output shape.
- A tool whose failure is unnamed — the agent cannot tell it failed.
- A write or spend tool with no cost marked.
- No list of tools the agent must never call.
- A tool the agent uses that was never tested alone.

## Golden run

- **Input:** A research agent with three tools: search the docs, fetch a page, and record a citation.
- **Expected output:** Three tools defined with input, output, failure, and cost; the fetch tool marked as the one that asks a human before a paid source; each tool tested alone.
- **Pass criteria:** Each tool's good call, bad input, and failure are all tested, and the forbidden tool is refused when requested.
- **Cost:** medium — tool definitions, cost marks, and the per-tool tests.
- **Context:** ~897 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] Every tool has an input shape, an output shape, and a named failure.
- [ ] Every tool's cost is marked: read, write, or spend.
- [ ] The tools the agent must never call are named.
- [ ] Tools that spend or write ask a human first.
- [ ] Each tool was tested alone before the agent used it.
