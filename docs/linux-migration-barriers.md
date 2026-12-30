# 117 reported barriers to adopting Linux

Founder Noushad C. A. compiled these observations from mailing-list discussions. They describe experiences and concerns across different systems. The list does not establish prevalence, rank severity or confirm a defect in any current release. Some items overlap or may have been resolved upstream. Individual discussion references are unavailable here.

## How to contribute evidence

Choose a number and [report a current example](https://github.com/ctr-nouca/accelin-os/issues/new?template=accessibility.yml). Include the application version and relevant assistive technology if known. Reports of successful workflows are useful too. Omit private messages and identifying information.

For example, to investigate item 41, describe what happens when switching from speakers to headphones. Does speech resume on the expected device? Can you switch back using the keyboard alone?

See the [accessibility testing guide](accessibility/README.md) and [proposed release checks](../ROADMAP.md#suggested-acceptance-checks).


## Starting and installing Linux

1. Inaccessible BIOS and UEFI interfaces.
2. Inaccessible boot-device selection menus.
3. Lack of spoken feedback in conventional GRUB boot menus.
4. Inability to independently select an operating system in dual-boot environments.
5. Inconsistent screen reader availability during operating system installation.
6. Difficulty activating speech before installation.
7. Inaccessible disk partitioning interfaces in some installers.
8. Inaccessible installation error messages.
9. Difficulty troubleshooting audio problems during installation.
10. Inaccessible pre-boot disk encryption password prompts.

## Screen reader navigation

11. Screen reader response latency following keyboard input.
12. Slow screen reader navigation through complex application interfaces.
13. Inconsistent screen reader responsiveness across applications.
14. Delayed or unsuccessful interruption of ongoing speech.
15. Unnecessary, repetitive and overlapping speech announcements.
16. Incorrect announcements of focused elements.
17. Missing announcements when application content changes dynamically.
18. Inconsistent caret movement and text navigation.
19. Lack of consistent keyboard commands familiar to NVDA and JAWS users.
20. Limited screen reader extension and add-on ecosystem.
21. Limitations in object navigation and screen review facilities.
22. Excessive dependence on application-specific screen reader workarounds.
23. Screen reader instability following software updates.
24. Difficulty independently restoring screen reader functionality after failures.
25. Inconsistent accessibility of mouse-hover information.

## Accessibility interfaces and toolkits

26. Performance limitations in the existing AT-SPI accessibility architecture.
27. Outdated or incorrect accessibility information in object caches.
28. Applications failing to expose complete accessibility trees.
29. Applications failing to generate necessary accessibility events.
30. Inconsistent accessibility implementations across graphical toolkits.
31. Differences in accessibility behaviour between GTK and Qt applications.
32. Additional accessibility configuration requirements for Electron applications.
33. Additional accessibility bridge requirements for Java applications.
34. Accessibility limitations in sandboxed applications.
35. Keyboard interception and global shortcut restrictions under Wayland.
36. Synchronisation problems between visual interfaces and accessibility information.
37. Accessibility regressions following graphical toolkit upgrades.

## Speech and audio

38. Speech synthesis latency.
39. Audio playback startup latency.
40. Delays in stopping speech playback during rapid keyboard navigation.
41. Loss of speech when switching audio output devices.
42. Difficulty configuring audio devices without screen reader feedback.
43. Limited availability of high-quality text-to-speech synthesizers compared with Windows.
44. Limited availability of suitable regional-language speech synthesizers.
45. Difficulty installing and configuring additional speech synthesizers.
46. Inconsistent speech configuration across Linux distributions.
47. Loss of independent computer access during audio troubleshooting.

## Recovery and interrupted work

48. Inaccessible operating system recovery menus.
49. Inability to independently diagnose certain boot failures.
50. Loss of screen reader access when the graphical environment crashes.
51. Loss of independent computer access when essential accessibility services fail.
52. Lack of a consistently available independent accessible task manager during graphical system failures.
53. Difficulty independently recovering unsaved work during system failures.
54. Inaccessible emergency and system maintenance environments.
55. Dependence on sighted assistance following serious operating system failures.
56. Difficulty restoring accessibility after unsuccessful software updates.
57. Lack of a consistently accessible system recovery mechanism across Linux distributions.

## Desktop navigation and settings

58. Inconsistent accessibility across desktop environments.
59. Inaccessible or partially accessible system settings.
60. Inconsistent keyboard navigation across applications and system interfaces.
61. Unfamiliar desktop interaction models for users migrating from Windows.
62. Difficulty accessing system trays, notifications and background application controls.
63. Inconsistent accessibility of application menus and launchers.
64. Difficulty independently configuring network connections.
65. Difficulty independently configuring Bluetooth devices.
66. Difficulty independently configuring advanced audio settings.
67. Unfamiliar file-system organisation for Windows users.
68. Inconsistent accessibility of graphical file managers.
69. Excessive dependence on command-line interfaces to compensate for inaccessible graphical interfaces.
70. Inconsistent accessibility of graphical software installation and management utilities.

## Applications for study and work

71. Unavailability of native Microsoft Office desktop applications.
72. Accessibility and usability differences between Microsoft Office and LibreOffice.
73. Difficulty independently working with complex spreadsheets.
74. Accessibility limitations in presentation creation and editing.
75. Inconsistent accessibility of PDF reading and editing applications.
76. Limited availability of specialised accessible document-processing applications.
77. Web browser accessibility regressions.
78. Inconsistent accessibility of email applications.
79. Inaccessible custom controls in third-party applications.
80. Accessibility limitations in Electron-based desktop applications.
81. Additional configuration requirements for accessible software development environments.
82. Accessibility limitations in professional audio recording and production applications.
83. Limited compatibility with accessible games developed for Windows.
84. Difficulty using Windows-based accessible applications through Wine.
85. Accessibility limitations in video editing applications.
86. Incompatibility with employer-mandated Windows applications.
87. Incompatibility with certain examination, training and educational applications.

## Braille and learning tools

88. Difficulty configuring refreshable Braille displays in some environments.
89. Inconsistent Braille display support during operating system installation.
90. Differences in Braille hardware compatibility and configuration across distributions.
91. Limited availability of specialised accessible educational applications.
92. Limited availability of modern, fully accessible DAISY book-reading applications.
93. Limited alternatives to established Windows-based assistive technology applications.
94. Inability to reproduce certain productivity workflows enabled by NVDA add-ons.
95. Limited availability of comprehensive, integrated accessible educational environments.

## Updates and maintenance

96. Accessibility regressions following operating system updates.
97. Accessibility regressions following application updates.
98. Delayed availability of accessibility fixes across different Linux distributions.
99. Software dependency incompatibilities affecting assistive technologies.
100. Difficulty maintaining accessibility-specific software patches.
101. Fragmentation of accessibility implementations across Linux distributions.
102. Inconsistent accessibility across different application packaging formats.
103. Discontinuation or irregular maintenance of specialised accessible Linux distributions.
104. Insufficient accessibility regression testing before software releases.
105. Dependence on a relatively small community of accessibility developers and maintainers.

## Training, support and adoption

106. Limited availability of accessibility-focused technical support.
107. Insufficient beginner-friendly accessibility documentation.
108. Limited availability of structured Linux training for blind users.
109. Considerable learning effort required when migrating from established Windows-based accessibility environments.
110. Insufficient accessibility awareness among mainstream open-source application developers.
111. Insufficient involvement of blind end users in mainstream software development and testing.
112. Insufficient institutional and financial investment in open-source accessibility engineering.
113. Limited adoption of accessible Linux environments by educational institutions and employers.
114. Dependence on proprietary Windows applications for education and employment.
115. Productivity losses caused by repeated accessibility troubleshooting and workarounds.
116. Lack of confidence in the long-term reliability and sustainability of Linux accessibility.
117. Risk of losing independent computer access when essential accessibility components become unavailable.
