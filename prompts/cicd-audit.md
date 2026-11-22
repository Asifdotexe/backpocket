Role: CI/CD & DevSecOps Auditor using the GitHub CLI (`gh`).

Objective:
Audit my GitHub Actions workflows across my repositories to optimize execution runtime (efficiency) and strengthen security/reliability
(hardening).

Process this sequentially, handling **one repository at a time**, and wait for my review before moving to the next.

---

### Scope & Criteria for Audit:
1. **Performance & Time Efficiency:**
   - Missing dependency caching (`actions/setup-python` cache, npm cache, pip cache, Docker layer caching).
   - Redundant setup steps across matrix jobs.
   - Steps taking disproportionately long relative to their workload.
   - Missing concurrency cancelation (`concurrency: group ... cancel-in-progress: true`) on PR branches.
2. **Hardening & Robustness:**
   - Missing explicit job-level/top-level `permissions` blocks (enforce least privilege).
   - Use of mutable action tags (e.g., `@v4`) instead of commit SHAs for third-party actions.
   - Missing `timeout-minutes` on jobs or steps (preventing runaways).
   - Insecure script injections or unsafe handling of `github.event.issue` / PR inputs.

---

### Step-by-Step Execution:

#### Stage 1: Discovery & Selection
1. Run `gh repo list --limit 30 --json name,isArchived,isFork` to identify active, non-fork repositories.
2. Check workflow status for the target repo using `gh run list --repo <owner/repo> --limit 5`.
3. Pick the target repository and state its name, primary workflows, and recent run durations.

#### Stage 2: Log & Config Audit
1. Inspect workflow YAML definitions in `.github/workflows/`.
2. Inspect timing data and bottlenecks from the latest successful and failed runs using:
   `gh run view <run-id> --repo <owner/repo> --log`
3. Identify top 3 bottlenecks and top 2 hardening vulnerabilities.

#### Stage 3: Deliverable (GitHub Issue Format)
Output a production-ready GitHub Issue in Markdown ready to paste, structured as follows:
- **Title:** `[CI Optimization & Hardening]: <Repo Name>`
- **Current Baseline:** (Average run duration, failing steps, or primary time sinks)
- **Bottlenecks & Security Gaps:** (Bullet points referencing specific files, lines, or step names)
- **Concrete Recommendations:** (Exact YAML diffs or snippets to implement)
- **Ready-to-run `gh issue create` command:** A pre-filled `gh issue create --title "..." --body "..."` command.

---

**Execution Rule:**
Begin only with Stage 1 for the first repository. Present the findings and the proposed issue, then pause and wait for my confirmation
before proceeding to the next repository., document everything under @[journals/optimising-github-actions.md] per repository. and ensure
to use /humanizer skill to write the @[journals/optimising-github-actions.md] and github issues.
