<h1 align="center">Making seven games</h1>

<p align="center">
  <strong><a href="games.md">English</a></strong> &nbsp;·&nbsp; <a href="games.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <a href="../README.md#english">Skill overview</a> &nbsp;·&nbsp; <a href="../INSTALL.md">Installation</a> &nbsp;·&nbsp; <a href="https://bitendo.online/">Play on Bitendo</a>
</p>

What happens when one cat spans two full rows? Which part of a tower tips first? Each note follows one design decision from the player's first input to a specific replay check. The screenshots come from local builds.

## Catnap

<p align="center">
  <img src="images/catnap.webp" width="672" alt="The orange cat above a narrow gap on a rooftop at dusk">
</p>

**Keep each cat in one piece.** On a 9 × 15 board, press Up and then Space to fit the first orange cat into the middle gap. A dotted landing guide lets the player check the fit before committing.

Use cells to detect full rows and cat IDs to collect rewards. Gather the unique cats touching all full rows, remove them together, then let the remaining cats settle in their original poses. Check for another clear. Pose and coat combinations fill 32 album slots.

**Replay check** — Place one cat across two full rows and count it once. Replay the opening clear for 100 row points plus 90 cat points.

## Tokyo 2048

<p align="center">
  <img src="images/city.webp" width="672" alt="An isometric shopping district with its management phone on the right">
</p>

**Let the player choose when to take a risk.** Swipe to move shops or hold for about 0.3 seconds and drag to turn the board. After a rotation, map movement to the nearest street axis. Camera movement costs no turns.

Merges succeed 90% of the time by day and 80% at night. A failed pair stays put and guarantees the next attempt at that tier. If all attempts in a move fail, no new shop spawns. The player can try the same layout again.

**Replay check** — Fix the random draw at 0.85. A fresh attempt succeeds by day and fails at night. Check the guaranteed retry, then rotate and select a building.

## Rooftop Stacker

<p align="center">
  <img src="images/stack.webp" width="672" alt="A teddy bear swings above a little green car in London">
</p>

**Show where the collapse begins.** Press Space to release the hook. The object keeps some sideways momentum. A teddy bear may land safely, only for a heavy armchair to tip the stack later.

Work down from the top, accumulating mass and moment. At each contact, compare the center of mass above it with the overlap between the two supports. A gap means a miss. Crossing an edge tips the pile around that contact. The balance meter shows the direction of drift.

**Replay check** — Place a light object near an edge and add a heavy object farther out. Check that the game distinguishes missing the stack, landing off-center and destabilizing a lower layer.

## Coffee Timing

<p align="center">
  <img src="images/coffee.webp" width="672" alt="A coffee drop falling into the gold ring on the cup">
</p>

**Teach release timing before rhythm.** Twelve orders across three stops combine nine actions. Read a scale, release to stop pouring, then catch individual drops at the rim. Stamps require five, six and seven catches out of eight as the journey progresses. Optional recipe notes leave the next order one tap away.

During grinding, the timing window once lasted longer than the cooldown. Two taps could score in one rotation. Recording the rotation that already scored made the limit match the movement the player saw.

**Replay check** — Tap at both edges of one gold interval. Count a single hit, then accept a new tap on the next turn.

## ORBIT

<p align="center">
  <img src="images/orbit.webp" width="672" alt="Two separate indicators for alignment and timing above the coastal launch controls">
</p>

**Separate two demands on attention.** In this unofficial spaceflight arcade game, a yellow needle shows drift while a white line marks timing. Tap left or right to adjust, then Space to confirm. The opening cue introduces timing before adding drift.

Timing earns up to 600 points and stability contributes 400. An early press leaves room to try the same cue again. The next cue requires a fresh press, so holding a key cannot clear consecutive stages.

**Replay check** — Perfect timing with 90% stability earns 960 points. Mute the sound and check that the active window is still readable. These numbers describe game rules.

## Shengbei

<p align="center">
  <img src="images/shengbei.webp" width="672" alt="Two red divination blocks above the floor of a Chaoshan ancestral hall">
</p>

**Make the landing agree with the result.** Hold to build force and release to toss the two blocks. Force shapes their arcs. A separate draw determines which faces land upward. A mixed pair, two flat faces and two curved faces each have a distinct reading.

The game assigns the mirrored outcomes to 5,600 equally likely tickets. Enumerating them checks the distribution directly, even when a handful of casual throws looks lopsided.

**Replay check** — Count 2,826 mixed, 1,306 flat and 1,468 curved pairs. Canceling a hold should leave the count unchanged. Pressing again in midair should leave the current throw intact.

## Tokyo Drive

<p align="center">
  <img src="images/tokyo.webp" width="672" alt="A gullwing car flying over an intersection with a visible shadow below">
</p>

**One vehicle, three experiences.** The full city keeps driving, walking and vehicle changes. A test drive needs a road, camera and vehicle state. A model viewer keeps the body, both doors, hinges and opening progress. Turning the camera halfway through an opening should leave the door angle unchanged.

<p align="center">
  <img src="images/handheld.webp" width="260" alt="BitBoy mobile preview showing the held A action after a transformation">
</p>

On BitBoy, A gets the player in and out of the car. After transforming, holding A activates a continuous action. Release held inputs on help or exit, preserve the character and resume the same game instance.

**Replay check** — Press Y, hold and release A, open and close help, then visit the game description and come back. The character should persist with the held action stopped. See the [controller mapping](../skills/bitendo-retro-game-creator/references/bitboy.md) and [three extraction examples](../skills/bitendo-retro-game-creator/references/tokyo-drive.md) in Chinese.

---

These examples were built and ported locally. **Bitendo MCP uploads are now available.** Connect Bitendo MCP to upload a private draft from Codex. The creator signs in to claim it and decides when to publish.
