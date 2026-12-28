# Install prompt (copy everything inside the box into opencode or Claude Code)

Open Claude Code or opencode in any folder, then paste:

```
Install the video-studio-kit on this computer. Do these steps in order. Stop and tell me if a step fails.

1. Get the kit into a permanent place: git clone https://github.com/luzazzm-stack/video-studio-kit into "%USERPROFILE%\video-studio-kit" on Windows, "~/video-studio-kit" on macOS/Linux. Already there: run git pull in it instead. No git: download the zip from that page and unpack it there.
2. Check that "SKILL.md" exists in that folder.
3. Run the installer:
   - Windows: powershell -ExecutionPolicy Bypass -File "%USERPROFILE%\video-studio-kit\setup\install.ps1"
   - macOS/Linux: bash ~/video-studio-kit/setup/install.sh
   It can take 10-30 minutes (it downloads Node, ffmpeg, Python, Chrome, voices). Wait for it to finish. If it asks for permission, tell me.
4. Check that the installer added the slash commands: "video.md" and "video-help.md" must exist in BOTH
   - opencode: ~/.config/opencode/command/   (Windows: %USERPROFILE%\.config\opencode\command\)
   - Claude Code: ~/.claude/commands/          (Windows: %USERPROFILE%\.claude\commands\)
   If one is missing, copy it there from "video-studio-kit/commands/". If the installer said another command with the same name was kept, tell me.
5. Run: python ~/video-studio-kit/setup/doctor.py   (Windows: py -3.12 "%USERPROFILE%\video-studio-kit\setup\doctor.py")
6. Show me the doctor table. If anything REQUIRED is MISSING, run its "fix:" command, then run doctor again. Repeat until all REQUIRED rows are OK.
7. Tell me: "Done. Restart opencode, then type /video to make a video, or /video-help to learn how to use it."
```

After restarting, type `/video` (or just say "make a video") and the agent asks which kind of video you want.
