# Rayman 3 (N-Gage): cheat codes and cheat keys

**Developed by RazvanG** · [github.com/razvang-dev](https://github.com/razvang-dev)

The N-Gage version of Rayman 3 has cheat codes on the world map. This repository has two things:

- **The four codes with the N-Gage keys.** They are in the untouched retail game.
- **A patch** that adds cheat keys to the levels. Two of them bring back features of the prototypes: invincibility and finishing a level.

![A level with 99 lives, the world map with every world open, and a save with 1000 lums and 50 cages](docs/preview.png)

*A level with 99 lives, the world map after the 100% code, and the save.*

**This repository does not contain the game.** For the patch you need your own dump of the retail game, "Version 2 Level 3".

## Contents

1. [Quick start](#quick-start)
2. [The codes](#the-codes)
3. [The cheat keys](#the-cheat-keys)
4. [Installing the patch](#installing-the-patch)
5. [What was found](#what-was-found)
6. [How the patch works](#how-the-patch-works)
7. [What was tested](#what-was-tested)
8. [Technical reference](#technical-reference)
9. [Credits](#credits)

## Quick start

**Without the patch:** go to the world map, **hold 1**, and type **down up down up 5 left 7 right**. You have everything.

**With the patch:**

1. Run `python add_cheat_keys.py DUMP.zip`
2. Load the new zip in the emulator.
3. In a level, **hold 1** and press **8**. Rayman is invincible.

## The codes

These work without the patch, on the world map only. **Hold 1 the whole time** and press the other keys one by one.

| Code | What it does |
|---|---|
| 8 5 5 5 | All powers |
| 7 7 7 5 5 5 | 99 lives. You do not lose any |
| up left down right 7 5 6 8 | Opens every level, with all powers |
| down up down up 5 left 7 right | 100%: 1000 lums, 50 cages, every level, all powers, 99 lives |

- **How to get to the world map:** finish the first level, Wanderwood Forest. Then walk to the left in the forest, until you are past the start.
- **A wrong key** starts the code again.
- **There is no message and no sound.** Look at the lives, the lums, or the path on the map.
- **All codes except 99 lives save the game** at once, in the slot you are playing. The 100% code replaces your progress and cannot be undone. Use an empty slot if you want to keep it.

## The cheat keys

These need the patch and work in the levels. **Hold 1** and press:

| Key | What it does |
|---|---|
| **8** | Invincible, on or off |
| **6** | Finish the level |
| **5** | All powers |
| **7** | 99 lives |

- **A sound** tells you that the key worked.
- **Invincible** also stays on in the next levels, until you turn it off or close the game.
- **Finish the level** goes to the next part, or back to the world if it was the last part. It works in boss fights too.
- **5 and 7 keep their normal job.** Rayman also jumps or throws his fist.
- **In the four worlds,** where you choose a level, the cheat keys do nothing.

## Installing the patch

You need [Python](https://www.python.org/downloads/) 3.8 or newer and your own dump of the retail game, "Version 2 Level 3", as a `.zip` or a folder. There is nothing else to install.

1. Open a terminal in the folder with `add_cheat_keys.py` and run:

   ```
   python add_cheat_keys.py DUMP.zip
   ```

   On macOS and Linux the command may be `python3`.

2. You get a new zip next to your dump, with `(Cheat Keys)` in its name. To choose the name yourself, add `-o OUTPUT.zip`.
3. Load the new zip as usual, for example by importing it in [Project ITERUM](https://github.com/razvang-dev/project-iterum).

The script checks the game first and stops if it is another version. Your dump is only read, never changed.

The finished zip contains the full game. If you want to share the mod, share the script instead.

**On a real N-Gage:** not tested.

**To undo the change:** use your original dump again.

## What was found

**The codes came from the Game Boy Advance.** There you hold SELECT. The N-Gage version checks key 1 instead, and the other buttons have become A = 5, B = 7, L = 6 and R = 8.

**Invincibility is still in the game.** It is one of three cheats in the program, together with all powers and 99 lives. The levels still check it, but no code turns it on. In the prototypes for the Game Boy Advance it was L or R together with SELECT.

**Finishing a level** is an ordinary message that the game sends to Rayman at the end of every level. The prototypes could send it with two buttons.

**The level select of the prototypes** was not found in this version. The code that opens every level does almost the same.

**A forgotten log.** The program has a function that writes to `e:\debug.txt`. Nothing uses it.

## How the patch works

**One instruction is changed.** At the end of every frame of a level, the game now also looks at the cheat keys.

**The rest is the game's own.** The new code calls the function that the world map codes use, sends the message that ends a level, and plays the sound of the pause menu. Turning invincibility off is new, because the game can only turn it on.

**The codes on the world map** are not changed.

## What was tested

All tests ran in Project ITERUM v0.51.1 for Linux, as an N-Gage QD (RH-29) with firmware V04.10.

- **All four codes** on the world map, checked on the screen and in the memory of the game. This was done in the patched game. The part with the codes is the same in both, byte for byte.
- **The 100% code** is still there after going back to the main menu and loading the slot.
- **Invincible** in the fight against Scaleman. For 24 seconds his attacks did nothing. After turning it off, the same attacks killed Rayman.
- **Finish the level** in Wanderwood Forest and against Scaleman.
- **All powers and 99 lives** in the first level.

**Not tested:**

- Typing the codes in the untouched game
- Falling and drowning while invincible
- Finish the level in every level
- Multiplayer. The cheat keys were not made for it
- A real N-Gage or N-Gage QD, and the original N-Gage (NEM-4) in the emulator

## Technical reference

### Files

| `rayman3.app` | Size | SHA-256 |
|---|---|---|
| Retail, Version 2 Level 3 | 1,024,324 | `6ef4f5208336f4f6e7979a1ac93caaa7f7700595ee16f2db441f4437eee41f36` |
| Patched | 1,024,520 | `5978f5f0c30125f0be0161f63fb04221f0ed27f4f335480632fe8db1e1414e33` |

### Format of the program

`rayman3.app` is an ordinary EPOC E32 program and is not compressed. The code starts at offset `0x7C` in the file and at address `0x10000000`. All addresses below are for that base.

### Changed instruction

Bytes are in file order.

| Address | Offset | Before | After | Purpose |
|---|---|---|---|---|
| `0x1008E758` | `0x08E7D4` | `3040bde8` | `de9401ea` | Every frame of a level: look at the cheat keys |

### New code

196 bytes at `0x100F3AD8`, right after the original code. The code size, the start of the imports and relocations, and the checksum in the header are adjusted. The ARM source is at the end of the script. The code needs no relocations.

### Functions

| Function | Address |
|---|---|
| Codes on the world map | `0x10094BC4` |
| Turn on a cheat: 1 invincible, 2 all powers, 4 lives | `0x10083800` |
| Open every level | `0x10094AEC` |
| One frame of a level | `0x1008E62C` |
| Send a message to an object | `0x100B9EB0` |
| Load a level | `0x10083328` |

The step of the code that is being typed is one byte at offset `0x132` of the world map object. All powers uses 1 to 3, 99 lives 32 to 36, every level 64 to 70, and 100% uses 100 to 106.

### Keys

One bit for each key.

| Bit | Key |
|---|---|
| 0 | 5 |
| 1 | 7 |
| 2, 3 | the two soft keys |
| 4 to 7 | right, left, up, down |
| 8 | 8 |
| 9 | 6 |
| 11 | 1 |

### Values in memory

Offsets in the game information object.

| Value | Offset |
|---|---|
| Number of the level | `0x01` |
| Powers, one bit each | `0x0D` |
| Cheats that are on | `0x0E` |
| Lives | `0xA2` |

Levels `0x36` to `0x39` are the four worlds and `0x3A` is the world map.

## Credits

**RazvanG**: research, development, game dumps and Project ITERUM · [github.com/razvang-dev](https://github.com/razvang-dev)

**RayCarrot**: discovered the codes in the Game Boy Advance version in 2023. His notes in [GbaMonoGame.Rayman3](https://github.com/RayCarrot/GbaMonoGame.Rayman3) also say that the N-Gage version checks key 1, and describe the features of the prototypes. No code from that project is used here.

All testing was done in Project ITERUM.

This is an unofficial, non-commercial fan project. Rayman, Ubisoft, Gameloft, N-Gage and all original game content belong to their respective owners.
