---
name: diagnosing-bugs
description: Diagnose and debug hard bugs, flaky tests, failures, errors, slowdowns and performance regressions.
---

# Diagnose the reported symptom

Read `CONTEXT.md` if present and check relevant ADRs. Justify any skipped phase.

## 1. Build a fast, red-capable loop

Before theorizing, run one command that exercises the real path and asserts the user's exact symptom. Paste the invocation and output. Require a stable, bug-specific pass/fail signal before phase 2.

Try in roughly this order.

1. A failing unit, integration or end-to-end test.
2. `curl` or an HTTP script against a dev server.
3. CLI fixture with stdout diffed against a known-good snapshot.
4. Headless Playwright/Puppeteer assertions on DOM, console or network.
5. Isolated replay of a captured request, payload or event log.
6. A throwaway harness with minimal services and mocked dependencies.
7. Property/fuzz testing (e.g. 1,000 inputs for occasional wrong output).
8. Automated state-by-state checks between known versions, commits or datasets. Use `git bisect run` only with permission for the required Git operations.
9. Differential runs of the same input across versions or configurations.
10. Only if human action is essential, adapt [scripts/hitl-loop.template.sh](scripts/hitl-loop.template.sh) and capture the answers.

Aim for seconds and unattended runs. Narrow scope, cache setup, pin time and seeds, isolate files and network. For flakes, raise and measure the repro rate with repeated triggers (e.g. 100), parallel stress or controlled sleeps around timing windows.

If no reliable loop is possible, stop before guessing. List attempts and request the missing environment, evidence (HAR, logs, dump, timestamped recording) or authorization for temporary production probes.

## 2. Reproduce and minimize

Observe repeated failures matching the report, or a consistently high repro rate. Record the exact error, output or timing. Remove one input, caller, setting, datum or step per rerun. Proceed only when no further removal preserves that failure.

## 3. Rank hypotheses

Before testing, show the user 3–5 ranked, falsifiable predictions. Use the form “If <X> is the cause, then <changing Y> will make the bug disappear / <changing Z> will make it worse.” Incorporate feedback without blocking on a reply.

## 4. Test predictions

Change one variable per probe. Prefer a debugger or REPL, then narrowly targeted boundary logs with a unique prefix such as `[DEBUG-a4f2]`. Avoid broad logging. For performance, measure a baseline first (timing harness, `performance.now()`, profiler or query plan), then bisect.

## 5. Fix and verify

Before fixing, turn the minimal repro into a failing test where it exercises the actual call pattern. A single-caller unit test cannot lock down a multi-caller failure. If no suitable seam exists, document the gap. Otherwise watch the regression test fail. Apply the fix, verify the test passes and rerun the original unminimized scenario.

## 6. Clean up and prevent recurrence

Confirm the original failure is gone and the test passes or its absence is documented. `grep` for the prefix and remove all probes. Discard temporary prototypes or isolate them in a clearly marked debug location. State the confirmed cause in the handoff and any requested commit/PR message. Only after the fix, assess prevention. Send concrete architectural problems such as hidden coupling or missing test seams to `/improve-codebase-architecture`.
