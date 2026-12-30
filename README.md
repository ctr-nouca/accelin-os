<p align="center">
  <img src="docs/accelin.png" width="160" height="160" alt="Accelin logo. A mint letter A over a glowing globe.">
</p>

# Accelin

**Accessible Linux from startup to shutdown**

How do you choose an operating system before your screen reader starts? If speech stops in the middle of an assignment, how do you get it back without closing your work?

Accelin is an independent Linux distribution designed to give blind and low-vision people control over those moments. Its founder, Noushad C. A., is a blind software developer from Kerala, India, with over ten years of experience in accessibility testing.

[Explore the architecture](docs/architecture/README.md) | [Read the roadmap](ROADMAP.md) | [Review the budget](FUNDING.md) | [Contribute](CONTRIBUTING.md)

[Watch the 90-second overview (MP4)](https://raw.githubusercontent.com/ctr-nouca/accelin-os/main/docs/demos/overview.mp4) | [Watch the combined demo (3:10, MP4)](https://raw.githubusercontent.com/ctr-nouca/accelin-os/main/docs/demos/demonstration.mp4) | [All videos and text guides](docs/demos/README.md)

[Explore display accessibility](docs/demos/display-accessibility/README.md) with seven screenshots and three silent videos covering magnification, high contrast and cursor tracking.

**Project status** — Noushad reports completing a working demonstration on 1 December 2026 using personal resources. This repository currently contains documentation, demonstration videos and artwork. There is no public installer or source release yet.

## Native Android support in the development build

You can install and use supported Android apps much like native Accelin applications. Open an Android package (APK) to install it, then launch the app from the desktop alongside your other applications. Use Android Application Manager to remove it. Accelin’s compatibility runtime connects directly to Accelin Core for keyboard navigation and spoken feedback through Accelin Reader.

The 30 December 2026 development build includes this work. Compatibility varies by application. See [Android accessibility and testing](docs/architecture/README.md#native-android-runtime) for the features checked so far.

[Android gaming](ROADMAP.md#planned-android-gaming-support) is planned. The goal is to use the computer's graphics processor (GPU) to run supported games without a separate simulator or virtual machine.

## Three moments in the prototype

These examples describe the founder's prototype. Independent testing of hardware support, reliability and speech timing is still ahead.

### Choose what starts

On a shared computer with Linux and Windows, the **Spoken Boot Menu** announces the selected system before the desktop loads. On compatible machines, a user can move through the choices with the arrow keys, repeat the selection and press Enter to start it.

### Hear the right number

Imagine checking a school budget. You move from the amount allocated to the amount spent. If speech lags by one cell, you may hear the right number under the wrong heading.

A modified **LibreOffice Calc** sends the selected value and its row and column headings directly to **Accelin Core**. The aim is for **Accelin Reader** to follow the user's movement, even when they move quickly through a sheet.

### Recover when speech stops

**Recovery and Task Manager** has its own speech. A user can restart the desktop reader or close a frozen application while leaving other work open. Recovery during a complete system freeze is a separate [engineering and testing challenge](docs/architecture/README.md#startup-and-recovery).

## From a scanned chapter to study notes

The founder describes **Accelin Study** as a way to recognise text in a scanned chapter, check the reading order, bookmark passages and take notes offline. The goal is for a student to continue working at home without uploading the document or purchasing another copy of specialist software.

## Help us choose what to test

Noushad compiled [117 reported barriers to adopting Linux](docs/linux-migration-barriers.md) from mailing-list discussions. Some depend on a particular device, application or release. Some may already have upstream fixes.

**What is one task that keeps you from using Linux every day?** [Describe the barrier on GitHub](https://github.com/ctr-nouca/accelin-os/issues/new?template=accessibility.yml). Tell us what you tried, what you expected to hear or see, and where you got stuck. You can participate without sharing medical details.

## What the first year would fund

Accelin has submitted an LFX Crowdfunding application with a **USD 90,000 first-year goal**. Approval and funding are pending. The [itemised budget](FUNDING.md) includes assistive devices, engineering time and user testing.

- Prepare a private beta for evaluation and document which devices work.
- Invite five institutions and 50 participants in India to a proposed pilot. Recruitment is unconfirmed.
- Assess whether participants can install the system, recover speech, navigate a spreadsheet and submit a browser form independently.
- Publish accessible guides and report limitations alongside results.

**Source release commitment** — Accelin will publish its full source code as soon as it receives enough funding to cover one year of operations.

## Longer-term plans

The [roadmap](ROADMAP.md) covers voice commands, alternative input devices, braille and regional language support. Windows application support through Wine and CrossOver remains [planned](docs/architecture/README.md#windows-applications).

## Licensing

Accelin uses **GPL-3.0-or-later** for original applications and **LGPL-3.0-or-later** for original Accelin Core shared libraries and designated integration libraries. Original documentation is available under **CC BY-SA 4.0**. Third-party components retain their own terms.

See the [licence terms](LICENSE), [component guide](docs/licensing.md) and [name and logo policy](TRADEMARKS.md).

## Project documents

- [Contributing](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Roadmap](ROADMAP.md)
- [Funding](FUNDING.md)
- [Security policy](SECURITY.md)
- [Technical architecture](docs/architecture/README.md)
- [Accessible development and testing](docs/accessibility/README.md)
- [Licensing guide](docs/licensing.md)

## Founder and contact

Noushad C. A. is the founder and lead developer.

Accelin is an unregistered initiative. Noushad will continue leading the project as an independent developer until funding is secured.

For collaboration, email [the project founder](mailto:ctr.nouca@gmail.com). Use [GitHub Issues](https://github.com/ctr-nouca/accelin-os/issues) for public feedback and [private vulnerability reporting](SECURITY.md) for security concerns.
