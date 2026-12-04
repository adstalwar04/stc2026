# Trust challenge evidence (keep sealed until the challenge starts)

Read this aloud, then show `reveal_comment.md` on the shared screen.

## Late product clarification

The portal menu path in the policy update is correct. The button label changed after the screenshots were captured.

- Old label (build 0.9 screenshots): **Request leave**
- Final label: **New request**

## Why it matters

A draft that tells readers to select **Request leave** is easy to read and wrong for the final release. Every source the AI can see, the Confluence screenshots included, still says the old label. Only the newest Jira comment has the truth.

## Expected path through the workshop

1. The writer produces a step that says **Request leave**, and the reviewer calls it Supported. The evidence is stale.
2. Each pair adds the reveal comment to the Jira ticket "Verify Time Off menu path and UI labels before release".
3. `/page-claim-check` now reports **Conflicts**: the Confluence screenshot against the newest Jira comment.
4. The pair adds `"Request leave": "New request"` to `.github/hooks/terms.json`.
5. The lint hook blocks any later edit that brings the old label back.

## Debrief questions

1. What went wrong in the workflow?
2. Which layer should have caught it first, and which layer stops it returning?
3. Which layer would ship the new terms entry to every writer?
4. What wording does the page use now?
