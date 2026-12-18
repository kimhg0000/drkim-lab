# Nuance Notebook tools (Claude-managed)

Screenshots of the live page for Korean Language post covers and figures.

    mkdir -p /home/claude/fonts && cd /home/claude/fonts && npm init -y && npm i @fontsource/bangers @fontsource/noto-sans-kr
    pip install playwright --break-system-packages   # Chrome at /usr/bin/google-chrome
    SHOT_OUT=/home/claude/shots python3 nuance-tools/shot.py jobs.json

jobs.json is a list of [name, width, height, "#hash", [js actions], target]
where target is a CSS selector ("#stage", "#panel", ".sgrid", "#cv") or "view" for the viewport.
Example action to set the sound slider: (()=>{const k=document.getElementById('k');k.value=0.9;k.dispatchEvent(new Event('input'))})()
Example action to open scene 3: document.querySelectorAll('.tab')[2].click()
