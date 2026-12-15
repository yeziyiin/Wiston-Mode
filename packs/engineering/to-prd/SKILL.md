---
name: to-prd
description: Synthesize the conversation into a PRD and publish locally without a new interview.
disable-model-invocation: true
---

# To PRD

Follow the current project’s tracker and label conventions. Check `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` at the project root if present. Without a configured tracker or authorization to publish, return drafts in chat. Use `/setup-matt-pocock-skills` when setup is requested.

1. Synthesize existing discussion without a new interview. Explore the relevant code if needed, use glossary terms throughout and respect applicable ADRs.
2. Propose the fewest test seams possible, ideally one. Prefer existing interfaces at the highest practical level. Propose new seams at that level only if needed. Confirm the selection with the user.
3. Apply `Status: ready-for-agent` or its project equivalent to the PRD below. Skip further triage. Publish when authorized.

<prd-template>

## Problem Statement

Describe the user's problem from their perspective.

## Solution

Describe the solution as the user experiences it.

## User Stories

Number an extensive list covering every aspect of the feature.

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

## Implementation Decisions

List agreed changes to modules, interfaces, architecture, schemas, API contracts, interactions and developer clarifications. Omit paths and code, except minimal, attributed prototype excerpts that express a decision (state machine, reducer, schema, type shape) more precisely than prose. Include each with its decision.

## Testing Decisions

Describe observable behavior to test through public interfaces, modules covered and similar tests in the codebase. Avoid implementation details.

## Out of Scope

List explicit exclusions.

## Further Notes

Add relevant remaining context.

</prd-template>
