# NEXORA Client

NEXORA Client is an independent Windows launcher for Minecraft: Java Edition.

## Target

- Windows x64
- Minecraft Java Edition 1.21.11
- Fabric Loader
- Java 21 runtime for the game

## Project status

The Windows CI pipeline builds the launcher from a pinned Prism Launcher source revision and applies NEXORA product identity and resources. A successful compile is not, by itself, proof that Minecraft 1.21.11 + Fabric launches correctly. The packaged installer and an end-to-end game launch must be validated before a release is called stable.

## Upstream and licensing

NEXORA is based on [Prism Launcher](https://github.com/PrismLauncher/PrismLauncher), which is licensed under **GNU GPL-3.0-only**. This repository's build pins the upstream source revision in `.github/workflows/windows-build.yml`. The upstream license and copyright notices must be retained in distributed builds.

NEXORA Client is an independent project. It is not affiliated with, endorsed by, or an official product of Prism Launcher, Mojang Studios, or Microsoft.

## Build

The Windows GitHub Actions workflow builds the application and packages the Windows installer. Run it from the Actions tab with `workflow_dispatch`, or push a change to one of the configured build paths.

Do not place Microsoft account tokens, OAuth client secrets, or private signing keys in this repository. Microsoft authentication requires a NEXORA-owned application registration. The Windows workflow reads its client ID from the GitHub Actions repository secret named `NEXORA_MSA_CLIENT_ID`; until that secret is configured, Microsoft sign-in is not enabled in the build. Do not reuse Prism Launcher's client ID. Configure the application for the Microsoft identity platform and the redirect URI expected by the upstream launcher before publishing.
