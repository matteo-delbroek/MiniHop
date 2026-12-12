# MiniHop

Local domain redirector and custom URL shortcut manager built with Python and Flask.

**Live UI preview:** [mini-hop.vercel.app](https://mini-hop.vercel.app)  
*(Note: The Vercel link is just a frontend demo. Cloud servers can't edit your local `hosts` file, so actual custom domains like `http://yt.hop` only work when running locally. See [vercel-info.md](vercel-info.md) for how the demo works.)*

## Why?

I got tired of typing out full URLs, remembering local IP addresses with port numbers, and digging through bookmarks. MiniHop lets you map short local domains (like `http://yt.hop` or `http://gh.dev`) straight to any URL.

It runs a Flask server on port 80 and manages a dedicated block inside your OS `hosts` file. When you add or remove a shortcut in the web UI, it updates your `hosts` file automatically so your browser resolves the domain to `127.0.0.1` and forwards the request (including subpaths) to the target URL.

## Screenshot

![MiniHop Web Dashboard](https://crossroads.hackclub.com/uploads/34b41f84a2e562a730be579cfb32420ddf437aca5a8e774be79876d67436aab7.png)

## Features
- **Local extensions:** `.hop`, `.go`, `.lsk`, `.dev`, or `.local`
- **Web UI:** Add, edit, delete, search, and sort shortcuts without manually editing config files
- **Subpath forwarding:** `http://gh.hop/torvalds` redirects to `https://github.com/torvalds`
- **Click stats:** Basic counter to see which shortcuts you actually use
- **JSON export/import:** Backup and restore your shortcuts
- **Background mode:** Bundle with PyInstaller to run silently on Windows without a terminal window

## Setup

### Requirements
- Windows 10/11, Linux, or macOS
- Python 3.8+
- Flask (`requirements.txt`)
- **Admin / `sudo` rights** (needed to bind to port 80 and edit the `hosts` file)

### Install & Run
1. Clone the repo:
   ```bash
   git clone https://github.com/matteo-delbroek/MiniHop.git
   cd MiniHop
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the server **as Administrator** (Windows) or with `sudo` (Linux/macOS):
   ```bash
   python app.py
   ```

4. Open `http://127.0.0.1` in your browser, add a shortcut (e.g. `yt` + `.hop` -> `https://www.youtube.com`), and visit `http://yt.hop`.

### Run in the background (Windows)
If you don't want a terminal window open all the time, build a standalone `.exe`:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name MiniHop --add-data "templates;templates" app.py
```

The executable will be in `dist/MiniHop.exe`. Make sure to run it as Administrator so it can still write to your `hosts` file.

## Common Issues

- **`PermissionError` on startup or save:**  
  MiniHop needs write access to `C:\Windows\System32\drivers\etc\hosts` (Windows) or `/etc/hosts` (Linux/macOS) and permission to use port 80. Run your terminal or `.exe` as Admin / `sudo`.
- **Port 80 already in use:**  
  Another local server (Apache, Nginx, IIS, etc.) is occupying port 80. Stop it before running MiniHop.
- **Browser searches Google instead of redirecting:**  
  Type `http://` in front of your shortcut the first time (e.g., `http://yt.hop`), otherwise the browser treats it as a search query. If that doesn't fix it, flush your DNS cache (`ipconfig /flushdns` on Windows).

## Files
```text
MiniHop/
├── app.py              
├── requirements.txt     
├── vercel.json          
├── vercel-info.md      
├── templates/
│   └── index.html       
├── .gitignore
└── README.md
```

## License

MIT see `LICENSE`.

---

### AI Disclosure
I'm still learning web design, so I used AI for parts of the HTML/CSS layout and the Vercel demo setup. The Python backend and `hosts` file logic were written by me.