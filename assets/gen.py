"""Generate the profile README's SVG assets (hero light/dark, wide and phone; icons).

Run from the repo root: python3 assets/gen.py assets
"""
import os, sys
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
FONT = "Inter, 'SF Pro Text', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"

THEMES = {
    "light": dict(card="#F2F3F5", tile="#FFFFFF", line="#D6D9DE", ink="#16181B", sub="#5B616A",
                  faint="#8A9099", accent="#B9852C", accent_soft="#F1E3C6", screen="#1F2328", screen2="#2C3138",
                  body="#E4E6EA", glow="#E0B565"),
    "dark": dict(card="#1A1D22", tile="#22262C", line="#353A42", ink="#F1F2F4", sub="#A3A9B1",
                 faint="#737A84", accent="#E0B565", accent_soft="#3A3224", screen="#0F1114", screen2="#262A31",
                 body="#2B2F36", glow="#E0B565"),
}


CSS = '<style>@media (prefers-reduced-motion: no-preference){.walker{animation:walk 7s linear infinite}@keyframes walk{0%{transform:translateX(-100px);opacity:0}4%{opacity:1}80%{transform:none}92%{opacity:1}100%{transform:none;opacity:0}}.bob{animation:bob .44s steps(2) infinite}@keyframes bob{50%{transform:translateY(-2px)}}.marker{animation:track 7s linear infinite}@keyframes track{0%{transform:translate(-76px,50px);opacity:0}4%{opacity:1}26.7%{transform:translate(-54px,22px)}49%{transform:translate(-26px,32px)}80%{transform:none}92%{opacity:1}100%{transform:none;opacity:0}}.trail{animation:draw 7s linear infinite}@keyframes draw{0%{stroke-dashoffset:1;opacity:1}80%{stroke-dashoffset:0}92%{opacity:1}100%{stroke-dashoffset:0;opacity:0}}.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 1.4s ease-out infinite}@keyframes pulse{0%{transform:scale(.6);opacity:.6}100%{transform:scale(2.4);opacity:0}}.hills{animation:hills 5s linear infinite}@keyframes hills{to{transform:translateX(-106px)}}.halo{transform-box:fill-box;transform-origin:center;animation:halo 4s ease-in-out infinite}@keyframes halo{50%{transform:scale(1.25);opacity:.2}}.star{animation:tw 3s ease-in-out infinite}.s1{animation-delay:-1s}.s2{animation-delay:-2s}@keyframes tw{50%{opacity:.15}}.led{animation:led 2.2s steps(1) infinite}@keyframes led{50%{opacity:.25}}}</style>'


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(title)}" font-family="{FONT}"><title>{esc(title)}</title>{CSS}{body}</svg>\n')


def text(x, y, s, size, fill, weight=400, anchor="start", ls=0):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}">{esc(s)}</text>')


# Line icons on a 24px grid, stroke-only.
ICONS = {
    "pad": '<rect x="2.5" y="7" width="19" height="11" rx="5.5"/><path d="M7.5 10.5v4M5.5 12.5h4"/>'
           '<circle cx="15.5" cy="11.5" r=".9"/><circle cx="17.8" cy="13.8" r=".9"/>',
    "bolt": '<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6z"/>',
    "screens": '<rect x="4" y="2.5" width="16" height="9" rx="1.5"/><rect x="6" y="13.5" width="12" height="8" rx="1.5"/>'
               '<path d="M9 17.5h6"/>',
    "wrench": '<path d="M14.5 3.5a5 5 0 0 0-4.6 6.9L3.5 16.8a2 2 0 0 0 2.8 2.8l6.4-6.4a5 5 0 0 0 6.9-4.6l-3 3-2.8-.7-.7-2.8z"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.3-4.9M4 4v4h4M4 13a8 8 0 0 0 14.3 4.9M20 20v-4h-4"/>',
    "shield": '<path d="M12 2.5 4.5 5.5v6c0 4.6 3.2 8.3 7.5 10 4.3-1.7 7.5-5.4 7.5-10v-6z"/><path d="m8.8 12 2.2 2.2 4.4-4.4"/>',
    "grid": '<rect x="3" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.5"/>'
            '<rect x="3" y="13.5" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.5"/>',
    "chat": '<path d="M4 5.5h16v10H9l-5 4z"/><path d="M8 10.5h8"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z"/>',
}


