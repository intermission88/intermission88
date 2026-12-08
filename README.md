<h2 align="center">Hi, I'm intermission88 👋</h2>

<h3 align="center">🥜 Community Manager at the <a href="https://discord.gg/r6vBWKAqCK">Peanuts Native Discord</a></h3>

<p align="center">
  I run the Peanuts Native community, and I build things for handhelds: Switch games running natively on dual-screen Android, and tools that keep a Steam Deck up to date.
</p>

<p align="center">
  <a href="https://discord.gg/r6vBWKAqCK"><img alt="Discord" src="https://img.shields.io/badge/Join_the_Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white"></a>
  <a href="https://peanuts-native.dev/"><img alt="Website" src="https://img.shields.io/badge/peanuts--native.dev-F4A261?style=for-the-badge&logo=googlechrome&logoColor=white"></a>
</p>

---

## 🥜 Peanuts Native

<p>
  <a href="https://github.com/igawa6/peanuts-native"><img alt="repo" src="https://img.shields.io/badge/igawa6%2Fpeanuts--native-181717?style=for-the-badge&logo=github"></a>
  <img alt="language" src="https://img.shields.io/badge/C-00599C?style=for-the-badge&logo=c&logoColor=white">
  <img alt="Android" src="https://img.shields.io/badge/Android%2013%2B-3DDC84?style=for-the-badge&logo=android&logoColor=white">
  <img alt="Vulkan" src="https://img.shields.io/badge/Vulkan-AC162C?style=for-the-badge&logo=vulkan&logoColor=white">
  <a href="https://peanuts-native.dev/"><img alt="Website" src="https://img.shields.io/badge/Website-F4A261?style=for-the-badge&logo=googlechrome&logoColor=white"></a>
  <a href="https://discord.gg/r6vBWKAqCK"><img alt="Discord" src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white"></a>
</p>

**Nintendo Switch games running natively on Android dual-screen handhelds, with a live companion on the second screen.**

Peanuts Native turns a dump of a Switch game you own into an Android app. It is not an emulator: the game's own ARM64
code is rewritten to run directly on the phone's CPU, its graphics are replayed on Vulkan, and its shaders are
translated on the device. On a dual-screen handheld like the **AYN Thor**, the game plays on the top screen and the
bottom screen shows a companion for that game: a map, your party, items or quests, read live from the running game.

What I work on:

- 🎮 **Bringing up new titles**: game profiles, shader tables and per-build fixes
- 🖥️ **The dual-screen companion**: loading, live game reads and the second-screen UI
- 🔧 **Host and translator fixes**: GPU hangs, crashes and frame-rate problems, tested on a real AYN Thor
- 🎨 **Launcher UI**: library, settings and in-game overlay

### What I've contributed so far

<sub>60+ pull requests</sub>

#### 🎮 Games brought up on Android (AYN Thor)

Minecraft Dungeons II · LEGO 2K Drive · LEGO MARVEL Super Heroes · LEGO CITY UNDERCOVER · Super Mario RPG ·
Kirby's Return to Dream Land Deluxe · Kirby Star Allies · Kirby and the Forgotten Land · Super Mario 3D World +
Bowser's Fury · Captain Toad: Treasure Tracker · WarioWare: Get It Together! · Advance Wars 1+2: Re-Boot Camp ·
13 Sentinels: Aegis Rim · Tetris Effect: Connected · Digimon Story Time Stranger · Tomodachi Life: Living the Dream ·
STORY OF SEASONS: Grand Bazaar · EA SPORTS FC 27 update · Mario Kart 8 Deluxe 4.0.1

#### ⚡ Performance and graphics

- Kirby and the Forgotten Land: frame limits on the game's own clock (no more 4 fps collapse), 30 fps held on Turnip
- All eight CPU threads used by packs built on Windows
- Lock spinning before sleeping for a guest-mutex convoy (EA SPORTS FC 27 stutter)
- Vulkan fixes: shader image view formats, multisample resolves, integer resolution scaling
- NVN sampler getters, movie colour space, Unreal heap alignment for PhysX, LEGO MARVEL streets drawn as noise

#### 🖥️ Bottom screen and overlay

- Stats page for games without a companion: frame rate, frame generation, console mode, frame cap, pause, brightness
- The in-game overlay pill and a table with a live frame-time graph, 1% low and SoC temperature
- CRT filter with handheld LCD looks (Dot matrix, LCD3x), also on the companion screen
- Play time tracking, Home sort (last played, name, recently added, play time), game speed in the overlay

#### 🔧 Tools

- PC/Mac builder: phone packs from NSP/XCI, Oodle and Unreal shader decoding on macOS and arm64
- On-device packer fixes, a large-cluster drive warning, and a guide for adding new games


---

## 🧃 SedotDeck

<p>
  <a href="https://github.com/intermission88/SedotDeck"><img alt="repo" src="https://img.shields.io/badge/intermission88%2FSedotDeck-181717?style=for-the-badge&logo=github"></a>
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Steam Deck" src="https://img.shields.io/badge/Steam%20Deck-1A9FFF?style=for-the-badge&logo=steamdeck&logoColor=white">
</p>

**Obtainium for Steam Deck.** Add a recomp, PC port or emulator once, and it stays up to date and in your Steam
library.

- One-click **Update all** for releases on GitHub, GitLab, Codeberg, Gitea and Forgejo
- **Browse** recomp and fan-game catalogs, or paste any repo link
- **Save backups** before every update, plus rollback
- Steam shortcuts keep working after updates
- AppImage for Desktop Mode, **Decky plugin** for Game Mode, no `sudo`

---

<p align="center">
  <sub>Developed and tested on an AYN Thor and a Steam Deck.</sub>
</p>
