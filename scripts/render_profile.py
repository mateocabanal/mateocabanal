#!/usr/bin/env python3
"""Render the profile's cards and README; the approved header is never generated."""
import json
from datetime import datetime
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo
from svg_art import Canvas, fit_text, text_width

ROOT = Path(__file__).resolve().parents[1]
ICONS = {"logan": "\uf2db", "riscvm": "\uf109", "tinyhttp": "\uf121", "bjit": "\uf120"}
CATEGORIES = {"logan": "LOCAL INFERENCE", "riscvm": "RISC-V EMULATION", "tinyhttp": "NETWORKING", "bjit": "CODE GENERATION"}

def picture(stem, alt, width="100%", version=None):
    suffix = f"?v={version}" if version else ""
    size_attr = f' width="{width}"' if width is not None else ""
    return f'''<picture>
  <source media="(max-width: 520px) and (prefers-color-scheme: dark)" srcset="./assets/{stem}-dark-mobile.svg{suffix}">
  <source media="(max-width: 520px)" srcset="./assets/{stem}-light-mobile.svg{suffix}">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/{stem}-dark.svg{suffix}">
  <img src="./assets/{stem}-light.svg{suffix}"{size_attr} alt="{escape(alt, quote=True)}">
</picture>'''

def project_card(project, theme, mobile=False):
    w, h = (400, 202) if mobile else (800, 178)
    c = Canvas(w, h, theme, project["title"], " ".join(project["summary"]))
    c.frame(fill_opacity=0.12)
    x = 23 if mobile else 30
    c.text(ICONS.get(project["slug"], "\uf121"), x, 40 if mobile else 46, 22 if mobile else 25, "iris")
    c.text(project["title"], x+34 if mobile else x+41, 40 if mobile else 47, 25 if mobile else 30)
    c.text("\uf08e", w-42 if mobile else w-48, 39 if mobile else 44, 17 if mobile else 20, "muted")
    if mobile:
        for i, line in enumerate(project["mobile_summary"]):
            c.text(line, x, 80+i*25, 17.5)
        c.path(f"M{x} 154H{w-x}", "line")
        tags = " / ".join(project["tags"])
        c.text(tags, x, 183, 16, "foam")
    else:
        category = CATEGORIES[project["slug"]]
        c.text(category, w-80-text_width(category, 18), 43, 18, "muted")
        for i, line in enumerate(project["summary"]):
            c.text(line, x, 86+i*27, 20)
        c.text(" / ".join(project["tags"]), x, 153, 18, "foam")
    return c.finish()

def push_date(timestamp, timezone_name):
    return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).astimezone(ZoneInfo(timezone_name)).date().isoformat()

def activity_card(data, theme, mobile=False, timezone_name="America/Los_Angeles"):
    w, h = (400, 312) if mobile else (800, 242)
    count = data["public_originals"]
    pushes = data["recent_pushes"]
    description = f'{count} owned public repositories, forks and this profile excluded. Latest public pushes, dated in {timezone_name}: ' + "; ".join(f'{p["name"]} on {push_date(p["pushed_at"],timezone_name)}' for p in pushes)
    c = Canvas(w, h, theme, "Public activity", description)
    c.frame()
    if mobile:
        c.text(str(count), 24, 44, 30, "iris")
        c.text("public repos", 24+text_width(str(count),30)+17, 43, 20)
        c.text("owned / forks + profile excluded", 24, 68, 16, "muted")
        c.path("M24 85H376", "line")
        c.text("Latest public pushes", 24, 111, 16, "foam")
        for i, push in enumerate(pushes):
            y = 145+i*54
            c.text(fit_text(push["name"],18,348), 24, y, 18)
            label = push_date(push["pushed_at"],timezone_name) + " / " + (push.get("language") or "unclassified")
            c.text(fit_text(label,16,348), 24, y+22, 16, "muted")
        if not pushes:
            c.text("No public pushes available", 24, 157, 17, "muted")
    else:
        c.text("PUBLIC REPOS", 30, 42, 18, "foam")
        c.text(str(count), 30, 112, 52, "iris")
        c.text("owned", 30, 154, 18, "muted")
        c.text("forks excluded", 30, 180, 18, "muted")
        c.text("profile excluded", 30, 206, 18, "muted")
        c.path("M248 30V212", "line")
        c.text("Latest public pushes", 280, 42, 18, "foam")
        for i, push in enumerate(pushes):
            y = 82+i*58
            c.text(fit_text(push["name"],20,480), 280, y, 20)
            label = push_date(push["pushed_at"],timezone_name) + " / " + (push.get("language") or "unclassified")
            c.text(fit_text(label,18,480), 280, y+25, 18, "muted")
        if not pushes:
            c.text("No public pushes available", 280, 103, 18, "muted")
    return c.finish()

