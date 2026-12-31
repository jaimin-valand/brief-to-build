# Brief to Build

A practical starter kit for people who code with AI. Turn a spoken idea into a small, testable change and hand it to another assistant without pasting the whole conversation.

**Start in 60 seconds** · [Copy a prompt](prompts/PLAYBOOK.md) · [See a worked example](examples/booking.md) · [Set up a coding assistant](PLATFORMS.md)

## Try it in any chat

> Review this idea without editing anything. I want the booking form to stop creating duplicate appointments when someone taps twice. Use the current form and API. Give me the smallest complete change, a test that would fail today, and any decision that would change your approach.

The important question is whether a retry after a lost response can also create two appointments. A disabled button alone cannot answer it. [Follow the example](examples/booking.md) from first brief to handover.

## Use it with a project

1. Read [the working agreement](AGENTS.md). Check existing rules first. If you have equivalent guidance, keep it. For an existing setup use the comparison prompt in the playbook.
2. Choose only the tools you use. For a trusted local Git checkout, preview missing files with Python 3.9+ from this kit's folder.

~~~sh
python3 install.py /path/to/project --agents codex claude gemini copilot
~~~

3. After checking the destination and any REVIEW lines, repeat with `--apply` to add missing files. Check your project's Git status and read each new file. No package installation, network access, staging or commits are needed.

The installer keeps existing files byte for byte. REVIEW means a manual comparison is needed. It checks filenames, not the meaning of your rules. It always includes root AGENTS.md. Adapters point to that file. If a project uses a different source of truth, integrate by hand. Run on a stable checkout with one writer. On an interrupted write inspect new files before continuing. To undo, remove only unchanged files listed as ADDED in that run.

4. Open a new assistant session. Ask it to identify the rule file it actually read, name a project constraint and describe one verification step without editing. If it cannot, attach the relevant text manually.

## Finish the work

Use [one short handover](templates/HANDOVER.md) only if continuing elsewhere. Reuse your issue tracker if it already holds the information. Compare similar tasks by corrections, elapsed time, repeated instructions, observed usage per accepted change and defects found later. Record unknowns honestly. No tracking is built in.

## Contribute

Run `python3 -B -m unittest discover -s tests` from this directory. Include a synthetic example and expected behaviour for new features. Keep client files, secrets, personal details and real logs out of contributions. Report sensitive issues privately to the repository owner.

These templates provide guidance. They cannot grant permissions or guarantee that an assistant follows instructions.

## Licence

[MIT](LICENSE) · Jaimin Valand
