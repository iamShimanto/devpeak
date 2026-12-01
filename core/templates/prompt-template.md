<!--
When to use: for one prompt — copy it, fill in the role, the job, the rules, and the examples, and test it against the eval set.
When not to use: for a prompt that is never versioned; every prompt that ships is versioned, so this template is always versioned too.
-->

# Prompt — <name> (version <n>)

## Role

<who the model is for this job>

## Job

<what the model must do, in one sentence>

## Rules

- <the rules, in order>
- <what the model must never do>

## Examples

Input: <example input>
Output: <example output>

Input: <example input>
Output: <example output>

## Output shape

<the exact shape: fields, format, length>

## Eval

- Eval set: <where it lives>
- Score this version: <pass / fail, with the failing cases>
