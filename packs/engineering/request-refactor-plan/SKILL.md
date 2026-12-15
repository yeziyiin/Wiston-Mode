---
name: request-refactor-plan
description: Interview for a refactor RFC, plan tiny working commits and draft a GitHub issue.
---

# Refactor plan

Skip unnecessary steps.

1. Get a detailed account of the problem and proposed solutions. Explore the repo to verify claims and current behavior.
2. Ask which alternatives were considered and present others. Interview thoroughly on implementation, agreeing exact changes and exclusions.
3. Inspect existing test coverage. Ask how gaps will be tested.
4. Plan the smallest commits that each leave the system working (Fowler). Prepare the GitHub issue below. File it only with explicit authorization. Planning alone does not authorize commits.

<refactor-plan-template>

## Problem Statement

Describe the developer's problem from their perspective.

## Solution

Describe the solution from the developer's perspective.

## Commits

Give a detailed, ordered plan in plain English. Each tiny commit must leave the codebase working.

## Decision Document

List agreed changes to modules, interfaces, architecture, schemas, API contracts and interactions, plus developer clarifications. Omit file paths and code snippets.

## Testing Decisions

Specify external behaviors to test, modules covered and similar tests in the codebase. Avoid implementation details.

## Out of Scope

List explicit exclusions.

## Further Notes (optional)

Add relevant remaining context.

</refactor-plan-template>
