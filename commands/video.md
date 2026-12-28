---
description: Make any kind of video with the video-studio-kit (asks the video type first)
---
Load the `video-studio-kit` skill and follow it exactly. $ARGUMENTS

1. Run the setup check from the skill (section 0). If something required is missing, tell me in one line and offer to run the installer.
2. Ask me what kind of video I want, using the skill's video-type menu (including "Other: describe your own idea"). If my message above already says the type, confirm it in one line.
3. Open that type's playbook in `workflow/types/` and ask only the intake questions that my message has not answered.
4. Follow the workflow step by step. Show me each stage (script or shot list, stills, short test) and wait for my OK before the next one.
5. Render, check quality, open the result on my screen, and tell me the file paths.