def icon(name, x, y, color, scale=1.0):
    return (f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')


def device(t, x, y):
    """A dual-screen clamshell: the player walks on top, the companion tracks them live below."""
    g = [f'<g transform="translate({x} {y})">']
    g.append('<defs><clipPath id="top"><rect x="12" y="12" width="212" height="116" rx="6"/></clipPath></defs>')
    # top half
    g.append(f'<rect x="0" y="0" width="236" height="140" rx="16" fill="{t["body"]}"/>')
    g.append(f'<rect x="12" y="12" width="212" height="116" rx="6" fill="{t["screen"]}"/>')
    g.append('<g clip-path="url(#top)">')
    for i, (sx, sy) in enumerate(((40, 30), (96, 22), (140, 40))):
        g.append(f'<circle cx="{sx}" cy="{sy}" r="1.2" fill="{t["sub"]}" class="star s{i}"/>')
    g.append(f'<circle cx="182" cy="44" r="22" fill="{t["glow"]}" opacity=".12" class="halo"/>')
    g.append(f'<circle cx="182" cy="44" r="13" fill="{t["glow"]}" opacity=".9"/>')
    waves = "".join(" t53 0" for _ in range(7))
    g.append(f'<path d="M0 90 q26.5 -16 53 0{waves} V128 H0z" fill="{t["screen2"]}" opacity=".55" class="hills"/>')
    g.append(f'<path d="M12 101 C80 95 150 101 224 97 V128 H12z" fill="{t["screen2"]}"/>')
    g.append('<g class="walker"><g class="bob">')
    g.append(f'<rect x="146" y="82" width="10" height="16" rx="3" fill="{t["sub"]}"/>')
    g.append(f'<circle cx="151" cy="77" r="5" fill="{t["sub"]}"/>')
    g.append('</g></g></g>')
    # hinge
    g.append(f'<rect x="20" y="140" width="196" height="8" rx="3" fill="{t["line"]}"/>')
    # bottom half
    g.append(f'<rect x="0" y="148" width="236" height="132" rx="16" fill="{t["body"]}"/>')
    g.append(f'<circle cx="118" cy="268" r="2" fill="{t["glow"]}" class="led"/>')
    g.append(f'<circle cx="34" cy="186" r="15" fill="none" stroke="{t["line"]}" stroke-width="2"/>')
    g.append(f'<circle cx="34" cy="186" r="7" fill="{t["line"]}"/>')
    for cx, cy in ((202, 174), (214, 186), (202, 198), (190, 186)):
        g.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="{t["line"]}"/>')
    g.append(f'<rect x="62" y="160" width="112" height="84" rx="5" fill="{t["screen"]}"/>')
    # companion: a map grid, the planned route, the walked trail and a live marker
    for i in range(1, 4):
        g.append(f'<path d="M{62 + i * 28} 164v76M66 {160 + i * 21}h104" stroke="{t["screen2"]}" stroke-width="1"/>')
    route = "M78 228 L100 200 L128 210 L154 178"
    g.append(f'<path d="{route}" fill="none" stroke="{t["faint"]}" stroke-width="1.4" stroke-dasharray="2 4" '
             f'stroke-linecap="round" opacity=".7"/>')
    g.append(f'<path d="{route}" fill="none" stroke="{t["glow"]}" stroke-width="2" stroke-linecap="round" '
             f'stroke-linejoin="round" pathLength="1" stroke-dasharray="1" class="trail"/>')
    g.append('<g class="marker">')
    g.append(f'<circle cx="154" cy="178" r="9" fill="{t["glow"]}" opacity=".25" class="pulse"/>')
    g.append(f'<circle cx="154" cy="178" r="4" fill="{t["glow"]}"/>')
    g.append('</g>')
    g.append(f'<circle cx="34" cy="246" r="9" fill="none" stroke="{t["line"]}" stroke-width="2"/>')
    g.append(f'<circle cx="202" cy="246" r="9" fill="none" stroke="{t["line"]}" stroke-width="2"/>')
    g.append('</g>')
    return "".join(g)


def hero(t):
    w, h = 880, 340
    b = [f'<rect width="{w}" height="{h}" rx="20" fill="{t["card"]}"/>', device(t, 48, 30)]
    x = 340
    b.append(text(x, 140, "intermission88", 54, t["ink"], 650, ls=-1.6))
    b.append(text(x, 182, "Community manager of the Peanuts Native Discord", 20, t["ink"], 500, ls=-0.2))
    b.append(text(x, 226, "Peanuts Native runs Switch games natively on dual-screen", 16, t["sub"]))
    b.append(text(x, 250, "Android handhelds. I look after the people playing it,", 16, t["sub"]))
    b.append(text(x, 274, "test new games and contribute fixes.", 16, t["sub"]))
    return svg(w, h, "".join(b), "intermission88, community manager of the Peanuts Native Discord. Peanuts Native "
               "runs Switch games natively on dual-screen Android handhelds.")


def hero_phone(t):
    w, h = 400, 600
    b = [f'<rect width="{w}" height="{h}" rx="20" fill="{t["card"]}"/>', device(t, 82, 28)]
    x = 32
    b.append(text(x, 364, "intermission88", 40, t["ink"], 650, ls=-1.2))
    b.append(text(x, 400, "Community manager of the", 19, t["ink"], 500, ls=-0.2))
    b.append(text(x, 424, "Peanuts Native Discord", 19, t["ink"], 500, ls=-0.2))
    for i, ln in enumerate(["Peanuts Native runs Switch games", "natively on dual-screen Android",
                            "handhelds. I look after the people", "playing it, test new games and",
                            "contribute fixes."]):
        b.append(text(x, 466 + i * 25, ln, 17, t["sub"]))
    return svg(w, h, "".join(b), "intermission88, community manager of the Peanuts Native Discord. Peanuts Native "
               "runs Switch games natively on dual-screen Android handhelds.")


def tile(t, x, y, w, h, ic, title, lines):
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{t["tile"]}"/>',
         f'<rect x="{x + 20}" y="{y + 20}" width="36" height="36" rx="9" fill="{t["accent_soft"]}"/>',
         icon(ic, x + 26, y + 26, t["accent"]),
         text(x + 72, y + 44, title, 16, t["ink"], 600, ls=-0.2)]
    for i, ln in enumerate(lines):
        b.append(text(x + 20, y + 84 + i * 21, ln, 14, t["sub"]))
    return "".join(b)


