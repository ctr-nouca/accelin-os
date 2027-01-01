# Roadmap

The founder reports completing a demonstration on 1 December 2026. Accelin has submitted its LFX Crowdfunding application and has received no funds to date.

## Private beta preparation

Preparation begins after Accelin receives funding. Proposed work includes selecting test hardware, reviewing dependencies, preparing the evaluation build and documenting known limitations for testers.

## Source publication

Accelin will publish its full source code as soon as it receives enough funding to cover one year of operations. The [first-year campaign target](FUNDING.md) is USD 90,000. Prepare the licensing review, third-party notices and build instructions in advance.

## Months 1–6 of funded operations — Prepare the installer

Recruit technical staff and pilot partners. Review the source and prepare build instructions, an installer, licence notices, accessible guides and a supported device list. Begin security monitoring and fixes with the first release.

## Proposed six-month review

Review installation, accessibility, security and spending against the first-year plan. Publish findings and remaining issues. This review concerns the installer and ongoing work. Source publication occurs when the funding threshold is met.

## Planned emergency initramfs shell accessibility

Work will begin when funding becomes available. If Linux cannot mount the root
filesystem, a user may need to interact with a shell before desktop speech
starts. The spoken boot menu and Recovery and Task Manager cover different
stages. Speech in this shell is not yet implemented.

On a disposable test system, simulate a failed mount. Check whether the user
can hear the prompt, review the error, edit a harmless command and read the
result independently. Record keyboard and audio devices and any loss of speech.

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

## Android compatibility testing

The [native Android runtime](docs/architecture/README.md#native-android-runtime) is implemented in the development build. The next step is to evaluate everyday tasks in third-party applications.

1. Ask users which apps they depend on. Record the app version, runtime build and device for each trial.
2. Check installation, launch and removal separately. Test a complete task with the keyboard and Accelin Reader, including focus order, announcements and recovery from an error.
3. Publish results by task, including failures and untested features. A successful launch alone does not establish accessibility.

## Planned Android gaming support

Extend the Android runtime to use the host graphics processor (GPU) for games without requiring a separate simulator or virtual machine. Proposed checks include rendering accuracy, frame pacing, input response and access to game menus with Accelin Reader. Game and GPU compatibility remain unverified.

## Planned Windows application access

Evaluate [MSAA and UI Automation](docs/architecture/README.md#windows-applications) in Wine and CrossOver separately. Check keyboard operation, speech and focus recovery for each application. No release date has been set.

## How to propose a roadmap change

Open an issue with the problem, affected users, proposed outcome, evidence or assumptions, accessibility implications, dependencies, and a way to evaluate success. Do not interpret a roadmap item as a guaranteed release date.
