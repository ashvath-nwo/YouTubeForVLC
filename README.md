# ▶ YouTube For VLC

### Play YouTube videos directly in VLC Media Player — without downloading the entire video!

A lightweight Windows batch-based YouTube loader for VLC Media Player. Search, select, and play YouTube videos directly in VLC without sacrificing your storage space.

**No unnecessary downloads. No massive video files. Just stream and enjoy!**

---

## ✨ Features

- ▶ **Direct Playback** — Play YouTube videos directly in VLC.
- 🔍 **Video Search** — Search YouTube videos from the built-in menu.
- 🎥 **High Resolution Support** — Supports up to 4K (2160p) and 2K (1440p), depending on video availability.
- 🔊 **Audio Support** — Extract audio streams for VLC playback.
- ⚙️ **Automatic Setup** — Automatically installs required dependencies on first launch.
- 💾 **Storage Friendly** — No need to download entire videos.
- 🖥️ **Legacy Windows Support** — Designed to work on Windows Vista SP2 and newer.
- 🔄 **Batch Script Updater** — Update the batch script through the built-in Options menu.

---

## 🖥️ Compatibility

### Windows Client

Windows Vista SP2 or higher.

### Windows Server

Windows Server 2008 SP2 or higher.

### VLC Media Player

Supported architectures:
- x86
- x64
- ARM64
Now i386 is supported because of skip deno check for older windows than windows 10 in new release
just note you need the i386 release of Python
---

## 🐍 Python Requirements

Python is required to run YouTube For VLC.

### Windows 10 and newer

Download Python from:

https://www.python.org/downloads/windows/

### Windows Vista SP2 and newer

For older Windows versions, use the modified Python distribution maintained by [adang1345](https://github.com/adang1345/).

**PythonVista:**  
https://github.com/adang1345/PythonVista/

**Downloads:**  
https://github.com/adang1345/PythonVista/releases/latest

### Older Windows compatibility note

On the following operating systems, Windows update KB2533623 must be installed for Python to run:

- Windows Vista SP2
- Windows Server 2008 SP2
- Windows 7 SP1
- Windows Server 2008 R2 SP1

Make sure the required Windows update is installed.

Reference: [PythonVista documentation](https://github.com/adang1345/PythonVista/)

---

## 📸 Preview

### Main Menu

<img width="1480" height="763" alt="image" src="https://github.com/user-attachments/assets/be0f7364-a86e-4a16-a7da-93d5d373370f" />


### Play URL

<img width="1472" height="752" alt="image" src="https://github.com/user-attachments/assets/820aad6b-bbf3-43e4-85ff-332e7810a0d9" />


### Search Videos

<img width="1476" height="755" alt="Search Video" src="https://github.com/user-attachments/assets/2a568d1b-c68f-4413-a0c2-44d463d1f879" />

### Search Results

<img width="1475" height="742" alt="Search Results" src="https://github.com/user-attachments/assets/88bc9c0a-47b2-43e8-b401-d81123c21950" />

### Options

<img width="1472" height="757" alt="image" src="https://github.com/user-attachments/assets/d2332d09-ca9f-4246-b8e7-663ecbfb4de5" />


---

## 🚀 Installation

1. Download the latest version from the Releases section.
2. Extract the downloaded files.
3. Make sure VLC Media Player is installed.
4. Launch the main batch file.
5. On first launch, YouTube For VLC automatically sets up the required dependencies.
6. Start searching and playing YouTube videos!

---

## 🐍 How to check whether Python is installed

### Step 1: Open Run

Press `Windows + R`.

<img width="448" height="266" alt="Run Prompt" src="https://github.com/user-attachments/assets/5cd17723-862d-43b5-803d-754e797ce25d" />

### Step 2: Open CMD

Type `cmd` and press Enter.

### Step 3: Check Python

Enter:

```cmd
python
```

<img width="1481" height="747" alt="Python CMD" src="https://github.com/user-attachments/assets/0f25162e-e2f3-4bb7-8e1b-abe5915106ad" />

If Python starts successfully, you're ready!

If Windows reports that Python is not recognized as an internal or external command, install the appropriate Python distribution using the links above.

---

## 📰 Latest News

### YouTube For VLC v2.1

Check the [latest GitHub Release](https://github.com/ashvath-nwo/YouTubeForVLC/releases/latest) for the newest version and improvements.

For users running YouTube For VLC 1.6 or higher:

1. Open the **Options** menu.
2. Select **Update Batch Script** or the available main engine update option.
3. Follow the on-screen instructions.

---

## 📋 Changelog

### v2.1
- Added 4K (2160p) video support.
- Added 2K (1440p) video support.
- Improved video playback compatibility.

For detailed release notes, visit [GitHub Releases](https://github.com/ashvath-nwo/YouTubeForVLC/releases).
---

## 🙏 Credits

- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — YouTube video extraction.
- [Deno](https://deno.com/) — JavaScript runtime.
- [PythonVista](https://github.com/adang1345/PythonVista/) — Modified Python builds for legacy Windows.

---

## 📜 License

See the repository's LICENSE file for licensing information.

---

**Made for VLC. Built for Windows. Designed to save storage.**

⭐ If you like this project, consider giving it a star!
