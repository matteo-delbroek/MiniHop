import json
import os
import platform
import re
from flask import Flask, flash, redirect, render_template, request


app = Flask(__name__)
app.secret_key = "minihop-secret-key"

DATA_FILE = "links.json"
START_MARKER = "# --- START MINIHOP ---"
END_MARKER = "# --- END MINIHOP ---"

if platform.system() == "Windows":
    HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
else:
    HOSTS_PATH = "/etc/hosts"


def load_links():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_links(links):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(links, f, indent=4)
    return update_hosts_file(links)


def update_hosts_file(links):
    try:
        with open(HOSTS_PATH, "r", encoding="utf-8") as f:
            content = f.read()

        if START_MARKER in content and END_MARKER in content:
            before = content.split(START_MARKER)[0]
            after = content.split(END_MARKER)[1]
            content = before.rstrip() + after

        new_entries = [START_MARKER, "127.0.0.1 MiniHop.hop"]
        for short_name in links:
            new_entries.append(f"127.0.0.1 {short_name}.hop")
        new_entries.append(END_MARKER)

        updated_content = content.rstrip() + "\n\n" + "\n".join(new_entries) + "\n"
        with open(HOSTS_PATH, "w", encoding="utf-8") as f:
            f.write(updated_content)
        return True
    except PermissionError:
        return False


@app.route("/", defaults={"subpath": ""}, methods=["GET", "POST"])
@app.route("/<path:subpath>", methods=["GET", "POST"])
def index(subpath):
    host = request.host.split(":")[0].lower()
    links = load_links()

    if host.endswith(".hop") and host != "minihop.hop":
        short_name = host.replace(".hop", "")
        if short_name in links:
            links[short_name]["clicks"] = links[short_name].get("clicks", 0) + 1
            save_links(links)
            target = links[short_name]["url"]
            if subpath:
                target = target.rstrip("/") + "/" + subpath
            return redirect(target, code=302)
        return f"<h1>404 - '{host}' staat nog niet in MiniHop.</h1><p>Ga naar <a href='http://127.0.0.1'>127.0.0.1</a> om hem aan te maken!</p>", 404

    if request.method == "POST":
        raw_name = request.form.get("short_name", "").strip().lower()
        raw_name = raw_name.replace(".hop", "")
        short_name = re.sub(r"[^a-z0-9-]", "", raw_name)
        target_url = request.form.get("target_url", "").strip()

        if not short_name or not target_url:
            flash("Vul zowel een korte naam als een URL in!", "error")
        elif short_name == "minihop":
            flash("'minihop' is gereserveerd voor het dashboard zelf.", "error")
        else:
            if not target_url.startswith(("http://", "https://")):
                target_url = "https://" + target_url

            links[short_name] = {
                "url": target_url,
                "clicks": links.get(short_name, {}).get("clicks", 0),
            }
            hosts_ok = save_links(links)
            if hosts_ok:
                flash(f"Gelukt! Typ nu http://{short_name}.hop in je browser.", "success")
            else:
                flash("Link opgeslagen, maar start VS Code/terminal als Administrator om .hop in je hosts-bestand te zetten!", "warning")

        return redirect("/")
    hosts_writable = os.access(HOSTS_PATH, os.W_OK)
    return render_template("index.html", links=links, hosts_writable=hosts_writable)

@app.route("/delete/<short_name>")
def delete_link(short_name):
    links = load_links()
    if short_name in links:
        del links[short_name]
        save_links(links)
        flash(f"'{short_name}.hop' is verwijderd.", "success")
    return redirect("/")


if __name__ == "__main__":
    initial_links = load_links()
    save_links(initial_links)
    app.run(host="127.0.0.1", port=80, debug=True)
