# Choose one entry point

Use these prompts with assistants that have access to the indicated files. Confirm what was actually read. File discovery depends on configuration. Avoid loading the same agreement through several layers.

| Environment | What to provide | First message |
| --- | --- | --- |
| ChatGPT, Claude chat, Gemini chat | Paste prompts/CHAT.txt or supply it as project guidance | Turn my spoken idea into one testable brief. Ask only about decisions that change it. |
| Codex | Root AGENTS.md | Read the relevant instructions and current diff. Identify the smallest missing behaviour and test it within my authorised task. |
| Claude Code | Root CLAUDE.md and AGENTS.md | Trace the instruction references, preserve existing work and report only unresolved requirements. |
| Gemini CLI | Root GEMINI.md and AGENTS.md | Inspect the relevant source and distinguish verified facts from assumptions before implementing my request. |
| GitHub Copilot | .github/copilot-instructions.md and AGENTS.md | Check the affected callers and tests. Keep changes focused and report what you ran. |
| Cursor, Antigravity or another editor | Attach AGENTS.md or reference it in the existing project rules | Use the attached agreement for this workspace. Confirm the active project and scope before editing. |

For any tool, attach only the context needed for that task. Use a trusted environment for private work. Never share credentials or customer records.
