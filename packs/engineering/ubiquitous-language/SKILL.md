---
name: ubiquitous-language
description: Extract a DDD glossary from conversation, flag ambiguities and save UBIQUITOUS_LANGUAGE.md.
disable-model-invocation: true
---

# Ubiquitous language

Scan the conversation for domain nouns, verbs and concepts. Propose a canonical glossary, write `UBIQUITOUS_LANGUAGE.md` in the working directory and summarize it inline.

- Include only concepts meaningful to domain experts. Omit generic programming terms and implementation names unless domain-specific.
- Pick one term per concept, list synonyms to avoid and recommend fixes for vague or overloaded terms under **Flagged ambiguities**.
- Define each concept in one sentence stating what it is. Use a table per natural group (subdomain, lifecycle or actor), or one table for a cohesive domain.
- Bold terms in relationships and state cardinality when clear. Show boundaries in a 3–5 exchange developer/expert dialogue.

```md
# Ubiquitous Language

## Order lifecycle

| Term        | Definition                                              | Aliases to avoid      |
| ----------- | ------------------------------------------------------- | --------------------- |
| **Order**   | A customer's request to purchase one or more items      | Purchase, transaction |
| **Invoice** | A request for payment sent to a customer after delivery | Bill, payment request |

## People

| Term         | Definition                                  | Aliases to avoid       |
| ------------ | ------------------------------------------- | ---------------------- |
| **Customer** | A person or organization that places orders | Client, buyer, account |
| **User**     | An authentication identity in the system    | Login, account         |

## Relationships

- An **Invoice** belongs to exactly one **Customer**
- An **Order** produces one or more **Invoices**

## Example dialogue

> **Dev:** "When a **Customer** places an **Order**, do we create the **Invoice** immediately?"
> **Domain expert:** "No — an **Invoice** is only generated once a **Fulfillment** is confirmed. A single **Order** can produce multiple **Invoices** if items ship in separate **Shipments**."
> **Dev:** "So if a **Shipment** is cancelled before dispatch, no **Invoice** exists for it?"
> **Domain expert:** "Exactly. The **Invoice** lifecycle is tied to the **Fulfillment**, not the **Order**."

## Flagged ambiguities

- "account" was used to mean both **Customer** and **User** — these are distinct concepts: a **Customer** places orders, while a **User** is an authentication identity that may or may not represent a **Customer**.
```

<example>

## Example dialogue

> **Dev:** "How do I test the **sync service** without Docker?"

> **Domain expert:** "Provide the **filesystem layer** instead of the **Docker layer**. It implements the same **Sandbox service** interface but uses a local directory as the **sandbox**."

> **Dev:** "So **sync-in** still creates a **bundle** and unpacks it?"

> **Domain expert:** "Exactly. The **sync service** doesn't know which layer it's talking to. It calls `exec` and `copyIn` — the **filesystem layer** just runs those as local shell commands."

</example>

On rerun, read the existing glossary first. Add new terms, revise definitions, flag new ambiguities and rewrite the dialogue to include new terms.
