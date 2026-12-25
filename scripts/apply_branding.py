from pathlib import Path
import shutil
from PIL import Image, ImageDraw

root = Path(".")
program_dir = root / "program_info"
program = program_dir / "CMakeLists.txt"
text = program.read_text(encoding="utf-8")
replacements = {
    'set(Launcher_CommonName "PrismLauncher")': 'set(Launcher_CommonName "NEXORA")',
    'set(Launcher_DisplayName "Prism Launcher")': 'set(Launcher_DisplayName "NEXORA Client")',
    'set(Launcher_AppID "org.prismlauncher.PrismLauncher")': 'set(Launcher_AppID "com.nexora.client")',
    'set(Launcher_Domain "prismlauncher.org")': 'set(Launcher_Domain "nexora.client")',
    'set(Launcher_Git "https://github.com/PrismLauncher/PrismLauncher")': 'set(Launcher_Git "https://github.com/pddodk42-create/NEXORA-Client")',
    'set(Launcher_ENVName "PRISMLAUNCHER" PARENT_SCOPE)': 'set(Launcher_ENVName "NEXORA" PARENT_SCOPE)',
    'set(Launcher_Authors "MultiMC & Prism Launcher Contributors")': 'set(Launcher_Authors "NEXORA Client contributors; Prism Launcher, PolyMC and MultiMC contributors")',
}
for old, new in replacements.items():
    if old not in text:
        raise SystemExit(f"Expected branding marker not found: {old}")
    text = text.replace(old, new)
text = text.replace(
    'set(Launcher_Copyright "© 2022-2026 Prism Launcher Contributors\\\\n© 2021-2022 PolyMC Contributors\\\\n© 2012-2021 MultiMC Contributors")',
    'set(Launcher_Copyright "NEXORA Client; based on Prism Launcher\\\\n© 2022-2026 Prism Launcher Contributors\\\\n© 2021-2022 PolyMC Contributors\\\\n© 2012-2021 MultiMC Contributors")'
)
program.write_text(text, encoding="utf-8")

copies = {
    "prismlauncher.rc.in": "NEXORA.rc.in",
    "prismlauncher.qrc.in": "NEXORA.qrc.in",
    "prismlauncher.manifest.in": "NEXORA.manifest.in",
    "prismlauncher.6.scd.in": "NEXORA.6.scd.in",
    "org.prismlauncher.PrismLauncher.desktop.in": "com.nexora.client.desktop.in",
    "org.prismlauncher.PrismLauncher.metainfo.xml.in": "com.nexora.client.metainfo.xml.in",
    "org.prismlauncher.PrismLauncher.mime.xml": "com.nexora.client.mime.xml",
}
for source, target in copies.items():
    src, dst = program_dir / source, program_dir / target
    if not src.is_file():
        raise SystemExit(f"Missing upstream resource template: {src}")
    shutil.copy2(src, dst)

# Keep the Qt resource initializer in main.cpp synchronized with the renamed .qrc file.
main_cpp = root / "launcher" / "main.cpp"
main_text = main_cpp.read_text(encoding="utf-8")
old_resource = "Q_INIT_RESOURCE(prismlauncher);"
new_resource = "Q_INIT_RESOURCE(NEXORA);"
if old_resource not in main_text:
    raise SystemExit("Qt resource initialization marker not found in launcher/main.cpp")
main_cpp.write_text(main_text.replace(old_resource, new_resource), encoding="utf-8")

# NEXORA visual identity: an ice-blue geometric N inside an obsidian hexagon.
svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#111827"/><stop offset="1" stop-color="#050914"/></linearGradient>
 <linearGradient id="cyan" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#9AF7FF"/><stop offset=".48" stop-color="#28C8F5"/><stop offset="1" stop-color="#397BFF"/></linearGradient>
 <filter id="glow"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect x="8" y="8" width="240" height="240" rx="58" fill="url(#bg)"/>
<path d="M128 27 214 77v102l-86 50-86-50V77z" fill="none" stroke="#1B3855" stroke-width="5"/>
<path d="M76 177V79h22l60 64V79h22v98h-21L98 112v65z" fill="url(#cyan)" filter="url(#glow)"/>
<path d="M76 177 98 177 98 112" fill="none" stroke="#D8FCFF" stroke-opacity=".7" stroke-width="3"/>
</svg>'''
svg_path = program_dir / "com.nexora.client.svg"
svg_path.write_text(svg, encoding="utf-8")

def make_icon(size):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pad = max(1, size // 32)
    d.rounded_rectangle((pad, pad, size-pad-1, size-pad-1), radius=size//4, fill=(8, 15, 29, 255))
    pts = [(size*.5,size*.10),(size*.84,size*.30),(size*.84,size*.70),(size*.5,size*.90),(size*.16,size*.70),(size*.16,size*.30)]
    d.line(pts+[pts[0]], fill=(35,105,145,255), width=max(1,size//42), joint="curve")
    stroke=max(2,size//8)
    d.line([(size*.29,size*.70),(size*.29,size*.30),(size*.70,size*.70),(size*.70,size*.30)], fill=(52,211,242,255), width=stroke, joint="curve")
    d.line([(size*.29,size*.30),(size*.70,size*.70)], fill=(151,245,255,255), width=stroke, joint="curve")
    return im

icon = make_icon(256)
icon.save(program_dir / "NEXORA.ico", format="ICO", sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
icon.save(program_dir / "com.nexora.client_256.png", format="PNG")

main = root / "CMakeLists.txt"
text = main.read_text(encoding="utf-8")
old = 'set(Launcher_APP_BINARY_NAME "prismlauncher" CACHE STRING "Name of the Launcher binary")'
new = 'set(Launcher_APP_BINARY_NAME "NEXORA" CACHE STRING "Name of the Launcher binary")'
if old not in text:
    raise SystemExit("Launcher binary-name marker not found")
main.write_text(text.replace(old, new), encoding="utf-8")

theme = root / "launcher" / "ui" / "themes" / "DarkTheme.cpp"
theme_text = theme.read_text(encoding="utf-8")
theme_replacements = {
    'return QObject::tr("Dark");': 'return QObject::tr("NEXORA Obsidian");',
    'QColor(49, 49, 49)': 'QColor(13, 19, 32)',
    'QColor(34, 34, 34)': 'QColor(8, 13, 24)',
    'QColor(42, 42, 42)': 'QColor(18, 29, 46)',
    'QColor(42, 130, 218)': 'QColor(28, 155, 205)',
    'QColor(48, 48, 48)': 'QColor(17, 27, 43)',
    'QColor(47, 163, 198)': 'QColor(55, 205, 235)',
    'QColor(150, 219, 89)': 'QColor(44, 190, 225)',
    'return 0.5;': 'return 0.0;',
}
for old, new in theme_replacements.items():
    if old not in theme_text:
        raise SystemExit(f"Dark theme marker not found: {old}")
    theme_text = theme_text.replace(old, new)
theme.write_text(theme_text, encoding="utf-8")

manager = root / "launcher" / "ui" / "themes" / "ThemeManager.cpp"
manager_text = manager.read_text(encoding="utf-8")
old_default = '    if (applicationTheme == "") {\n        applicationTheme = m_defaultStyle;\n    }'
new_default = '    if (applicationTheme == "") {\n        applicationTheme = "dark";\n    }'
if old_default not in manager_text:
    raise SystemExit("Default application theme marker not found")
manager.write_text(manager_text.replace(old_default, new_default), encoding="utf-8")

print("NEXORA branding, Obsidian theme and Qt resource initializer applied")
