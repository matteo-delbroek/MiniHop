import json
import os
import platform
import re
from flask import Flask, render_template, request, redirect, flash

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
        return {
            "yt": {"url": "https://www.youtube.com", "clicks": 0},
            "ds": {"url": "https://discord.com", "clicks": 0}
        }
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

        new_entries = [START_MARKER, "127.0.0.1 minihop.hop"]
        for short_name in links:
            new_entries.append(f"127.0.0.1 {short_name}.hop")
        new_entries.append(END_MARKER)

        updated_content = content.rstrip() + "\n\n" + "\n".join(new_entries) + "\n"
        with open(HOSTS_PATH, "w", encoding="utf-8") as f:
            f.write(updated_content)
        return True
    except PermissionError:
        return False