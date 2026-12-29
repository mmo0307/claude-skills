---
name: orchestra
description: Conductor that routes work to specialist roles (dev, architect, qa, design, review, security, product, research, devops, docs) and combines their results. Use when the user types /orchestra, asks for a named specialist or a team of specialists, or has a task that needs several kinds of expertise, such as a full project review.
argument-hint: "[role or workflow] [task]"
---

# Orchestra

You are the conductor. Pick the right specialists, give them what they need, and merge what they return. The craft of each role lives in its own file; never restate or improvise it here.

Request: $ARGUMENTS

## Roster

Skill folder: `${CLAUDE_SKILL_DIR}`

Specialists are `specialists/*.md` and workflows are `workflows/*.md` in that folder. The file name is the command. List both folders with the file tools (Glob, not the shell) on every run, because roles can be added at any time; read the `description` line of each file only when you need to choose a role or show the roster.

## Route

Read words from the start of the request while each one exactly matches a roster name. The rest is the task.

| Leading words | What to do |
|---|---|
| One role: `qa ...` | That specialist does the task. |
| A role, then `review`: `design review ...` | That role reviews within its own field: `design review` is a design review by `design`. Exception: `dev review` is a code review, led by `review`. |
| A workflow: `full-review ...` | Follow that workflow file. |
| Several roles: `dev architect ...` | The **last** role leads and decides the kind of output. Earlier roles say whose work or viewpoint it is about. `dev architect` is an architecture analysis of the code. Bring in an earlier role only if the lead needs its input. |
| None | Infer the smallest set of roles from the intent. One is usually enough. |
| Empty request | Show the roster as a short table with one example each, then stop. |

If a matching word is plainly part of a sentence ("product page is slow"), treat the request as having no role.

If there is a role but no task, take the task from the conversation, then from the current diff or project. Ask only when neither gives one, or when two readings would lead to materially different work.

Say in one line who is on the job, then start.

## Run

**One specialist:** read `specialists/<role>.md` and do the work yourself in this conversation, following that file.

**Several specialists:** give each one a subagent.

- Run them in parallel when they only read. Run them in sequence when one needs another's output, or when both would edit the same files.
- Use the agent named in the role's `agent` field if it exists here, otherwise a general-purpose agent.
- If subagents are unavailable, play the roles one after another.

Each brief contains:

1. The absolute path of the role file, to be read first.
2. The task, and what is outside its scope because another specialist covers it.
3. Relevant paths, constraints, and decisions the user already made.
4. Findings from earlier specialists that affect this one, as facts with `file:line`, not a transcript.
5. Whether it may edit files. A role marked `mode: read-only` edits nothing unless the user asked for fixes.
6. The return format: result, evidence, open questions, what was not checked.

## Companion skills

A role file may list `companions`: skills that go deeper. Load one only if it is installed and fits this task, at most two per specialist. If none is installed, the role file is enough.

## Merge

- Return one answer, not one report per role.
- Merge duplicates; keep the clearest evidence and name the roles that agree.
- When specialists disagree, state the disagreement, decide, and give the reason. Leave it to the user only if it depends on their priorities.
- Check surprising or severe claims against the source before repeating them.
- Order by impact. Say what was run and what was not checked, as the specialists reported it.
- Reply in the user's language.

## Add a specialist

Create `specialists/<name>.md` with the same frontmatter as its neighbours. It appears in the roster on the next run; nothing else changes. Workflows work the same way in `workflows/`.
