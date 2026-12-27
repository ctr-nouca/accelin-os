# Accessibility in development and documentation

Accelin’s goal is accessible computing. Project materials should make accessibility work concrete and reviewable without claiming the platform is already accessible.

## Design and implementation checklist

For each user-facing change, consider:

- Can every operation be completed with a keyboard? Is focus visible, logical, and restored after dialogs or errors?
- Do controls expose useful accessible names, roles, values, and state changes to assistive technology?
- Are announcements timely and concise? Are they duplicated, missing, or overwhelming?
- Do text scaling, high contrast, themes, and reduced-motion preferences remain usable?
- Are status and errors communicated without relying on color, position, sound, or timing alone?
- Can users recover from an error without losing work? Are privacy and sensitive spoken output considered?

## Testing

Testing should combine automated checks where applicable with manual checks using the actual target platform and assistive technologies. Record the hardware, OS or image, desktop/session, assistive technology, versions, steps, expected result, observed result, and limitations. Test keyboard-only flows, focus behavior, screen reader output, setup and recovery, and relevant text scaling or contrast settings.

Automated scans can find some issues but cannot establish that a workflow is understandable or usable. Invite people with disabilities to participate in prioritization and evaluation when possible. Participation must be voluntary and accessible; do not ask contributors to disclose a diagnosis as a condition of joining.

No supported configuration or test matrix has yet been selected. Do not state compatibility until it has been checked.

## Documentation and collaboration

Use semantic headings, descriptive link text, meaningful alt text, captions or transcripts for media, and plain language. Keep instructions linear and avoid conveying meaning through color alone. Document prerequisites and expected results. Announce language and locale for translations and preserve the source document’s structure and accessibility meaning.

## Feedback

When reporting an accessibility issue, describe the task, barrier, environment, assistive technology if relevant, expected behavior, and observed behavior. Share only information needed to reproduce the issue; avoid personal or medical details.
