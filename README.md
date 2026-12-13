<h1 align="center">Bitendo · Retro Game&nbsp;Creator</h1>

<p align="center">
  <strong><a href="README.md">English</a></strong> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <strong>Turn a game idea into a playable cartridge</strong>
</p>

<p align="center">
  <a href="INSTALL.md">Install</a> &nbsp;·&nbsp; <a href="docs/games.md">Game notes</a> &nbsp;·&nbsp; <a href="https://bitendo.online/">Play on Bitendo</a>
</p>

**Retro Game Creator** is a Codex skill for making retro games. Start with a rule as simple as “release to jump,” a set of pixel models, or an HTML game you already play. Try a round in the browser, tune the part that feels off, then turn it into a BitBoy cartridge with cover art, controls and a playable preview.

<p align="center">
  <img src="docs/images/launch/cover-en.webp" width="672" alt="BitBoy cartridges for Catnap, Tokyo 2048, and Mr. Bean’s Car">
</p>

## Play the first round

> Make a one-button delivery game. Hold to charge, release to jump between rooftops. Give me one delivery and an instant retry if I fall.

The first build needs two rooftops, a parcel and a jump. Did you fall short or sail past the landing? If you keep releasing too late, ask Codex to change only the landing cue. Keep the jump distance and score the same. Play again with the sound off to see if the new cue helps.

| What you have | What to ask Codex |
| --- | --- |
| A rule to work out | One cat spans two rows. If I clear both at once, how many cats should I collect? Walk me through two scoring options. |
| A set of pixel buildings | Merge shops into towers. When I rotate the board, keep my swipes aligned with the streets. |
| An HTML game | Keep keyboard controls and map jump to A on BitBoy. Check that returning from Help never triggers a stray jump. |

[Install in Codex](INSTALL.md) · [Read the seven game design notes](docs/games.md)

## Turn one model into a game

<p align="center">
  <img src="docs/images/launch/tokyo-2048-en.webp" width="672" alt="Tokyo Tower rises above pixel shops on the Tokyo 2048 board">
</p>

In [Tokyo 2048](docs/games.md#tokyo-2048), **105 pixel slices** stack up to form Tokyo Tower. Build a collection of shops, stations and high-rises the same way and place them on a 4 × 4 board. Swipe a street to merge matching buildings. Eventually, two Skytrees become Tokyo Tower.

Now give players a reason to hesitate. The chance of a successful merge drops from 90% by day to 80% at night. A failed attempt leaves both buildings standing and guarantees the next merge at that tier. Do you wait for sunrise or take a chance while the corner is still open?

**Related project** · [Daniel White’s Sprite Stacking](https://github.com/danielwh2/sprite-stacking) shows how to turn four pixel art views into a stack of slices you can rotate in 3D.

## Download a Remix model and give it a new home

<p align="center">
  <img src="docs/images/launch/tokyo-drive-en.webp" width="672" alt="Godzilla turns toward a corner shop and fires a blue beam in Tokyo Drive">
</p>

In [Tokyo Drive](docs/games.md#tokyo-drive), Godzilla turns a corner and the beam stays attached to its mouth. When you move the character to a new city, what should travel with it?

Download a [Remix kit](skills/bitendo-retro-game-creator/references/model-remix.md) that permits reuse. Keep the credits, animations and beam effects. Turn the model in the standalone example to check the beam stays in place. In your game, decide where the character moves, what it hits and how the buildings react.

## Ask Codex to upload a playtest

<p align="center">
  <img src="docs/images/launch/codex-en.webp" width="672" alt="A request to upload Catnap through Codex, with its cover on the BitBoy screen">
</p>

[Catnap](docs/games.md#catnap) tracks each cat on a 9 × 15 board. Even if one cat touches two full rows, you collect it once. Use the built-in Bitendo Publish tools to create a local preview. Rotate a cat on BitBoy, drop it into the gap and check your collection and score.

> Upload this build of Catnap to Bitendo so I can playtest it first.

**Codex A2A uploads** use Bitendo MCP, currently in testing. An upload creates a temporary draft. Claim it on the site and confirm publication to get a public link. Catalog listing has a separate review. Local development, porting and packaging work without MCP.

## Bring Catnap to Xiaohongshu Mini Tools

<p align="center">
  <img src="docs/images/launch/xiaohongshu-en.webp" width="672" alt="Catnap’s portrait cover beside a playable Xiaohongshu Mini Tool on a phone">
</p>

Start with the mobile web game, keep the square cat icon and add a 3∶4 portrait cover. Ask Codex to package the game for offline play, then try it on your phone. Can you see the landing spot under your thumb as you rotate? Is the last cat still in your collection when you return to the app?

The [Xiaohongshu Mini Tools guide](skills/bitendo-retro-game-creator/references/xiaohongshu.md) covers platform tools, account authorization, package checks and test uploads. Once you approve the phone preview, you decide when to submit it for review.

## What you take home

- **A playable build.** Get the game entry point, source or rebuild instructions, controls and playtest notes. For a port, keep the original and compare it with a working copy.
- **English and Chinese editions.** New releases include [localized copy](skills/bitendo-retro-game-creator/references/localization.md) and two independently composed covers by default. Check menus, tutorials and results in each language.
- **Publishing materials.** Request a local showcase, BitBoy controls and a submission ZIP for each language. The [porting and packaging guide](skills/bitendo-retro-game-creator/references/port.md) covers offline play, pause, focus loss and recovery.

## Credits

This skill brings together Bitendo’s game design and publishing tools. Parts of the slicing tools and reference material are adapted from Daniel White’s [sprite-stacking](https://github.com/danielwh2/sprite-stacking) under its [MIT license](skills/bitendo-retro-game-creator/references/LICENSE-sprite-stacking.txt).

<p align="center">
  <a href="INSTALL.md">Installation</a> &nbsp;·&nbsp; <a href="skills/bitendo-retro-game-creator">Skill files</a> &nbsp;·&nbsp; <a href="https://github.com/Bitendo-Games/bitendo-retro-game-creator/issues">Report an issue</a>
</p>
