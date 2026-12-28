# How we make skills (and how to update this kit)

## What a skill is
A folder with a `SKILL.md`. Both Claude Code and opencode read the same format:
```
---
name: my-skill              # lowercase-hyphen, same as the folder name
description: What it does AND when to use it (the agent decides from this text alone, so list the trigger phrases)
---
# Body: the procedure, rules, and pointers to files in the folder
```
Optional subfolders: `scripts/` (code the agent runs), `references/` (long docs read on demand), `assets/`, `templates/`, `examples/`.
Keep SKILL.md short (a map); put the detail in referenced files the agent opens when the step needs them.

## Where skills live
| Agent | Folder |
|---|---|
| Claude Code | `~/.claude/skills/<name>/SKILL.md` (per user) or `<project>/.claude/skills/` |
| opencode | `~/.config/opencode/skills/<name>/SKILL.md` (opencode reads this one; it does not read Claude's folder) |
The installer links (junction/symlink) the kit and every downloaded skill into both folders, so one copy serves both agents.

## Writing a good skill (our rules)
1. Start from real work: write down the exact steps, commands and the user's corrections from a session that succeeded.
2. Description = triggers. Name the tasks and words a user would say ("make a promo", "reel", "thumbnail").
3. Golden rules first: every rule exists because a result was rejected. State the rule, not the story.
4. Scripts over prose for anything mechanical (screenshots, TTS, mixing, sheets). Each script starts with a usage comment.
5. No secrets and no machine-specific paths: keys in `~/.video-studio-kit/keys/`, paths relative to the script (`__file__`) or `~`.
6. Test: run each script once; run `python setup/doctor.py`; read SKILL.md as if new to the job.
7. Other people's skills are never copied into the kit. Add a line to `setup/sources.json` and `NOTICE.md`; setup downloads the newest version. A needed small change goes into `FIX` in `setup/skills.py`.

## Updating this kit
- New lesson from a video → add it to `SKILL.md` golden rules only if it applies to every video type (one line); otherwise add it to the "Rejected / never do" or "Quality bar" list of that type's playbook in `workflow/types/`. State the rule, not the story.
- New video type → add a playbook `workflow/types/<name>.md` in the same format as the others (when to use, intake, structure with timings, tools with exact relative paths, quality bar, rejected/never do), plus a row in the "Pick the playbook" table in `SKILL.md` and in the type menu in `SKILL.md` and `workflow/WORKFLOW.md` step 1. `workflow/types/custom.md` offers this after an approved one-off idea.
- Only add rules the user actually confirmed or a result proved; where there is no lesson yet, keep general craft from the downloaded skills and do not invent rules.
- New approved video → do not add it to the kit. Save only a new tool, technique or fix, never the look or the project.
- Newer version of a downloaded skill → `python setup/skills.py`. Then check that the pages it is named in still fit (`python setup/skills.py --check` lists the versions).
- New tool dependency → add it to `setup/install.ps1`, `setup/install.sh` and `setup/doctor.py`.
- Re-share: zip the kit folder (exclude `tools/node_modules` and `__pycache__`), or push it to the private Git repo, and re-run the installer on each laptop.
