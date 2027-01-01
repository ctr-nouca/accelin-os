# Preparing a public release

The website currently lists no public operating system image. Website deployment and OS release are separate operations. Keep candidate images, private test results and keys outside this repository.

1. Confirm the intended audience, version, channel, release date, architecture, supported devices and redistribution rights. Review source availability and third-party notices. Obtain approval for the exact files to be published.
2. Test the final artifact on the stated hardware. Record keyboard and speech results for boot, installation, sign-in, desktop and recovery. Include known limitations, backup requirements and supported upgrade or rollback paths. Mark untested workflows explicitly.
3. Generate the SHA-256 entry locally from the final artifact. From the repository root run `python _web/release_checksum.py PATH_TO_FILE`. The command prints one line containing a lowercase digest, two spaces and the base filename. Save this line as UTF-8 text in a separate SHA256SUMS file outside the repository. Use one entry per file for this helper.
4. Run `python _web/release_checksum.py PATH_TO_FILE --check PATH_TO_SHA256SUMS` against a second copy. A mismatch returns a nonzero exit code. The helper does not sign files or establish the identity of the publisher.
5. Prepare a draft GitHub release with accessible notes, exact filenames, byte sizes, checksums and the agreed authenticity verification process. Review all assets before publishing. Never present GitHub source archives as installer images.
6. After release approval and publication, verify the public files from a fresh download. Update the bilingual summaries in _web/pages.txt and the release pages in _web/releases.py, including the status cards, links to the exact release, mirrors, archive and any superseded warnings. Check the homepage, funding and roadmap wording for consistency.
7. Rebuild with `python -B -X utf8 _web/build.py`. Run _web/check.py and _web/check_releases.py. Verify links, keyboard navigation and screen reader announcements in both languages. If an artifact is withdrawn, remove its download links and post a dated explanation with the affected version.

## Beta decision record

Use this blank checklist in a private review workspace for each candidate. The public worksheet on the Beta releases page is for planning and observations. Downloading it does not enroll anyone. Keep enrollment and distribution closed pending approval.

Record the candidate identifier, scope (private evaluation or public beta), review date, reviewer, decision and next review point. Keep names of participants, raw recordings, device identifiers and confidential issues out of public records.

For each item record the outcome (passed, blocked, untested or not applicable), supporting evidence, unresolved risks and the person responsible for follow-up.

1. Confirm funding before private beta preparation. Identify the intended audience, supported configurations, consent process, support channel and withdrawal procedure before recruiting.
2. Review the exact candidate on the proposed hardware and keyboards. Include startup speech, installer warnings, sign-in privacy, desktop navigation, visual scaling, reader recovery and shutdown. Separate physical device results from virtual machine recordings.
3. Document any task that requires sighted assistance, loses speech or risks data loss. Review severity and workarounds with testers. Stop affected tests immediately if the next action cannot be identified safely. Retest fixes on the candidate proposed for distribution.
4. Confirm known limitations, including the status of emergency shell speech, in accessible notes. Record which combinations of hardware and assistive technology have not been tested.
5. Review dependency and licensing obligations, source publication commitments, security reports, image provenance and recovery instructions. Follow the artifact checks above.
6. Record a decision to hold, authorize limited evaluation or authorize public release. A private evaluation decision does not authorize public distribution. Record explicit project owner approval for the specific audience and files before changing the website.

When status changes, update _web/pages.txt, _web/beta.py and _web/releases.py together. Regenerate both worksheets and verify that no outdated enrollment text or stale download link remains.
