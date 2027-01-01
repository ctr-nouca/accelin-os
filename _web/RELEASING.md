# Preparing a public release

The website currently lists no public operating system image. Website deployment and OS release are separate operations. Keep candidate images, private test results and keys outside this repository.

1. Confirm the intended audience, version, channel, release date, architecture, supported devices and redistribution rights. Review source availability and third-party notices. Obtain approval for the exact files to be published.
2. Test the final artifact on the stated hardware. Record keyboard and speech results for boot, installation, sign-in, desktop and recovery. Include known limitations, backup requirements and supported upgrade or rollback paths. Mark untested workflows explicitly.
3. Generate the SHA-256 entry locally from the final artifact. From the repository root run `python _web/release_checksum.py PATH_TO_FILE`. The command prints one line containing a lowercase digest, two spaces and the base filename. Save this line as UTF-8 text in a separate SHA256SUMS file outside the repository. Use one entry per file for this helper.
4. Run `python _web/release_checksum.py PATH_TO_FILE --check PATH_TO_SHA256SUMS` against a second copy. A mismatch returns a nonzero exit code. The helper does not sign files or establish the identity of the publisher.
5. Prepare a draft GitHub release with accessible notes, exact filenames, byte sizes, checksums and the agreed authenticity verification process. Review all assets before publishing. Never present GitHub source archives as installer images.
6. After release approval and publication, verify the public files from a fresh download. Update the bilingual summaries in _web/pages.txt and the release pages in _web/releases.py, including the status cards, links to the exact release, mirrors, archive and any superseded warnings. Check the homepage, funding and roadmap wording for consistency.
7. Rebuild with `python -B -X utf8 _web/build.py`. Run _web/check.py and _web/check_releases.py. Verify links, keyboard navigation and screen reader announcements in both languages. If an artifact is withdrawn, remove its download links and post a dated explanation with the affected version.
