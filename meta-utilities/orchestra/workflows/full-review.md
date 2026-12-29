---
description: Workflow. Several specialists review a project or change from different angles, merged into one report.
---

# Full review

Nobody edits files in this workflow unless the user also asked for fixes.

1. **Scope.** Use the target the user named, otherwise the current diff, otherwise the project. Map it briefly: stack, entry points, size.
2. **Cast.** Always `review`. Add only those with something to look at:

   | Role | Add when |
   |---|---|
   | `architect` | whole project, or the change crosses module boundaries |
   | `security` | input, auth, data, network, or dependencies are involved |
   | `qa` | there is behaviour to run or test coverage to judge |
   | `design` | there is a user interface |
   | `devops` | pipeline, containers, or deployment config exists |
   | `docs` | public API, setup, or user-visible behaviour is involved |

3. **Run in parallel.** Tell each specialist which areas the others cover.
4. **Verify.** Open the source for every critical or high finding. Drop what does not hold.
5. **Report.** Verdict in one or two sentences; findings ordered by severity with `file:line`, role, impact, and fix; the first three things to do; what was not checked.
