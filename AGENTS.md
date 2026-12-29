# Black Box et al. · Working agreement

Browse [the index](INDEX.en.md) or read [documents.tsv](documents.tsv) at the same revision. Each row identifies one entry by its repository-relative directory. Follow the language column for the guide or, for a code-only example, the program. Optional columns point to a claim table or input and a check script. A blank field makes no assertion about coverage. Read the guide and dependencies before running code. Preserve document IDs and check all five routes after moving a file.

Start with [README](README.en.md), [contribution guidance](CONTRIBUTING.md#en), [research record](RESEARCH.md#en) and [licensing](LICENSING.md#en). Codex and Claude share these instructions.

Read [methods](docs/methods.md#en) and [data](docs/data.md#en). Separate observed citations, semantic similarity, stance and causal claims. Report model and corpus versions, training on citation data, eligibility, observation window and missing records. Keep synthetic checks and empirical results distinct.

For the [Citation Function Network design](docs/methods.md#en), the `docs` row in [documents.tsv](documents.tsv) points to a shared guide. Select the language anchor matching the column (`ko`, `en`, `ja`, `es`, `pt-br`). Read the first design section with its [research record](RESEARCH.md#en). Keep each passage and cited work linked to its evidence, with object, function, stance and authorship distinct. Preserve unresolved attribution, repeated mentions and version boundaries. The proposal has no empirical release or implemented classifier. The example checks below do not validate its hypotheses.

Run `python -B examples/minimal/check.py` with Python 3.10+ from the repository root. B remains cited, C leads the similarity ranking, and the status of C changes from absent to unknown when coverage is incomplete.

For sentence overlap, start with the [worked example](examples/shared-sentence/README.en.md) and the [version 1 case table](examples/shared-sentence/cases.tsv). Run `python -B examples/shared-sentence/check.py` from the repository root. Check the position identifiers, pair counts and means. For B, removing only the self-pair yields zero while dropping the shared position leaves no pairs (`NA`). Keep synthetic checks separate from claims about papers.

## 역할 전환 / Role assignment

- The researcher's latest assignment controls this task. Either tool can implement or review. A new assignment supersedes an old handoff. “역할 교대” swaps the last confirmed pair. Without a known pair, ask only which role is missing. A topic alone starts source mapping and analysis. Keep unpublished drafts in a local private directory. Never assume another model participated or send material to it without authorization.
- Check the worktree, branch, outstanding changes and existing PR before edits. Preserve other sessions' work. State scope, owner, plan and acceptance test. Coordinate one writer per file. Record changes of plan and what evidence prompted them.
- **Implementer** translates the claim and prepares reproducible examples. **Reviewer** works read-only on an identified revision, derives expectations independently, looks for counterexamples and reports evidence. Keep self-checks distinct from separate review. Reproduce findings before fixing. Human decisions and unresolved differences stay visible.
- At handoff give the topic, target commit, assigned roles, relevant files, commands, results, known limits and next question. Put public evidence in the research record or PR and keep unpublished notes outside Git. Never infer completion or approval.

## Publication

- Keep all five language editions aligned. Check field-specific terms, units, direction, uncertainty, examples and links. Leave unpublished drafts and private research material outside Git.
- For each revision identify the tool provider, tool, exact model ID, reasoning effort, role and scope of every lead, support and review session. Use verified settings, document any missing evidence, and separate self-checks from external review. Reflect this in each summary and the research record. Record model identifiers unchanged in every language.
- Protect personal identifiers, private communications, authentication details, access paths and restricted source texts. Preserve scholarly citations. Check licenses, the public diff, author information, branch state and links before publishing. Respect the researcher's review and release instructions.
