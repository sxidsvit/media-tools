# QuickMark (`MediaTools`)

QuickMark is a lightweight Windows 11 desktop utility built for fast local media preparation and Markdown publishing workflows. It allows you to batch-rename files by replacing spaces with underscores (`_`) and upload images directly to **Postimages** with automatic Markdown link generation and clipboard copy.

The interface supports instant switching between **English** (default) and **Russian**, and can be compiled into a standalone `QuickMark.exe` binary with a custom icon.

---

<p align="center">
  <img src="./demo.gif" alt="Демонстрация работы QuickMark" width="700" />
</p>

---

## What the App Does

![QuickMark: What the App Does](./infographics/QuickMark_What_the_App_Does.jpg)

1. **Rename Files (Replace Spaces with `_`)**
   - Select a target folder.
   - Replaces spaces in filenames with underscores (`_`) and logs every processed file.
   - Displays a completion state with quick next-step actions: choose a folder again, repeat renaming, or switch to image uploading.

2. **Upload Images to Postimages (Markdown)**
   - Select one or multiple image files.
   - Transliterates filenames where needed, uploads images to Postimages, formats Markdown links, and copies them to the clipboard automatically (`Ctrl+V`).
   - Displays a completion state with quick next-step actions: pick images again, re-upload, copy Markdown again, or switch to file renaming.

3. **Bilingual Interface (`EN` / `RU`)**
   - Starts in **English** by default and switches cleanly to **Russian** and back at any time.

---

## How QuickMark Works End-to-End

[![How QuickMark Works End-to-End](./infographics/How_QuickMark_Works_End-to-End.jpg)

1. **Select Folder or Images** — Choose a directory for filename cleanup or pick image files for hosting.
2. **Process Batch** — Replace spaces with underscores (`_`) or upload selected images to Postimages.
3. **Completion & Follow-Up Actions** — Review the log, see the completion notice, and use the action buttons to repeat, pick again, or switch modes.
4. **Paste Markdown Links** — Grab the ready-to-use Markdown links straight from the clipboard or from the output log.

---

## Project Structure

[![MediaTools Project Structure](./infographics/MediaTools_Project_Structure.jpg)

| File | Purpose |
| :--- | :--- |
| `app.py` | Main Python GUI application containing the UI layout, `EN`/`RU` localization, folder renaming logic, Postimages uploader, and completion/action state flow. |
| `app_icon.ico` | Custom application and executable icon used for the window title bar and the compiled Windows `.exe`. |
| `build_exe.bat` | Windows build script that automates dependency setup and packages `app.py` with `app_icon.ico` into `QuickMark.exe` via PyInstaller. |
| `QuickMark.exe` | Standalone Windows 11 executable ready to run directly without launching a terminal or Python script manually. |
| `requirements.txt` | Lists Python package dependencies required to run or build the application. |

---

## Getting Started

### Option 1: Run the Standalone Executable (Windows 11)
1. Download or locate `QuickMark.exe`.
2. Double-click `QuickMark.exe` to launch the app.
3. Use the language toggle in the top-right corner to switch between **English** and **Russian**.

### Option 2: Build from Source
1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/quickmark.git
   cd quickmark