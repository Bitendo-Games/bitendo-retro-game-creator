# Bitendo-Retro Game Creator

**English** · [简体中文](README.zh-CN.md) · [Install](#install-in-codex) · [Making seven games](docs/games.md) · [Bitendo](https://bitendo.online)

![BitBoy cartridges for Catnap, Tokyo 2048, and Mr. Bean’s Car](docs/images/launch/cover-en.webp)

Use this Codex skill to build a playable first round. Already have an HTML game? Keep its mechanics, map the controls to BitBoy, and give it a cartridge with cover art, instructions, and a playable preview.

## Turn models into a game

![Tokyo Tower rises above pixel shops on the Tokyo 2048 board](docs/images/launch/tokyo-2048-en.webp)

In [Tokyo 2048](docs/games.md#tokyo-2048), 105 pixel slices stack up to form Tokyo Tower. Put the buildings on a 4 × 4 board and give matching pairs a merge rule. Now a player can swipe two Skytrees together to build Tokyo Tower.

**Related project** · [Sprite Stacking by Daniel White](https://github.com/danielwh2/sprite-stacking) shows how to turn four pixel art views into a stack of slices you can rotate in 3D.

## Remix a model in your game

![Godzilla turns toward a corner shop and fires a blue beam in Tokyo Drive](docs/images/launch/tokyo-drive-en.webp)

In [Tokyo Drive](docs/games.md#tokyo-drive), the beam has to follow Godzilla’s mouth as the character turns. Give Codex a [Remix kit](skills/bitendo-retro-game-creator/references/model-remix.md) you have permission to reuse. Keep the model’s animation and effects, then let your game handle movement, collisions, and how buildings react.

## Share a playable cartridge

![A request to upload Catnap through Codex, with its cover on the BitBoy screen](docs/images/launch/codex-en.webp)

Use the built-in Bitendo Publish tools to make a local showcase for [Catnap](docs/games.md#catnap). Try rotating and dropping a cat on BitBoy. When it feels right, ask Codex to “Upload Catnap to Bitendo so I can playtest it first.”

**Bitendo MCP uploads are in testing.** An upload creates a temporary private draft. Claim it on the site and confirm publication before sharing a public link. Catalog listing is reviewed separately. You can build, port, and package games locally without MCP.

## Adapt Catnap for Xiaohongshu

![Catnap’s portrait cover beside a playable Xiaohongshu Mini Tool on a phone](docs/images/launch/xiaohongshu-en.webp)

Start with the mobile web version, reuse its square icon, and add a 3:4 portrait cover. Ask Codex to build the offline package. On a phone, check whether your thumb blocks the landing spot as you rotate and drop a cat.

The [Xiaohongshu Mini Tools guide](skills/bitendo-retro-game-creator/references/xiaohongshu.md) covers the official platform skills, account authorization, and test uploads. Approve the phone preview before submitting for review.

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

## Credits

Combines the Bitendo game design and publishing workflows. Includes adapted [sprite-stacking](https://github.com/danielwh2/sprite-stacking) tools and references by Daniel White under the [MIT license](skills/bitendo-retro-game-creator/references/LICENSE-sprite-stacking.txt).
