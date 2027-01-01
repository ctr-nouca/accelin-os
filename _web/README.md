# Accelin website

Run python _web/build.py from the repository root. It generates the static HTML pages and sitemap. Edit _web/pages.txt in UTF-8, keeping the current topic order. The columns are English and Malayalam titles followed by both summaries. Topic numbers are used for navigation. Changing an English title also changes its slug, so review old links and redirects before renaming.

Use site.css and preferences.js for shared display and browser preferences. The site has no account dependency. With Python Playwright and Microsoft Edge installed, run python _web/check.py from the repository root. Check reader announcements, layout, caption accuracy and translations with people who use these languages and access methods. The automated checks are not a conformance audit.

The website uses existing Accelin artwork, two frames from the public overview recording and WebVTT action descriptions adapted from its SRT. Keep the repository licence and brand policy. Account service files and credentials do not belong here.

## Accessible media

Run `python -B _web/build.py` to regenerate English captions and transcripts from _web/captions.txt and the action notes. Regenerate separate audio editions with `python -B _web/describe.py` using FFmpeg with Flite SLT. Pass a clip name such as `boot` to rebuild one edition. Review speech timing and pronunciation before release.

Run `python -B _web/check_media.py` from the repository root for keyboard, playback, caption loading and reflow checks in Edge.
