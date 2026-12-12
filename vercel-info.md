# MiniHop — Online Vercel Demo Guide

> **Note:** The hosted Vercel version ([mini-hop.vercel.app](https://mini-hop.vercel.app)) is **only meant for quick online testing and reviewing** without needing to install Python or grant Administrator/`sudo` permissions on your machine. For real local custom domains (`http://yt.hop`), please follow the local installation instructions in the main [README.md](README.md).

---

## Why is the Vercel version different from the local app?

MiniHop is designed as a **local desktop utility**. When run on your own computer, it binds to `127.0.0.1` on **port 80** and writes entries directly into your operating system's `hosts` file (`C:\Windows\System32\drivers\etc\hosts` on Windows or `/etc/hosts` on Linux/macOS).

Because cloud platforms like Vercel run in a sandboxed, read-only environment without access to your personal computer's `hosts` file or local DNS, `app.py` automatically detects when it is running on Vercel (`VERCEL=1`) and switches to **Cloud Demo Mode**.

---

## How Cloud Demo Mode Works

When you visit **[https://mini-hop.vercel.app](https://mini-hop.vercel.app)**:

1. **Full Dashboard Access:**  
   You can add, edit, delete, search, sort, export (`.json`), and import shortcuts just like in the local desktop version.
2. **Temporary Cloud Storage (`/tmp/links.json`):**  
   Instead of saving to your local disk and editing a system `hosts` file, shortcuts are stored in Vercel's temporary serverless memory (`/tmp`) and pre-populated with two example links (`yt.hop` and `gh.dev`). *(Note: Because Vercel serverless functions are stateless, data resets periodically after inactivity.)*
3. **Simulated Redirects & Subpath Forwarding via `/hop/`:**  
   Since your browser cannot resolve `.hop` or `.dev` domains to Vercel's servers directly, the demo provides a `/hop/<domain>` test route so you can still verify that redirecting, subpath forwarding, and click tracking work:
   - **Standard Redirect:** Visit [`https://mini-hop.vercel.app/hop/yt.hop`](https://mini-hop.vercel.app/hop/yt.hop) to be redirected to YouTube and increment the click counter.
   - **Subpath Forwarding:** Visit [`https://mini-hop.vercel.app/hop/gh.dev/torvalds`](https://mini-hop.vercel.app/hop/gh.dev/torvalds) to be forwarded straight to `https://github.com/torvalds`.
   - **Testing Custom Shortcuts:** If you create `mysite.hop` in the demo dashboard, test it immediately by visiting `https://mini-hop.vercel.app/hop/mysite.hop`.

---

## Summary: Demo vs. Local Installation

| Feature | Vercel Cloud Demo (`mini-hop.vercel.app`) | Local Installation (`python app.py`) |
| :--- | :--- | :--- |
| **Purpose** | Quick browser preview & testing | Daily personal use |
| **Setup required** | None (opens in browser) | Python 3.8+ & Admin/`sudo` privileges |
| **Edits OS `hosts` file** | No (safely skipped) | Yes (`127.0.0.1` on port 80) |
| **How redirects are tested** | Via `/hop/<domain>` URLs | Directly via `http://<name>.<tld>` in your address bar |
| **Data persistence** | Temporary (`/tmp` serverless storage) | Permanent (`links.json` on your machine) |