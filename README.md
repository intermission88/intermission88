<h2 align="center">Hi, I'm intermission88 👋</h2>

<p align="center">
  I build things for handhelds: Switch games running natively on dual-screen Android, and tools that keep a Steam Deck up to date.
</p>

---

## 🥜 Peanuts Native

<p>
  <a href="https://github.com/igawa6/peanuts-native"><img alt="repo" src="https://img.shields.io/badge/igawa6%2Fpeanuts--native-181717?style=for-the-badge&logo=github"></a>
  <img alt="language" src="https://img.shields.io/badge/C-00599C?style=for-the-badge&logo=c&logoColor=white">
  <img alt="Android" src="https://img.shields.io/badge/Android%2013%2B-3DDC84?style=for-the-badge&logo=android&logoColor=white">
  <img alt="Vulkan" src="https://img.shields.io/badge/Vulkan-AC162C?style=for-the-badge&logo=vulkan&logoColor=white">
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
