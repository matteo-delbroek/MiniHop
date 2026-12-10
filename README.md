# MiniHop

Tired of typing out full URLs or digging through cluttered bookmarks? **MiniHop** is a tiny local redirector built with Python and Flask that lets you create your own custom domain shortcuts right on your machine. Type `http://yt.hop` or `http://gh.dev` into your browser, and MiniHop automatically updates your system's `hosts` file to zap you straight to the right page.

## What it can do
- **Pick your own local extension:** Map your shortcuts using `.hop`, `.go`, `.lsk`, `.dev`, or `.local`.
- **Clean web dashboard:** Manage everything right from your browser—add, edit, delete, search, and sort your links without touching a config file.
- **Smart subpath forwarding:** Want to jump straight to a specific page? Heading to `http://gh.hop/torvalds` automatically forwards you to `https://github.com/torvalds`.
- **Simple click stats:** Keep an eye on which shortcuts you actually use, and reset the counters whenever you want.
- **Easy backups:** Export your entire setup to a `.json` file or import an existing one in seconds.
- **Run it in the background:** Package it up with PyInstaller so it launches silently when Windows starts—no open terminal window required.

## What you'll need
- **Python 3.8** or newer
- **Flask** (included in `requirements.txt`)
- **Admin / root access** (needed so MiniHop can listen on port 80 and safely update your `hosts` file)

## Getting started

1. **Grab the code** and jump into the project folder:
   ```bash
   git clone https://github.com/matteo-delbroek/MiniHop.git
   cd MiniHop
   ```

2. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Fire up the server** (make sure to run your terminal **as Administrator** on Windows, or use `sudo` on Linux/macOS):
   ```bash
   python app.py
   ```

4. **Open the dashboard** in your browser by heading to `http://127.0.0.1`.

5. **Create your first hop:** Add a shortcut like `yt` with `.hop` pointing to `https://www.youtube.com`, then test it out by typing `http://yt.hop` into your address bar.

## Optional: Run silently in the background (Windows)
If you don't want a terminal window sitting open all day, you can bundle MiniHop into a standalone background `.exe`:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name MiniHop --add-data "templates;templates" app.py
```

You'll find the finished `MiniHop.exe` inside the `dist/` folder. Just remember to run it as Administrator so it still has permission to edit your `hosts` file!

## How it's organized
```text
MiniHop/
├── app.py               # Main Flask server & hosts file logic
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html       # Web dashboard UI
├── .gitignore
└── README.md
```

---

### Acknowledgements & AI Disclosure
Since I am still learning web design, I used AI tools to help generate and refine parts of the layout and styling. The core logic and structure were built by me.
