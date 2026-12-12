import json
import os
import platform
import re
from flask import Flask, Response, flash, redirect, render_template, request

app = Flask(__name__)
app.secret_key = "minihop-secret-key"

IS_VERCEL = os.environ.get("VERCEL") == "1"

DATA_FILE = "/tmp/links.json" if IS_VERCEL else "links.json"
START_MARKER = "# --- START MINIHOP ---"
END_MARKER = "# --- END MINIHOP ---"
ALLOWED_TLDS = ["hop", "go", "lsk", "dev", "local"]

if platform.system() == "Windows":
    HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
else:
    HOSTS_PATH = "/etc/hosts"


def load_links():
    if not os.path.exists(DATA_FILE):
        if IS_VERCEL:
            # Start met een paar voorbeeld-links in de online Vercel-demo
            demo_defaults = {
                "yt.hop": {"url": "https://www.youtube.com", "clicks": 3, "tld": "hop"},
                "gh.dev": {"url": "https://github.com/matteo-delbroek/MiniHop", "clicks": 1, "tld": "dev"},
            }
            save_links(demo_defaults)
            return demo_defaults
        return {}

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        raw = json.load(f)

    # Upgrade older entries without explicit 'tld' field
    upgraded = {}
    for key, val in raw.items():
        if isinstance(val, dict):
            tld = val.get("tld", "hop")
            full_domain = key if "." in key else f"{key}.{tld}"
            upgraded[full_domain] = {
                "url": val.get("url", ""),
                "clicks": val.get("clicks", 0),
                "tld": tld,
            }
    return upgraded


def save_links(links):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(links, f, indent=4)
    return update_hosts_file(links)


def update_hosts_file(links):
    if IS_VERCEL:
        return True

    try:
        with open(HOSTS_PATH, "r", encoding="utf-8") as f:
            content = f.read()

        if START_MARKER in content and END_MARKER in content:
            before = content.split(START_MARKER)[0]
            after = content.split(END_MARKER)[1]
            content = before.rstrip() + after

        new_entries = [START_MARKER, "127.0.0.1 minihop.hop"]
        for full_domain in sorted(links.keys()):
            new_entries.append(f"127.0.0.1 {full_domain}")
        new_entries.append(END_MARKER)

        updated_content = content.rstrip() + "\n\n" + "\n".join(new_entries) + "\n"
        with open(HOSTS_PATH, "w", encoding="utf-8") as f:
            f.write(updated_content)
        return True
    except PermissionError:
        return False


@app.route("/hop/<path:domain_and_path>")
def demo_hop(domain_and_path):
    """Maakt het mogelijk om shortcuts ook in de online Vercel-demo te testen."""
    parts = domain_and_path.split("/", 1)
    domain = parts[0].lower()
    subpath = parts[1] if len(parts) > 1 else ""

    links = load_links()
    if domain in links:
        links[domain]["clicks"] = links[domain].get("clicks", 0) + 1
        save_links(links)
        target = links[domain]["url"]
        if subpath:
            target = target.rstrip("/") + "/" + subpath
        return redirect(target, code=302)

    flash(f"'{domain}' was not found in MiniHop.", "error")
    return redirect("/")


