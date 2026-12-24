# Copywriter Pro Max v1.1

**A platform-independent copywriting and editorial skill, built by Haidar Majd Merhej.**

Copywriter Pro Max helps AI assistants create natural, original, audience-appropriate content in a user's own writing voice. It combines personalized style profiles, staged editorial review, and optional offline Python diagnostics.

## Highlights

- Clear first-use writing-style panel with three independent writing fields, existing samples, or skip and learn from feedback.
- Separate, portable writing profiles for languages and contexts.
- Fast, Professional (default) and Advanced editorial modes.
- English and Arabic support, including dialect-aware guidance.
- Offline diagnostics for sentence patterns, repeated phrases, approximate English readability, and numerical consistency.
- Proactive first-use external integration assessment, independent of the writing-style decision. Optional external tools, verified availability and explicit connection/skip choices; no mandatory API key or paid service.
- Privacy-first handling of writing samples and profile storage.

## Quick start

**Skill-capable assistants:** Download or clone this repository. Add the folder as a skill using the host's supported skill installation mechanism, then invoke `copywriter-pro-max`. The primary entry point is [SKILL.md](SKILL.md).

**Other assistants:** Copy [universal-instructions.txt](assets/universal-instructions.txt) into your assistant's custom instructions or project context. Add the reference files if the host supports them. If it can execute Python, make the scripts available as well. If not, the assistant can still use the editorial workflow in prompt-only mode.

Example request:

> Use Copywriter Pro Max to write a concise LinkedIn post in my personal voice. Skip the initial writing assessment for now.

First use presents two separate onboarding panels: **Your writing style** and **Optional external tools**. Skipping writing samples does not skip tool assessment. Hosts without interactive forms use an equivalent text-based onboarding flow. Existing users without an integration decision see the external tools panel once after upgrading.

The skill is designed to degrade gracefully across AI hosts. It was tested in ChatGPT's agent environment; individual third-party hosts and external integrations have not been live-verified. Check your host's current skill, file, persistence and script-execution support.

## Local checks (optional for developers)

Python 3 standard library only. No network access or external Python packages required.

```sh
python3 scripts/analyze.py --language en --input draft.txt
python3 scripts/analyze.py --language ar --input draft-ar.txt
python3 scripts/analyze.py --language en --source original.txt --input draft.txt
python3 scripts/validate_profile.py assets/writing-profile.json
python3 -m unittest discover -s scripts -p 'test_*.py'
```

These are diagnostic tools, not authorship, grammar, plagiarism or factual certification. The approximate readability formula is English-only; metrics do not guarantee writing quality. The AI reviewer handles editorial judgment.

## Privacy

Do not commit personal samples, real writing profiles, API keys, or private draft content to this repository. The included profile is an empty illustrative template. Obtain permission before storing real profiles or sending content to external services.

## Repository layout

- `SKILL.md` — main agent workflow
- `assets/` — portable instructions and example profile
- `references/` — voice, editorial, multilingual and integration guidance
- `scripts/` — offline diagnostics, profile validation and unit tests
- `agents/` — optional host-specific metadata

## Validation

Version 1.0: 14 automated tests and two separate forward tests (English professional copy and Syrian Arabic advertising copy) passed during development.

Version 1.1: all 14 automated tests passed again, and two further forward tests verified first-use sample/tool panels and independent external-tool assessment after skipping writing samples. No external account was connected.

## License

[MIT](LICENSE) — copyright 2026 Haidar Majd Merhej.
