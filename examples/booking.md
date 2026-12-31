# Worked example · a slow booking form

**Voice note** — “Sometimes I hit save again because nothing happened. Can we fix that? Maybe redesign the calendar as well.”

**Scope decision** — Keep the calendar redesign in the backlog. Check whether one submission can produce multiple appointments. Use synthetic accounts in a local test environment.

## Brief to copy

> Prevent duplicate bookings from repeated taps and retries after a lost response. Inspect the existing API and storage constraints first. Reuse existing duplicate protection. Preserve deliberate new bookings and existing access controls. Reproduce the problem and verify the cases below. No live requests, messages, schema rollout or deployment.

| Starting condition | Action | Expected observation |
| --- | --- | --- |
| Slow response | Tap Save twice | One appointment and visible pending state |
| First save succeeded but response was lost | Retry the same operation | Original booking returned, one stored record |
| Two requests arrive together | Submit the same operation concurrently | One stored record |
| Another account uses the same request identifier | Submit its own booking | No access to the first account's data |
| First booking complete | Book another valid time | A distinct appointment succeeds |
| Request rejected | Correct and resubmit | An actionable error and working retry |

## How to challenge a weak answer

“We disabled Save” addresses the first row only. Ask for evidence from the storage layer under concurrent requests. If the API is unavailable, describe the remaining gap explicitly.

**Illustrative handover** — The UI change is drafted. No tests have run. Next, inspect the API's retry behaviour with two local requests. Release remains unverified.
