from pathlib import Path
import shutil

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

# The upstream CMake files derive resource filenames from the product ID and
# executable name. Keep the upstream templates available under the new names.
copies = {
    "prismlauncher.rc.in": "NEXORA.rc.in",
    "prismlauncher.qrc.in": "NEXORA.qrc.in",
    "prismlauncher.manifest.in": "NEXORA.manifest.in",
    "prismlauncher.ico": "NEXORA.ico",
    "prismlauncher.6.scd.in": "NEXORA.6.scd.in",
    "org.prismlauncher.PrismLauncher.desktop.in": "com.nexora.client.desktop.in",
    "org.prismlauncher.PrismLauncher.metainfo.xml.in": "com.nexora.client.metainfo.xml.in",
    "org.prismlauncher.PrismLauncher.mime.xml": "com.nexora.client.mime.xml",
    "org.prismlauncher.PrismLauncher.svg": "com.nexora.client.svg",
    "org.prismlauncher.PrismLauncher_256.png": "com.nexora.client_256.png",
}
for source, target in copies.items():
    src = program_dir / source
    dst = program_dir / target
    if not src.is_file():
        raise SystemExit(f"Missing upstream resource template: {src}")
    shutil.copy2(src, dst)

main = root / "CMakeLists.txt"
text = main.read_text(encoding="utf-8")
old = 'set(Launcher_APP_BINARY_NAME "prismlauncher" CACHE STRING "Name of the Launcher binary")'
new = 'set(Launcher_APP_BINARY_NAME "NEXORA" CACHE STRING "Name of the Launcher binary")'
if old not in text:
    raise SystemExit("Launcher binary-name marker not found")
main.write_text(text.replace(old, new), encoding="utf-8")
print("NEXORA branding patch applied")
