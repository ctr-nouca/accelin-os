# Accelin licensing guide

The [repository licence](../LICENSE) sets the terms for original contributions. This checkout contains documentation. The following software policy guides the planned source release. The private beta and its dependencies still need a component review.

## Choosing the right terms

- **Original applications and utilities** use [GPL-3.0-or-later](../LICENSES/GPL-3.0-or-later.txt). Examples include original code in Accelin Reader, Study, Recovery and the spoken boot menu, subject to upstream requirements.
- **Reusable libraries** use [LGPL-3.0-or-later](../LICENSES/LGPL-3.0-or-later.txt) together with the GPL text. This covers original Accelin Core shared libraries and designated integration libraries. Document the boundary between a library and its host application.
- **Original documentation** uses [CC-BY-SA-4.0](../LICENSES/CC-BY-SA-4.0.txt). When sharing, retain supplied credits and notices, link to the licence and identify changes. Share adaptations under the same or a compatible licence.
- **Branding** follows the [name and logo policy](../TRADEMARKS.md).

Suggested documentation credit: Accelin contributors, [Accelin project documentation](https://github.com/ctr-nouca/accelin-os), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Add the document title and a description of any changes.

## Before distributing software

1. Record the source, version, copyright holders, modifications, licence identifiers and notices for each component. Preserve existing headers. Check rights to code, voices, fonts, dictionaries, media and bundled data.
2. Keep kernel changes compatible with the [Linux kernel licensing rules](https://docs.kernel.org/process/license-rules.html). Review modified applications such as LibreOffice against their own upstream terms. Check redistribution permission separately for commercial packages such as CrossOver.
3. Check how components link and what ships together. Resolve conflicts before distribution. For original files, use the appropriate SPDX identifier above in a comment such as `SPDX-License-Identifier: GPL-3.0-or-later`.
4. Include applicable licence texts, notices, corresponding source and build or relinking materials as required. Review these obligations before sharing any binaries, including pilot images. The fundraising schedule cannot delay obligations triggered by distribution.

The licence texts in this repository come from the [SPDX licence list](https://github.com/spdx/license-list-data/tree/main/text).
