# Onboarding interaction requirements

Present two visually distinct sections on first use; use the user's language. Host-native interactive cards, forms, and genuine connection actions are preferred when supported. Otherwise show an equivalent labeled plain-text form. Never claim that the skill creates a browser popup or can render controls on every host. Never invent a provider-specific connection action.

## Step 1 — Your writing style

Show one panel titled **Your writing style**:
- Brief instruction: "Write in your own words. You can answer any of these or skip and I'll learn from your writing as we go."
- Language/register if needed, with an editable/default selection.
- Three individually labeled, initially blank multiline input fields displayed together:
  1. **Tell me about yourself** — your life, interests, work or a memorable experience.
  2. **Share your opinion** — something you care about and why.
  3. **Recommend something** — a product, service or idea and why you recommend it.
- State that 100–200 words per topic is recommended, not required. Accept shorter answers, partial completion and alternate topics; no requirement to disclose private information.
- Actions: **Analyze my writing**, **Use existing samples**, **Skip and learn as we go**. Submit the actual user-entered text together when the host supports this; do not send blank samples or use example text as evidence. If the host only accepts conversation replies, invite a numbered reply with each topic, or the words "Use existing samples" / "Skip writing style".
- On submit, show a concise evidence-based profile with Confirm/Edit choices, then use session preferences; ask before persisting. Do not block the requested writing if the user declines profile storage.

## Step 2 — External tools

Show a separate panel titled **Optional external tools** in the same onboarding flow, independently of the writing-style choice. Run capability discovery before showing it. Display up to three suitable tools using rows/cards containing:
- Name and concrete purpose (e.g. English phrasing or additional proofreading).
- Status: **Connected**, **Available to connect** (verified host capability), **Requires setup** (verified viable API/connector but not enabled), or **Availability unverified** (candidate only). Never claim connection without a successful host confirmation.
- Supported relevant language(s), cost/account requirements (say unknown when not verified), and what content would leave the host.
- A real connection/recommendation action if the host actually supports it; otherwise a choice to request setup information. Do not imply an unverified candidate is immediately connectable.
- **Skip external tools / Continue without external tools**. If no integration verified or relevant, state that plainly and offer continuation; do not hide the panel.
- Keep tools optional. Do not include bundled local scripts in recommendations. Do not send user writing samples, private drafts, profile details or credentials during discovery.

On selection, use the genuine host integration workflow where available and request consent for the specified external data and cost before invoking it. If merely selected, report "selected" until connected and verified. Credentials belong in supported secret management, never in conversation. Respect an explicit no-tool choice.

## State and portability

Track calibration and integration choices separately per user/session (pending, completed, skipped); do not infer one from the other. Remember only with permission and actual persistence support; otherwise keep current-session state and offer an export of preferences if useful. An existing writing profile is not an integration decision. For upgrades, show only the missing panel. If an urgent or implicit writing task is active, deliver copy first and then show pending panels without blocking the task. If a user says skip everything or declines external tools explicitly, honor the decision. Reoffer integrations only on material changes or user request. After first-time setup, default to clean copy without the onboarding UI.
