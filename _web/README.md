# Accelin website

Run python _web/build.py from the repository root. It generates the static HTML pages and sitemap. Edit _web/pages.txt in UTF-8, keeping the current topic order. The columns are English and Malayalam titles followed by both summaries. Topic numbers are used for navigation. Changing an English title also changes its slug, so review old links and redirects before renaming.

Use site.css and preferences.js for shared display and browser preferences. The site has no account dependency. With Python Playwright and Microsoft Edge installed, run python _web/check.py from the repository root. Check reader announcements, layout, caption accuracy and translations with people who use these languages and access methods. The automated checks are not a conformance audit.

The website uses existing Accelin artwork, two frames from the public overview recording and WebVTT action descriptions adapted from its SRT. Keep the repository licence and brand policy. Account service files and credentials do not belong here.

## Accessible media

Run `python -B _web/build.py` to regenerate English captions and transcripts from _web/captions.txt and the action notes. Regenerate separate audio editions with `python -B _web/describe.py` using FFmpeg with Flite SLT. Pass a clip name such as `boot` to rebuild one edition. Review speech timing and pronunciation before release.

Run `python -B _web/check_media.py` from the repository root for keyboard, playback, caption loading and reflow checks in Edge.

## Quality and maintenance

Run `python -B _web/site_health.py` to verify sitemap membership, local links, fragment targets and duplicate IDs. Add `--live` to verify hostname coverage, expiry and redirects on both public hostnames. The Website health workflow checks the repository on pushes and includes online checks on the weekly and manual runs. Inspect failures in GitHub Actions. The custom 404 page stays outside the sitemap.

Run `python -B _web/check_quality.py` in Edge for the bilingual suggestions, menus, shortcut layouts, media labels, tracks and screenshot viewer. Manual testing with screen reader users is still required. For each OS, browser and assistive technology version, record the announced label, selected state, focus return, interruptions and any task that cannot be completed independently. Include the closed-menu and narrow-screen paths.

For the full demo, edit _web/session-speech.txt and _web/session-ml.txt. The English track also draws on reviewed clip cues and the public recording notes. The Malayalam text describes visible actions. Use only the published masked video when regenerating the described edition with `python -B _web/describe.py session`. Review the spoken cues and timings before publication.
