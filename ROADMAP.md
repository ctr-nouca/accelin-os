# Roadmap

The founder reports completing a demonstration on 1 December 2026. Accelin is applying for funding and has received no funds to date.

## Private beta preparation

Preparation begins after Accelin receives funding. Proposed work includes selecting test hardware, reviewing dependencies, preparing the evaluation build and documenting known limitations for testers.

## Source publication

Accelin will publish its full source code as soon as it receives enough funding to cover one year of operations. The [first-year campaign target](FUNDING.md) is USD 90,000. Prepare the licensing review, third-party notices and build instructions in advance.

## Months 1–6 of funded operations — Prepare the installer

Recruit technical staff and pilot partners. Review the source and prepare build instructions, an installer, licence notices, accessible guides and a supported device list. Begin security monitoring and fixes with the first release.

## Proposed six-month review

Review installation, accessibility, security and spending against the first-year plan. Publish findings and remaining issues. This review concerns the installer and ongoing work. Source publication occurs when the funding threshold is met.

## Suggested acceptance checks

- Choose a system by ear on a compatible dual-boot computer. Confirm the selected system starts.
- Complete installation on a test device with speech or magnification. Check that disk changes are explained before confirmation and speech is available at sign-in.
- Restart a silent reader from the spoken console and return to an open document. Evaluate a full system freeze separately on isolated test equipment.
- Complete a browser form by keyboard and recover from a validation error without losing entered text.
- Navigate a sample Calc sheet. Compare spoken values and headings with the selected cell and measure time to first relevant speech against a documented baseline.

Record configurations, failures and limitations using the [accessibility guide](docs/accessibility/README.md). Agree on thresholds with participants before evaluating results.

## Proposed pilot in India

The proposal reports no recruited institutions or participants. It targets five institutions and 50 participants in year one, expanding to as many as ten institutions and 250 participants over five years. It proposes 18 training sessions and at least five computer configurations.

Ask participants which tasks matter to them. Record independent completion, speech delays and changes in software costs. Obtain consent and appropriate permissions for minors. Publish only anonymised findings.

## Later targets

- **Months 7–12** — Address pilot feedback and add optional dictation and voice commands.
- **Months 13–18** — Evaluate switches, one-handed joysticks and eye tracking with people with limited mobility.
- **Months 19–24** — Improve English and Malayalam speech and text recognition, Hindi text recognition and braille. Explore Tamil, Kannada and Telugu. Develop captions and visual alerts and pilot an optional assistant that requests permission before changing files or settings.
- **Months 25–60** — Maintain releases, continue security fixes, check accessibility after upgrades, support rollback and publish quarterly reports.

## Windows and Android application access

These [planned integrations](docs/architecture/README.md#planned-windows-and-android-bridges) have no assigned release date.

1. Ask users which Windows and Android tasks prevent them from moving to Linux. Select a repeatable task for each platform.
2. Evaluate MSAA through IAccessible and UI Automation in both Wine and CrossOver. Evaluate the Android accessibility bridge in a container.
3. Record whether the application launches, whether the task can be completed by keyboard with Accelin Reader and whether focus returns to the desktop after a failure. Report each result separately with application and runtime versions.

## How to propose a roadmap change

Open an issue with the problem, affected users, proposed outcome, evidence or assumptions, accessibility implications, dependencies, and a way to evaluate success. Do not interpret a roadmap item as a guaranteed release date.
