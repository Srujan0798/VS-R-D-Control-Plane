# PROTOCOL UPDATE / REPLACEMENT / ARCHIVE RULE

## New source arrives
Do not immediately duplicate or regenerate the entire protocol stack. First identify the authoritative files and project scope.

## Controlled update
1. Inventory active protocols and their project folders.
2. Identify new source and affected protocols.
3. Compare requirements and extract a precise delta.
4. Update the governing master and only affected project/version contracts.
5. Assign a unique version/date and include “supersedes” metadata.
6. Preserve old files in a clearly named archive/retired folder or repository history.
7. Remove old files from active locations only after the new files are verified, and only when the executing environment has explicit filesystem/repository access and a deletion log can be produced.
8. Run a consistency scan for duplicate active names, contradictory instructions, stale priorities and project mixing.
9. Verify the new protocol is actually present in the intended execution/control-plane location.
10. Send L1s the new authoritative contract and source delta; do not ask workers to reread unrelated portfolio material.

## Safety against destructive confusion
Never claim to have replaced or deleted local/project files unless the action was actually performed and verified. This ChatGPT conversation can generate replacement files, but it does not automatically have access to the user’s laptop Downloads, local repositories, ORCL2/Hack7/Paseo control socket or remote project folders. A user-side/external agent with authorized access must perform and verify those repository mutations.