def signature(theme, mobile=False):
    w, h = (400, 80) if mobile else (800, 82)
    c = Canvas(w, h, theme, "Mateo in hexadecimal", "The UTF-8 bytes 4d 61 74 65 6f spell Mateo.")
    c.path(f"M1 1H{w-1}", "line")
    size = 17 if mobile else 21
    text = "4d 61 74 65 6f"
    x = (w-text_width(text,size))/2
    c.text(text, x, 37 if mobile else 39, size, "iris")
    sub = "// Mateo, in bytes"
    subsize = 16 if mobile else 18
    c.text(sub, (w-text_width(sub,subsize))/2, 63 if mobile else 68, subsize, "muted")
    return c.finish()

def validate_inputs(config, activity):
    if config["username"] != activity["username"]:
        raise ValueError("Activity belongs to a different profile")
    if type(activity["public_originals"]) is not int or activity["public_originals"] < 0:
        raise ValueError("Invalid public repository count")
    if len(activity["recent_pushes"]) > 3:
        raise ValueError("Expected at most three public pushes")
    for project in config["projects"]:
        expected = f'https://github.com/{config["username"]}/{project["slug"]}'
        if project["url"].lower() != expected.lower():
            raise ValueError("Project URL does not match its repository")
        if not 1 <= len(project["summary"]) <= 2 or not 1 <= len(project["mobile_summary"]) <= 3:
            raise ValueError("Invalid project line count")

def render():
    config = json.loads((ROOT/"profile.json").read_text())
    activity = json.loads((ROOT/"data/activity.json").read_text())
    validate_inputs(config, activity)
    timezone_name = config["display_timezone"]
    output = {}
    for theme in ("dark", "light"):
        for mobile in (False, True):
            suffix = f'{theme}{"-mobile" if mobile else ""}.svg'
            for project in config["projects"]:
                output[f'assets/project-{project["slug"]}-{suffix}'] = project_card(project, theme, mobile)
            output[f'assets/activity-{suffix}'] = activity_card(activity, theme, mobile, timezone_name)
            output[f'assets/signature-{suffix}'] = signature(theme, mobile)
    cards = []
    for project in config["projects"]:
        alt = project["title"] + ": " + " ".join(project["summary"]) + " View repository."
        cards.append('<p>\n<a href="' + project["url"] + '">\n' + picture('project-'+project["slug"],alt) + '\n</a>\n</p>')
    activity_alt = f'{activity["public_originals"]} owned public repos, forks and this profile excluded. Latest public pushes, in {timezone_name}: ' + "; ".join(p["name"]+" ("+push_date(p["pushed_at"],timezone_name)+")" for p in activity["recent_pushes"])
    links = " · ".join(f'[{p["name"]}]({p["url"]})' for p in activity["recent_pushes"])
    blocks = {
        "HEADER": picture("header", "Mateo — CS student. Rust, C and C++. Systems programming and local AI. Linux and macOS. Neovim.", width="100%", version="compact-1c93275"),
        "PROJECT_CARDS": "\n\n".join(cards),
        "ACTIVITY": picture("activity",activity_alt) + ("\n\nLatest pushes: " + links + "." if links else ""),
        "SIGNATURE": picture("signature","4d 61 74 65 6f — Mateo, in UTF-8 bytes."),
    }
    template = (ROOT/"README.template.md").read_text()
    for key, value in blocks.items():
        marker = "{{" + key + "}}"
        if key in ("PROJECT_CARDS", "ACTIVITY", "SIGNATURE") and marker not in template:
            continue
        if template.count(marker) != 1:
            raise ValueError(f"Expected exactly one {marker} in README.template.md")
        template = template.replace(marker, value)
    output["README.md"] = template
    changed = []
    # Every component is rendered and checked before any existing file is replaced.
    for name, content in output.items():
        path = ROOT/name
        if not path.exists() or path.read_text() != content:
            tmp = path.with_suffix(path.suffix+".tmp")
            tmp.write_text(content)
            tmp.replace(path)
            changed.append(name)
    print(json.dumps({"generated":len(output),"changed":changed},indent=2))

if __name__ == "__main__":
    render()
