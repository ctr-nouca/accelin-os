# Contributing to Accelin

The founder reports a demonstration build. This repository contains documentation only. You can start by reviewing a workflow in the [roadmap](ROADMAP.md) and describing the keyboard actions, spoken feedback and recovery steps you would expect.

## Ways to contribute

- Share a concrete accessibility barrier or use case, without disclosing someone else’s personal or medical information.
- Review goals, architecture proposals, and documentation for clarity and practical accessibility.
- Help define user research, test methods, packaging, localization, or development workflows.
- Propose implementation work once the technical direction and component boundaries are clear.

## Before opening a change

1. Check existing issues and discussions to avoid duplicate work.
2. For a large or user-visible change, open an issue first and describe who benefits, the problem, and how success could be checked.
3. Keep changes focused. Do not include credentials, private user data, or third-party material unless its rights and license are clear.
4. Submit original work under the [terms for the relevant component](docs/licensing.md). Identify third-party material and preserve all required credits and notices.

## Accessibility review

For changes to software or user-facing materials:

- Describe keyboard operation, focus order, names/roles/states, and screen reader behavior where relevant.
- Include manual checks with the assistive technologies and environments actually available; state their versions when known.
- Test both successful and error paths, text scaling or zoom, and reduced-motion preferences where applicable.
- Do not treat automated checks as proof of accessibility. Invite feedback from people who use the affected features.
- Provide text alternatives for meaningful images and avoid relying on color, position, or sound alone.

See [docs/accessibility/README.md](docs/accessibility/README.md) for the developing project checklist.

## Pull requests

A pull request should explain:

- The problem and intended outcome.
- What changed and what remains incomplete.
- Accessibility impact and evidence, including limitations or untested combinations.
- How the change was checked. If it cannot be tested yet, say so.
- Any dependency or third-party license implications.

Use clear, respectful language. Maintainers should make review requests actionable and avoid requiring contributors to disclose disability or identity.

## Communication and conduct

Be considerate, patient, and specific. Critique ideas and implementation, not people. Do not discriminate, harass, or share private information. The project has not yet adopted a formal Code of Conduct; maintainers should choose and publish one before opening broad community participation.

## International collaboration

English is the initial coordination language for repository materials unless maintainers decide otherwise. Use plain language, explain acronyms, and avoid idioms where possible. Contributions in other languages are welcome; include the language and locale where useful. Translation should preserve meaning and accessibility semantics, not just visible text. No translation toolchain or locale policy has been selected yet.

## Review and decisions

Describe the user need in an issue before proposing substantial changes. Use a focused pull request for documentation changes. Keep decisions and summaries in writing so contributors across time zones can participate. See the [project contact](README.md#founder-and-contact) for collaboration enquiries.
