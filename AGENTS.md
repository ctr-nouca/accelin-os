# AGENTS.md

Guidance for people and coding agents working in this repository.

## Project state

- This repository currently contains project documentation only; do not describe proposed features as implemented.
- Accelin is an independent Linux distribution. Confirm the technical stack, build system, test commands, maintainers and release process before adding implementation-specific instructions.
- Do not invent project facts, compatibility claims, benchmarks, budgets, or commitments. Mark assumptions and open questions clearly.

## Change expectations

- Read [CONTRIBUTING.md](CONTRIBUTING.md), [ROADMAP.md](ROADMAP.md), and [docs/accessibility/README.md](docs/accessibility/README.md) before making relevant changes.
- Follow [the licensing guide](docs/licensing.md). Preserve third-party copyright and license notices. Do not copy external code, assets, or documentation without checking rights and attribution requirements.
- Keep documentation plain, structured, and usable with keyboard and screen readers. Use descriptive headings and links; provide text alternatives for meaningful images.
- For changes that affect users, describe impact on keyboard operation, screen reader announcements, focus, scaling, errors, and privacy as applicable.
- Add tests when an implementation and test framework exist. Record actual commands and results; never claim tests ran if they did not.
- Do not add credentials, secrets, private user data, or unreviewed generated artifacts.

## Before implementation begins

The project owner should establish architecture, supported environments, contribution and review rules, security contact, and a reproducible development setup. Update this file when those decisions are made.
