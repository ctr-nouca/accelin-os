# Architecture status and questions

The December 2026 proposal describes the following design. This repository has no source or build records to establish which parts work on specific hardware.

## Startup and recovery

In supported dual-boot installations the development installer configures
Accelin’s spoken UEFI boot manager. It provides screen reading before the
selected Linux kernel starts. The boot menu integrates eSpeak NG and Flite
with the SLT voice. Arrow keys change the selection and interrupt the previous
announcement. F2 repeats the selection and Enter starts it. GRUB can still
load Linux after selection. See the [recorded sequence](../demos/boot.txt).

[Emergency initramfs shell accessibility](../../ROADMAP.md#planned-emergency-initramfs-shell-accessibility)
is planned after funding. Boot menu speech does not cover that shell.

Recovery and Task Manager uses independent speech to guide users through restarting Accelin Reader or closing an application. Restarting the main system may lose unsaved work.

The proposed design loads a separate Recovery OS into memory before the main system. Its ability to retain input and audio during a full freeze needs separate evaluation. Review input privacy, device compatibility and failure modes before recommending this configuration.

## Application feedback

In the described direct path, modified LibreOffice Calc sends the current cell value and headings to Accelin Core. Core prioritises navigation and typing so Accelin Reader can begin speaking before a long cell finishes arriving. A compatibility bridge serves applications using the Linux accessibility interface AT-SPI. Measure the two paths separately.

## Application compatibility

### Native Android runtime

The 30 December 2026 development build includes Accelin's native Android compatibility runtime. It replaces the earlier Waydroid container approach. The runtime connects to Accelin Core and Accelin Reader for keyboard navigation, text editing and spoken feedback.

Android Package Installer opens APK files. Android Application Manager lets users select an installed app, press **Delete** or choose **Uninstall**, then confirm or cancel. Confirming removal deletes the app's private data and permissions. Shared documents and the original APK remain.

#### What has been checked

Internal development checks covered installation, launching ARM64 and x86-64 test apps, keyboard navigation, Reader feedback on network permissions, and cancelling or confirming removal. These results concern specific test cases. A full installation review and tests of third-party applications on physical devices remain open.

See the [compatibility testing plan](../../ROADMAP.md#android-compatibility-testing) for how to report results.

### Planned graphics support for Android games

The goal is to let supported games use the host GPU through Accelin's Android runtime. Existing application graphics checks do not establish game compatibility. The graphics interfaces, driver requirements and supported hardware remain open design questions.

### Windows applications

The plan covers Wine and CrossOver. Evaluate each environment separately to determine which accessibility data reaches the bridge.

- **Microsoft Active Accessibility (MSAA)** — Use the IAccessible interface to read control names, roles and states and expose supported actions to Accelin Core.
- **Microsoft UI Automation (UIA)** — Map elements, properties, events and supported operations to Accelin Core.

IAccessible is part of MSAA. Keep its handling explicit within that bridge. Where both APIs report the same control, check for duplicate speech and stale focus. See [Microsoft’s comparison of UI Automation and Active Accessibility](https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-msaa).

Review distribution terms separately for Wine, CrossOver and each application before packaging. The integration plan assumes no right to redistribute third-party software.

#### Planned Windows bridge safeguards

Limit access to the authorised session. Keep password values out of speech and logs. If a bridge disconnects, announce the loss of access and provide a keyboard route back to the desktop.

## Reading and study

The proposal describes local text recognition, reading order review, bookmarks and notes in Accelin Study. Verify offline operation with sample documents and document any optional network services.

## Decisions to make with users and maintainers

1. Accelin is an independent Linux distribution. How are packages sourced, built and updated, and how are beta releases versioned?
2. **Session and desktop:** Which desktop environment, display server/session model, and login path are in scope?
3. **Accessibility stack:** Which existing Linux accessibility services and protocols should be integrated or extended? What is the project’s unique layer?
4. **First use case:** Which end-to-end task should the first prototype improve, and how will users evaluate it?
5. **Hardware scope:** Which architectures, devices, audio paths, input devices, and accessibility peripherals must work first?
6. **Packaging and updates:** Will Accelin be an installable distribution, image, set of packages, configuration, or another form? How will installation, rollback, and updates work?
7. **Security and privacy:** What data is collected, what is spoken aloud, and how are updates and privileged components protected?
8. **Build and test:** What reproducible build, CI, accessibility test, and release process can the community run?

## Architecture records

Once a decision is made, record its context, alternatives considered, accessibility evidence, tradeoffs, owner, and date in a short decision record under this directory. Keep supported configurations and known limitations current. Do not add implementation diagrams or component claims until they reflect reviewed code.