def peanuts(t):
    w, h = 880, 444
    b = [f'<rect width="{w}" height="{h}" rx="20" fill="{t["card"]}"/>',
         text(32, 56, "Peanuts Native", 26, t["ink"], 650, ls=-0.5),
         text(32, 84, "Switch games on dual-screen Android, with a live companion on the second screen.", 15, t["sub"]),
         text(32, 120, "What I've contributed", 14, t["faint"], 500)]
    tw, th, gap = 400, 128, 16
    tiles = [
        ("pad", "New games", ["Brought up on the AYN Thor, from Minecraft", "Dungeons II and LEGO to Super Mario RPG and Kirby."]),
        ("bolt", "Performance and graphics", ["Frame pacing, CPU threads, stutter", "and Vulkan rendering fixes."]),
        ("screens", "Bottom screen and overlay", ["The stats page, the in-game overlay,", "CRT filters and play time."]),
        ("wrench", "Tools", ["The PC and Mac pack builder, and the", "guide for adding new games."]),
    ]
    for i, (ic, ti, ln) in enumerate(tiles):
        b.append(tile(t, 32 + (i % 2) * (tw + gap), 140 + (i // 2) * (th + gap), tw, th, ic, ti, ln))
    return svg(w, h, "".join(b), "Peanuts Native contributions: new games brought up on the AYN Thor; performance "
               "and graphics fixes; the bottom screen stats page and in-game overlay; the PC and Mac pack builder.")


def sedot(t):
    w, h = 880, 268
    b = [f'<rect width="{w}" height="{h}" rx="20" fill="{t["card"]}"/>',
         text(32, 56, "SedotDeck", 26, t["ink"], 650, ls=-0.5),
         text(32, 84, "Obtainium for Steam Deck. Add a recomp, PC port or emulator once,", 15, t["sub"]),
         text(32, 106, "and it stays up to date in your Steam library.", 15, t["sub"])]
    items = [("refresh", "Update all", ["GitHub, GitLab, Codeberg,", "Gitea and Forgejo"]),
             ("shield", "Save backups", ["Zipped before every update,", "with rollback"]),
             ("grid", "Desktop and Game Mode", ["An AppImage and a Decky", "plugin, no sudo"])]
    tw, gap = 261, 16
    for i, (ic, ti, ln) in enumerate(items):
        x, y = 32 + i * (tw + gap), 132
        b.append(f'<rect x="{x}" y="{y}" width="{tw}" height="108" rx="12" fill="{t["tile"]}"/>')
        b.append(icon(ic, x + 20, y + 20, t["accent"]))
        b.append(text(x + 54, y + 37, ti, 15, t["ink"], 600, ls=-0.2))
        for j, s in enumerate(ln):
            b.append(text(x + 20, y + 68 + j * 20, s, 13.5, t["sub"]))
    return svg(w, h, "".join(b), "SedotDeck, Obtainium for Steam Deck: update all from five code hosts, "
               "save backups with rollback, an AppImage and a Decky plugin.")


def button(t, ic, label, w):
    h = 44
    b = [f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="22" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>',
         icon(ic, 16, 11, t["ink"], 0.92),
         text(46, 27.5, label, 15, t["ink"], 550)]
    return svg(w, h, "".join(b), label)


for name, t in THEMES.items():
    with open(os.path.join(OUT, f"hero-{name}.svg"), "w") as f:
        f.write(hero(t))
    with open(os.path.join(OUT, f"hero-phone-{name}.svg"), "w") as f:
        f.write(hero_phone(t))
# a mid amber that reads on both GitHub themes
for k in ("pad", "bolt", "screens", "wrench", "refresh", "shield", "grid"):
    with open(os.path.join(OUT, f"icon-{k}.svg"), "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="-2 -2 28 28">'
                f'{icon(k, 0, 0, "#C8913A")}</svg>\n')
print("ok")
