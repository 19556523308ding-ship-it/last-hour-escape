#!/usr/bin/env python3
"""Headless-Chromium screenshots + full playthrough probe for last-hour-escape."""
import pathlib, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
URL = (ROOT / "game" / "index.html").as_uri()
SHOTS = [("1-room.jpg", "room", 1280, 860), ("2-safe.jpg", "safe", 1280, 860),
         ("3-keypad.jpg", "keypad", 1280, 860), ("4-escape.jpg", "win", 1280, 860)]

with sync_playwright() as p:
    b = p.chromium.launch()
    for name, shot, w, h in SHOTS:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.goto(f"{URL}?shot={shot}")
        pg.wait_for_timeout(700)
        pg.screenshot(path=str(ROOT / "screenshots" / name), type="jpeg", quality=82)
        print("shot", name)
        pg.close()
    # mobile-width render (not shipped, QA only)
    pg = b.new_page(viewport={"width": 390, "height": 760})
    pg.goto(f"{URL}?shot=room"); pg.wait_for_timeout(500)
    pg.screenshot(path="/tmp/escape-mobile.jpg", type="jpeg", quality=82)
    pg.close()
    # full playthrough through real clicks
    pg = b.new_page(viewport={"width": 1280, "height": 860})
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(URL); pg.wait_for_timeout(400)
    pg.click("#startBtn")
    def hot(label): pg.click(f'button.hot[aria-label="{label}"]'); pg.wait_for_timeout(150)
    def item(name): pg.click(f"button.item:has-text('{name}')"); pg.wait_for_timeout(150)
    hot("Worn rug"); item("Brass key"); hot("Desk drawer")
    item("Screwdriver"); hot("Old radio")
    hot("Painting / safe"); hot("Painting / safe")
    # dials start sun/sun/sun; target moon(1) gear(3) star(2)
    for i, clicks in enumerate([1, 3, 2]):
        for _ in range(clicks):
            pg.click(f'[data-dial="{i}"]'); pg.wait_for_timeout(120)
    pg.click("#safeTry"); pg.wait_for_timeout(200)
    item("9V battery"); hot("Door keypad"); hot("Door keypad")
    for k in "0725":
        pg.click(f'[data-k="{k}"]'); pg.wait_for_timeout(120)
    item("Iron door key"); hot("Door & padlock"); hot("Door & padlock")
    pg.wait_for_timeout(500)
    won = pg.is_visible("#overlay.open")
    log = pg.inner_text("#log")
    print("playthrough won:", won, "| log:", log[:90], "| errors:", errors)
    b.close()
    sys.exit(0 if won and not errors else 1)