@app.route("/", defaults={"subpath": ""}, methods=["GET", "POST"])
@app.route("/<path:subpath>", methods=["GET", "POST"])
def index(subpath):
    host = request.host.split(":")[0].lower()
    links = load_links()

    is_dashboard_host = (
        host in ("127.0.0.1", "localhost", "minihop.hop")
        or IS_VERCEL
    )

    # Check if the request came from any custom local domain
    if not is_dashboard_host:
        if host in links:
            links[host]["clicks"] = links[host].get("clicks", 0) + 1
            save_links(links)
            target = links[host]["url"]
            if subpath:
                target = target.rstrip("/") + "/" + subpath
            return redirect(target, code=302)
        return (
            f"<h1>404 - '{host}' is not in MiniHop yet.</h1>"
            f"<p>Go to <a href='http://127.0.0.1'>127.0.0.1</a> to create it!</p>",
            404,
        )

    if request.method == "POST":
        raw_name = request.form.get("short_name", "").strip().lower()
        tld = request.form.get("tld", "hop").strip().lower()
        if tld not in ALLOWED_TLDS:
            tld = "hop"

        for ext in ALLOWED_TLDS:
            if raw_name.endswith(f".{ext}"):
                raw_name = raw_name[: -(len(ext) + 1)]

        short_name = re.sub(r"[^a-z0-9-]", "", raw_name)
        target_url = request.form.get("target_url", "").strip()
        original_domain = request.form.get("original_domain", "").strip().lower()

        if not short_name or not target_url:
            flash("Please enter both a short name and a target URL!", "error")
        elif short_name == "minihop" and tld == "hop":
            flash("'minihop.hop' is reserved for the dashboard itself.", "error")
        else:
            if not target_url.startswith(("http://", "https://")):
                target_url = "https://" + target_url

            new_domain = f"{short_name}.{tld}"
            existing_clicks = 0

            if original_domain and original_domain in links:
                existing_clicks = links[original_domain].get("clicks", 0)
                if original_domain != new_domain:
                    del links[original_domain]
            elif new_domain in links:
                existing_clicks = links[new_domain].get("clicks", 0)

            links[new_domain] = {
                "url": target_url,
                "clicks": existing_clicks,
                "tld": tld,
            }
            hosts_ok = save_links(links)
            if IS_VERCEL:
                action_word = "Updated" if original_domain else "Created"
                flash(
                    f"{action_word} '{new_domain}' in online demo mode! "
                    f"(In local mode, http://{new_domain} works directly via your OS hosts file.)",
                    "success",
                )
            elif hosts_ok:
                action_word = "Updated" if original_domain else "Created"
                flash(f"{action_word}! Visit http://{new_domain} in your browser.", "success")
            else:
                flash(
                    "Link saved, but run VS Code/terminal as Administrator to update your hosts file!",
                    "warning",
                )

        return redirect("/")

    hosts_writable = True if IS_VERCEL else os.access(HOSTS_PATH, os.W_OK)
    total_clicks = sum(item.get("clicks", 0) for item in links.values())
    return render_template(
        "index.html",
        links=links,
        hosts_writable=hosts_writable,
        allowed_tlds=ALLOWED_TLDS,
        total_clicks=total_clicks,
    )


@app.route("/delete/<path:domain>")
def delete_link(domain):
    links = load_links()
    if domain in links:
        del links[domain]
        save_links(links)
        flash(f"'{domain}' has been deleted.", "success")
    return redirect("/")


@app.route("/reset-clicks/<path:domain>")
def reset_clicks(domain):
    links = load_links()
    if domain in links:
        links[domain]["clicks"] = 0
        save_links(links)
        flash(f"Click counter reset for '{domain}'.", "success")
    return redirect("/")


@app.route("/sync-hosts")
def sync_hosts():
    if IS_VERCEL:
        flash("Demo mode: OS hosts file syncing is only active when run locally.", "success")
        return redirect("/")

    links = load_links()
    if save_links(links):
        flash("System hosts file synced successfully!", "success")
    else:
        flash("Failed to sync hosts file. Run as Administrator.", "warning")
    return redirect("/")


@app.route("/export")
def export_links():
    links = load_links()
    return Response(
        json.dumps(links, indent=4),
        mimetype="application/json",
        headers={"Content-Disposition": "attachment;filename=minihop-backup.json"},
    )


@app.route("/import", methods=["POST"])
def import_links():
    file = request.files.get("backup_file")
    if not file or not file.filename.endswith(".json"):
        flash("Please select a valid .json backup file.", "error")
        return redirect("/")

    try:
        imported = json.load(file)
        if not isinstance(imported, dict):
            raise ValueError("Invalid format")

        links = load_links()
        count = 0
        for key, val in imported.items():
            if isinstance(val, dict) and "url" in val:
                tld = val.get("tld", "hop")
                full_domain = key if "." in key else f"{key}.{tld}"
                links[full_domain] = {
                    "url": val["url"],
                    "clicks": int(val.get("clicks", 0)),
                    "tld": full_domain.split(".")[-1],
                }
                count += 1
        save_links(links)
        flash(f"Successfully imported {count} links!", "success")
    except Exception:
        flash("Could not read JSON file. Make sure it is a valid MiniHop backup.", "error")

    return redirect("/")


if __name__ == "__main__":
    initial_links = load_links()
    save_links(initial_links)
    app.run(host="127.0.0.1", port=80, debug=False)