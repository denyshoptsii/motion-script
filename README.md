# Motion Script

## Paste this into your agent

Open Claude Code, Codex or any agent that reads `SKILL.md` in your project and paste:

```text
Install the Motion Script skill from https://github.com/denyshoptsii/motion-script

1. Clone it into a temporary folder: git clone --depth 1 https://github.com/denyshoptsii/motion-script.git
2. Copy the folder skills/motion-script into this project's skills folder and keep the name motion-script:
   - Claude Code: .claude/skills/motion-script
   - Codex: .agents/skills/motion-script
   Create the skills folder if it does not exist. If I ask for a global install, use ~/.claude/skills or ~/.agents/skills instead.
3. Delete the temporary clone.
4. Check that motion-script/SKILL.md is in place, read it, and tell me in two sentences what the skill does plus one request I can try first.
```

Start a new chat afterwards so the agent picks up the skill.

## What it does

A writing room for Shorts, Reels and TikTok in one agent skill. Your agent finds an angle it can prove, runs a hook room, writes one paragraph a narrator can record in a single take, edits it cold against a scorecard and hands over copy with the exact words that cue each visual.

Works with Claude Code, Codex or any agent that reads `SKILL.md`. Drafts, hooks and notes come out in English.

Page with a worked example: https://www.denyshoptsii.dev/skills/short-scripts

## Install by hand

```sh
git clone --depth 1 https://github.com/denyshoptsii/motion-script.git
mkdir -p .claude/skills
cp -r motion-script/skills/motion-script .claude/skills/
```

For Codex, copy the folder to `.agents/skills/` instead. Or download the ZIP from the green **Code** button and put the `skills/motion-script` folder in the same place.

## Try it

```text
Use motion-script to write a 30-second voice-over for an editor sending a cut to a client. The folder is sorted by date added: yesterday's v03 is the new cut, and this morning someone copied the older v02 back in. Let the viewer pick before the reveal, then give me one recording paragraph and the words that cue each visual.
```

## What's inside

| Folder | Files | What it holds |
| --- | ---: | --- |
| `skills/motion-script/` | 3 | `SKILL.md` with eight working routes and a six-step method, the case index in `workbook.md`, and `CREDITS.md` |
| `guides/` | 9 | Ideas and evidence, hook room, format playbook, structure and retention, character stories, POV and chapters, voice and picture, editor's scorecard, reference and feedback |
| `examples/` | 15 | Thirteen annotated cases, a full cold edit and five studio voice-overs (Tetris, Sonic, touchscreens, Pac-Man, claw machines) |
| `templates/` | 4 | Pitch and hooks, production brief, editor handoff, interactive chapter |
| `profiles/` | 1 | Writing conventions for six Motion Studio formats |
| `scripts/` | 1 | `script_clock.py`, an offline word counter that turns a speaker's pace into a word budget (Python 3, optional) |

Everything is plain Markdown that the agent reads on demand. Nothing runs on install.

## Credits

Written and assembled by Denys Hoptsii for Motion Studio. The projects and reference work behind the method are listed in [CREDITS.md](skills/motion-script/CREDITS.md).
