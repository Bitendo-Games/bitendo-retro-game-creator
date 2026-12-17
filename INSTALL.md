<h1 align="center">Install Retro Game Creator</h1>

<p align="center">
  <strong><a href="INSTALL.md">English</a></strong> &nbsp;·&nbsp; <a href="INSTALL.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <a href="README.md#english">Skill overview</a> &nbsp;·&nbsp; <a href="docs/games.md">Making seven games</a> &nbsp;·&nbsp; <a href="https://github.com/Bitendo-Games/bitendo-retro-game-creator/issues">Report an issue</a>
</p>

## Ask Codex to install the skill

Paste this into Codex. The link points directly to the folder containing `SKILL.md`.

```text
Install bitendo-retro-game-creator from this GitHub folder. If it’s already installed, show me the existing location first.
https://github.com/Bitendo-Games/bitendo-retro-game-creator/tree/main/skills/bitendo-retro-game-creator
```

Restart Codex and try the first round below in a new chat. Bitendo Publish, model Remix and the slicing tools are included.

## Install manually

1. [Download the repository ZIP](https://github.com/Bitendo-Games/bitendo-retro-game-creator/archive/refs/heads/main.zip) and extract it, or use an existing local checkout.
2. Copy the entire [skills/bitendo-retro-game-creator](skills/bitendo-retro-game-creator) folder into `~/.codex/skills/` or your custom `$CODEX_HOME/skills/`. Keep `agents/`, `assets/`, `references/` and `scripts/` together.
3. Check for `~/.codex/skills/bitendo-retro-game-creator/SKILL.md`. When updating, back up the old folder outside the skills directory, keep one active copy and restart Codex.

## Try a first round

> $bitendo-retro-game-creator Make a one-button rooftop delivery game. Hold to charge and release to jump. Show my time when I deliver the parcel and let me retry instantly if I fall. Give me a local HTML file and keep it offline.

Open the game and try a short press and a long one. Can you reach the next roof? After a fall, check that retrying resets the timer. Then ask “Keep the jump distance and brighten the landing cue.” You can discuss games in English or Chinese. Use the `$` name above to select the skill explicitly.

## Tools for specific tasks

| Goal | What you need |
| --- | --- |
| [Build a local showcase](skills/bitendo-retro-game-creator/references/showcase.md) | Python 3.10+ with the standard library |
| [Validate a submission ZIP](skills/bitendo-retro-game-creator/references/port.md) | Pillow in the same Python environment |
| [Slice four views or articulate a model](skills/bitendo-retro-game-creator/references/sprite-stacking.md) | Pillow and NumPy |
| [Prepare a Xiaohongshu Mini Tool](skills/bitendo-retro-game-creator/references/xiaohongshu.md) | Official platform tools and account authorization for test uploads |

**Bitendo MCP uploads are now available.** You can playtest, port and package locally without MCP. To upload from Codex, connect Bitendo MCP separately and check that `create_draft` is available. Open the private link to playtest, then sign in, claim the draft and confirm publication before sharing the public link.

## Common questions

**The skill is missing.** Check for an extra repository folder in the path. `SKILL.md` and `scripts/` should be siblings. Restart Codex and type `$bitendo-retro-game-creator` in a new chat.

**Already have a game?** Open the project and describe how it plays today. For example, “My game only works on a phone in portrait mode. Keep touch controls, add desktop keyboard and mouse support, and adapt it for BitBoy.” Codex can [test all three modes](skills/bitendo-retro-game-creator/references/adaptation.md) on a local copy. For a new game, expect a concrete adaptation proposal once the controls settle.

**Where are the examples?** [Making seven games](docs/games.md) pairs screenshots and design decisions with replay checks. The original projects maintain their game source and playable files.

<p align="center">
  <a href="README.md#english">Skill overview</a> &nbsp;·&nbsp; <a href="https://bitendo.online/">Play on Bitendo</a>
</p>
