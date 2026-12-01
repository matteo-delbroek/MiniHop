# MiniHop

A lightweight, local custom domain and shortcut router built with Python and Flask. Create fast local shortcuts (like `http://yt.hop` or `http://gh.dev`) that redirect directly to any URL via your system's `hosts` file.

## Features
- **Custom Local TLDs:** Choose between `.hop`, `.go`, `.lsk`, `.dev`, and `.local`.
- **Full Web Dashboard:** Add, edit, delete, search, and sort shortcuts directly in your browser.
- **Click Analytics:** Track clicks per shortcut and reset counters anytime.
- **Subpath Forwarding:** Visiting `http://gh.hop/torvalds` automatically forwards to `https://github.com/torvalds`.
- **Backup & Restore:** Export and import your links as a `.json` file.
- **Background Executable Support:** Can be bundled with PyInstaller to run silently in the background on Windows startup.
## Requirements
- Python 3.8+
- Flask (`requirements.txt`)
- Administrator / root privileges (required to bind port 80 and modify the system `hosts` file)

## Installation & Usage

1. Clone this repository and navigate into the project folder:
   ```bash
   git clone https://github.com/matteo-delbroek/MiniHop.git
   cd MiniHop
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Open your terminal or code editor **as Administrator** (Windows) or use `sudo` (Linux/macOS), then start the server:
   ```bash
   python app.py
   ```

4. Open your browser and go to:
   ```text
   [http://127.0.0.1](http://127.0.0.1)
   ```

5. Add a shortcut (for example `yt` with `.hop` pointing to `https://www.youtube.com`) and visit `http://yt.hop` in your browser.

## Optional: Build Standalone Windows Executable
To run MiniHop silently in the background without an open terminal window:
```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name MiniHop --add-data "templates;templates" app.py
```
The compiled `MiniHop.exe` will appear in the `dist/` folder and must be launched with Administrator privileges.

## Project Structure
```text
MiniHop/
├── app.py               # Flask backend and system hosts file synchronization
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html       # Dark-themed web dashboard UI
├── .gitignore           # Excludes local links.json, build artifacts, and virtual environment
└── README.md            # Project documentation
```