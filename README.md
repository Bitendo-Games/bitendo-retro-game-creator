<p align="center">
  <a href="https://bitendo.online"><img src="skills/bitendo-retro-game-creator/assets/brand/bitendo-white.svg" width="320" alt="Bitendo"></a>
</p>

# Bitendo-Retro Game Creator

**English** · [简体中文](README.zh-CN.md) · [Making seven games](docs/games.md) · [Bitendo](https://bitendo.online)

A Codex skill for talking about indie games, building a playable first round together and porting existing games to the web and BitBoy. Start with a question as small as *Why does dropping one more teddy bear feel risky?*

| [Rooftop Stacker](docs/games.md#rooftop-stacker) | [TOYKO 2048](docs/games.md#toyko-2048) | [Coffee Timing](docs/games.md#coffee-timing) |
| --- | --- | --- |
| ![A teddy bear swings over a green car](docs/images/stack.webp) | ![An isometric city board at sunset](docs/images/city.webp) | ![A drop falling toward a coffee cup](docs/images/coffee.webp) |

> **MCP uploads are in testing.** The optional Bitendo tool creates a private, temporary playtest draft. Claiming the work, publishing it and getting it listed are separate steps. The skill works locally without MCP.

**Bitendo Publish is built in.** Install only this skill to export projects, interactive components, or [Remix models](skills/bitendo-retro-game-creator/references/model-remix.md). The same installation builds showcase pages, BitBoy previews, and Xiaohongshu packages. Xiaohongshu provides its own platform skills and account authorization.

## Install in Codex

Ask Codex to install the skill with this prompt.

```text
Install the Codex skill from https://github.com/Bitendo-Games/bitendo-retro-game-creator/tree/main/skills/bitendo-retro-game-creator
```

Alternatively, download the repository and copy the entire [skill directory](skills/bitendo-retro-game-creator) into `~/.codex/skills/` or your custom `$CODEX_HOME/skills/`. Restart Codex. The three earlier skills are unnecessary. Keep one copy of the new skill.

Automatic selection is enabled for game discussions, indie game mentions, design, implementation and porting in English and Chinese. The host selects skills for each prompt. To select this one explicitly, type `$bitendo-retro-game-creator`.

## Try it

| Goal | Prompt |
| --- | --- |
| Discuss | “I played an indie game where one bad landing topples the whole stack. How could the game show me which layer gave way?” |
| Co-create | “Let’s make a one-button rooftop delivery game. Build a playable round with a quick retry. I’ll try the timing before we add levels.” |
| Iterate | “I released too late three times. Keep the scoring and make the landing cue easier to read with sound off.” |
| Port | “Take my HTML game to BitBoy. Map jump to A, keep desktop controls and check that opening help releases held input.” |
| Package | “Make a local showcase and validate a submission ZIP. Keep everything offline.” |

## What you get

1. **A playable loop.** Agree on a player action, build the shortest round that tests it, then compare success, failure and retry. Keep the existing engine when extending a project.
2. **Art and feedback.** Use flat sprites or turn a four-view sheet into stacked pixel slices. Inspect rotating parts and attach effects to the same pivots. The package includes a Canvas renderer and particle helpers.
3. **A tested port.** Work on a copy. Compare a baseline run with keyboard, touch and the chosen handheld controls. Check focus loss, pause, storage restrictions and a narrow viewport.
4. **Local delivery.** Keep the source, playable entry, controls and test notes. Optionally build a showcase and a separate submission archive. [Port and packaging guide](skills/bitendo-retro-game-creator/references/port.md) · [Skill entry](skills/bitendo-retro-game-creator/SKILL.md)

The local tools use Python 3.10+. The showcase builder uses the standard library. ZIP validation needs Pillow. The slicer and articulated model tools use Pillow and NumPy. [Multilingual editions](skills/bitendo-retro-game-creator/references/localization.md) include Chinese and English copy, two independently illustrated covers, a side-by-side review sheet and separate game packages by default. Both editions share the same pixel scale, lighting and palette. Compose each illustration around its own lettering. Keep the source art when refreshing a cover.

[Read all seven production notes](docs/games.md) for examples of scoring, attention, balance, input timing and state changes. The gallery contains compressed screenshots and design notes. Game source files and downloadable games stay with their original projects.

## Xiaohongshu mini-tools

> Use $bitendo-retro-game-creator to adapt my mobile Web game for Xiaohongshu. Reuse the square icon, create a 3:4 cover, package the offline build and stop before uploading.

The [publishing guide](skills/bitendo-retro-game-creator/references/xiaohongshu.md) covers the official development skill, local ZIP and artwork checks, browser upload, simulator testing and phone preview. The bundled Python helper runs offline. Install the official platform skills separately. Publishing requires approval of the current preview.

## Credits

Combines the Bitendo game design and publishing workflows. Includes adapted [sprite-stacking](https://github.com/danielwh2/sprite-stacking) tools and references by Daniel White under the [MIT license](skills/bitendo-retro-game-creator/references/LICENSE-sprite-stacking.txt).
