# MiniHop

A lightweight local domain redirector and custom URL shortcut manager built with Python and Flask.

> **Quick Online Demo (Testing Only):** Want to preview the dashboard without installing anything? Try the live cloud sandbox at **[mini-hop.vercel.app](https://mini-hop.vercel.app)**. Please note that the Vercel deployment is **only meant for quick testing**—because cloud servers cannot edit your computer's `hosts` file, real custom domains (`http://yt.hop`) require running MiniHop locally. Read [vercel-info.md](vercel-info.md) for full details on how the online demo works.

## Description

Typing out long URLs, remembering local IP addresses with specific port numbers, or digging through messy bookmarks gets old fast. **MiniHop** solves this by letting you map clean, custom local domains (like `http://yt.hop` or `http://gh.dev`) straight to any web address on your machine.

Under the hood, MiniHop runs a local Flask server on port 80 and safely manages a dedicated section inside your operating system's `hosts` file. Whenever you add, edit, or delete a shortcut in the web dashboard, MiniHop updates your `hosts` file automatically so your browser resolves the custom domain locally (`127.0.0.1`) and forwards your request—including any subpaths—to the right target URL.

## Screenshots

![MiniHop Web Dashboard](https://crossroads.hackclub.com/uploads/34b41f84a2e562a730be579cfb32420ddf437aca5a8e774be79876d67436aab7.png)

## What it can do
- **Pick your own local extension:** Map shortcuts using `.hop`, `.go`, `.lsk`, `.dev`, or `.local`.
- **Clean web dashboard:** Manage everything right from your browser—add, edit, delete, search, and sort your links without manually editing config files.
- **Smart subpath forwarding:** Jump directly to specific pages. Heading to `http://gh.hop/torvalds` automatically forwards you to `https://github.com/torvalds`.
- **Simple click stats:** Keep track of which shortcuts you actually use and reset the counters whenever you want.
- **Easy backups:** Export your entire setup to a `.json` file or import an existing backup in seconds.
- **Run in the background:** Package it up with PyInstaller so it launches silently when Windows starts—no open terminal window required.

## Getting Started

### Dependencies
- **OS:** Windows 10/11, Linux, or macOS
- **Python:** Python 3.8 or newer
- **Libraries:** Flask (listed in `requirements.txt`)
- **Permissions:** Administrator (Windows) or `root`/`sudo` access (Linux/macOS) so MiniHop can listen on port 80 and safely edit your `hosts` file.

### Installing
1. Clone the repository and jump into the project folder:
   ```bash
   git clone https://github.com/matteo-delbroek/MiniHop.git
   cd MiniHop
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Executing program
1. Open your terminal **as Administrator** (Windows) or use `sudo` (Linux/macOS) and start the server:
   ```bash
   python app.py
   ```

2. Open your browser and head to `http://127.0.0.1` to open the dashboard.

3. Create your first hop: add a shortcut like `yt` with `.hop` pointing to `https://www.youtube.com`, then test it by typing `http://yt.hop` into your address bar.

#### Optional: Run silently in the background (Windows)
If you don't want a terminal window sitting open all day, you can bundle MiniHop into a standalone background `.exe`:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name MiniHop --add-data "templates;templates" app.py
```

You'll find the finished `MiniHop.exe` inside the `dist/` folder. Just remember to run it as Administrator so it still has permission to update your `hosts` file.

## Help & Troubleshooting

- **`PermissionError` when starting up or saving a shortcut:**  
  MiniHop needs write access to your system's `hosts` file (`C:\Windows\System32\drivers\etc\hosts` on Windows or `/etc/hosts` on Linux/macOS) and permission to bind to port 80. Make sure you run your terminal or `.exe` as Administrator / with `sudo`.
- **Port 80 is already in use:**  
  Another local web server (like Apache, Nginx, IIS, or another Flask app) might already be using port 80. Stop that service before running MiniHop.
- **Browser searches Google instead of redirecting:**  
  Type `http://` in front of your shortcut the first time you use it (e.g., `http://yt.hop`), otherwise your browser might treat the custom extension as a search query. If it still doesn't resolve, try flushing your DNS cache (`ipconfig /flushdns` on Windows).

## How it's organized
```text
MiniHop/
├── app.py               # Main Flask server, hosts file logic & Vercel demo mode
├── requirements.txt     # Python dependencies
├── vercel.json          # Vercel deployment configuration (for online demo)
├── vercel-info.md       # Documentation explaining the online Vercel demo
├── templates/
│   └── index.html       # Web dashboard UI
├── .gitignore
└── README.md
```

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.

---

### Acknowledgements & AI Disclosure
Since I am still learning web design, I used AI tools to help generate and refine parts of the layout and styling. The core logic and structure were built by me. And evertything that works with vercel is also done by AI.