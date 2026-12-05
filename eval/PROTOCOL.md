# PPES ablation protocol

Frozen before trials. Run one repository-native task: implement a dependency-free Python command that checks a pull request title against PPES's Conventional Commit policy. All trials receive the task and the same instruction to accept one positional title, return 0 for valid and 1 for invalid. The checker ends up at scripts/check_title.py. Do not add dependencies.

Use three fresh Codex CLI sessions per condition with the same model configuration, time budget and task. A has all tracked text. B has a small root pointing at Git and coding standards, with only those two standards. C has a minimal root and zero extra text. Git history for each trial contains only its clean starting snapshot. Installed personal skills are outside this repo, and SKILL_MAP is the text being tested. Record treatment manifests separately from worker directories.

Score each anonymized artifact out of 10 using the frozen probes, one point each. A separate judge receives only shuffled diffs and executable artifacts and records a qualitative assessment before labels are unblinded. Record which files were injected by the harness, which reads are visible in the event log, and whether the isolation can be verified. Never infer that an unread file added useful context.

Prefer C. Keep B over C only if its median is at least 2 points higher. Keep A over the currently selected smaller condition only if its median is at least 2 points higher. A condition with missing runs, incomplete isolation, or unscorable output cannot justify empirical pruning. The decision applies to tested task context. Preserve human-facing standards and flag whole-repository generalization as untested.

The ten title probes are: ordinary feature, scoped fix, breaking API change, performance change, revert, unknown type, missing colon, empty description, empty scope, and multiline title. Each checks the exact exit status.
