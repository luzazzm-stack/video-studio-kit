# Contributing

Ideas, fixes and new playbooks are welcome.

**The four rules of this kit**
1. **One job, one tool.** A second tool for the same job goes in only when a test shows it is better; then the old one goes out. See `workflow/TOOLS.md`. Exception: a tool the user asks for goes into its "Alternatives" table, named with a clear "pick it when" and honest limits; the main tool for the job does not change.
2. **No templates.** The kit holds ways to work, not looks to copy. A few downloaded skills bring their own ready styles; the kit uses them as the author's choice, never to copy a past film.
3. **Nothing borrowed inside.** Other people's skills are a line in `setup/sources.json`; setup downloads them from their author.
4. **Say what you tested.** Write "not tested" when it isn't.

**Add a kind of video:** copy the shape of a file in `workflow/types/` (when to use, intake, steps, quality bar, never do), then add it to the tables in `SKILL.md`, `workflow/ROUTER.md` and `workflow/WORKFLOW.md`.

**Add a video model:** if ComfyUI runs it, it needs no code (`--workflow`). A hosted service is one short function in `scripts/gen_video.py`; it must show the price and stop without `--pay-ok`.

**Before a pull request**
```
python setup/skills.py
python setup/check.py
```
Never put keys, client names or private paths in the repo.
