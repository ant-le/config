# Workspace access and runtime failures

Use the active harness's native workspace and delegation support before adding
wrappers or changing permissions. These checks apply to every configured seat;
providers can enforce different access boundaries.

## Bind the target

Verify the coordinator's real checkout and candidate revision. A path in a prompt
or shell working-directory change does not necessarily bind the provider's native
file reader to that checkout. Use a supported workspace binding when available.
For commit-based isolated workspaces, freeze required edits before launch; dirty
files may not transfer. Otherwise supply one immutable accessible patch/artifact
and disclose its limitations. Do not repeatedly reconstruct archives for a target
that has not changed.

Include the identity check inside the substantive review, not a separate call:
report the bound workspace and revision, compare with the expected SHA, and read
one relevant target file natively. Stop on a mismatch or essential access failure;
do not broaden permissions or silently review a different revision. Adapt the
check for non-code artifacts. Reading one file proves that path, not every image
or external attachment.

## Report access and failure honestly

A native read denial is an access/configuration failure; a backend error is a
provider failure. Neither is a defect in the candidate. A reviewer that finishes
with inaccessible evidence has limited coverage; a task ending without a review
is an incomplete seat. Keep display truncation separate from actual native input
loss and confirm the latter before drawing conclusions.

Follow native completion, pending-request and cancellation contracts. A slow run
with active progress is still working. Retry only a confirmed transient failure
within the existing shared stage allowance, canceling obsolete work first. Auth
and quota problems need their own resolution. Check already-completed effects
before replaying mutating work. Prompt changes cannot fix a broken runtime;
updates require separate authorization and validation.

Retain task/run IDs, evidence links, actual model/settings, frozen target, brief
version and available request/start/completion timestamps. Separate queue delay,
execution and total waiting time. Compare equivalent workloads and coverage;
report failures and retry cost instead of attributing unexplained time to reasoning.
