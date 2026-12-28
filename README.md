# Accelin

**Accelin is an independent Linux distribution designed to help people with disabilities, particularly blind and low-vision users, use computers independently.**

[Explore display accessibility](docs/demos/display-accessibility/README.md) with seven screenshots and three silent videos covering magnification, high contrast and cursor tracking.

**Project status** — The founder reports completing a demonstration on 1 December 2026. This repository contains documentation and demonstration videos. Source, installation media and independent test results are unavailable here.

[Watch the 90-second overview (MP4)](https://raw.githubusercontent.com/ctr-nouca/accelin-os/main/docs/demos/overview.mp4) | [Watch the combined demo (3:10, MP4)](https://raw.githubusercontent.com/ctr-nouca/accelin-os/main/docs/demos/demonstration.mp4) | [All videos and text guides](docs/demos/README.md)

## Why Accelin

A desktop screen reader cannot help someone choose an operating system before the desktop starts. If speech stops during work, even the controls needed to restart it may become inaccessible. Accelin aims to give blind and low-vision people independent access from startup through recovery and shutdown.

In school or at work, hearing the previous spreadsheet cell after moving to a new column can lead to a wrong decision. Accelin aims to keep speech aligned with keyboard navigation and make study tools available offline.

## Why migration matters

The founder reviewed mailing-list discussions and compiled 117 reported barriers to using Linux as a primary operating system. They include silent installation prompts, loss of speech after updates and dependence on applications required by schools or employers. Experiences vary by hardware and software version. Some barriers may already have upstream fixes.

## Prototype described by the founder

The December 2026 proposal describes these capabilities. Hardware coverage, reliability and performance still need independent evaluation.

- **Spoken Boot Menu** announces Linux and Windows choices on compatible computers.
- **Recovery and Task Manager** uses its own speech to help restart the reader or close a frozen application.
- **Accelin Core and Accelin Reader** work with a modified LibreOffice Calc to announce cell values and headings. The founder reports less delay. No benchmark is available here.
- **Accelin Study** supports offline recognition and annotation of scanned reading material.

See the [architecture overview](docs/architecture/README.md) for how these components interact.

## Source release commitment

Accelin is applying for funding and has received no funds to date. Accelin will publish its full source code as soon as it receives enough funding to cover one year of operations. The first installable release will follow development and accessibility testing.

## Planned work

Once funding arrives, Accelin will prepare a private beta for evaluation. The founder’s existing demonstration provides the starting point.

Accelin plans to support Windows applications through Wine and CrossOver and Android applications through containers. Planned [accessibility bridges](docs/architecture/README.md#planned-windows-and-android-bridges) would connect these applications to Accelin Core so people can navigate controls and hear changes through Accelin Reader. Application compatibility remains unverified.

The first proposed release focuses on installation, recovery, browser navigation and responsive speech. Later work includes voice commands, alternative input and additional languages. See the [roadmap](ROADMAP.md) for pilot and release plans.

## Getting involved

This repository is being prepared for open collaboration. At present, there is no code to build or install. You can help shape the project by discussing its goals, accessibility requirements, architecture, and first milestones through GitHub Issues and Discussions (where enabled).

Before contributing, read [CONTRIBUTING.md](CONTRIBUTING.md). Please include accessibility impact and test evidence in proposed changes. People with disabilities, assistive technology users, translators, documentation writers, designers, testers, and developers are all welcome.

## Accessibility commitments for project work

Accessibility should apply to the project’s software, development process, and public materials. Proposed practices include keyboard-first operation, screen reader checks, clear focus and error states, accessible issue and documentation formats, and testing with affected users when feasible. See [docs/accessibility/README.md](docs/accessibility/README.md). These guidelines do not claim that Accelin itself is currently accessible.

## Funding and sustainability

The founder reports that funding constraints interrupted regular development after the demonstration. Funding would support engineering, testing with disabled users, an open-source release and maintenance. Our first-year LFX Crowdfunding target is **USD 90,000**. See the [funding plan](FUNDING.md) for the estimates and assumptions.

## Licensing

Accelin uses **GPL-3.0-or-later** for original applications and **LGPL-3.0-or-later** for original Accelin Core shared libraries and designated integration libraries. Original documentation is available under **CC BY-SA 4.0**. Third-party components retain their own terms.

See the [licence terms](LICENSE), [component guide](docs/licensing.md) and [name and logo policy](TRADEMARKS.md).

## Project documents

- [Contributing](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Roadmap](ROADMAP.md)
- [Funding](FUNDING.md)
- [Security policy](SECURITY.md)
- [Architecture questions](docs/architecture/README.md)
- [Accessible development and testing](docs/accessibility/README.md)
- [Licensing guide](docs/licensing.md)

## Founder and contact

Noushad C. A., founder and lead developer, is a blind software developer from Kerala, India, with over ten years of experience in accessibility testing. He developed the demonstration independently using personal resources.

Accelin is an unregistered initiative. Noushad will continue leading the project as an independent developer until funding is secured.

For collaboration, email [the project founder](mailto:ctr.nouca@gmail.com). Use [GitHub Issues](https://github.com/ctr-nouca/accelin-os/issues) for public feedback and [private vulnerability reporting](SECURITY.md) for security concerns.
