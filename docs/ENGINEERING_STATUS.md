# NEXORA Client — engineering status

## Product target
- Windows x64 desktop launcher for Minecraft Java Edition
- Target game: Minecraft 1.21.11 with Fabric
- Game runtime target: Java 21
- Product name: NEXORA Client

## Upstream foundation and licensing
NEXORA is built from the pinned Prism Launcher source revision `40dc36e340238f6966c5f343d2ecd05712079fbc`.
The upstream project is licensed under GPL-3.0-only. Preserve upstream license and copyright notices in distributed builds.
NEXORA is an independent project and is not affiliated with Prism Launcher, Mojang Studios, or Microsoft.

## Implemented in the repository
- Windows x64 GitHub Actions build pipeline.
- Branding script changes the application identity, executable name, app metadata and generated resources to NEXORA.
- Custom NEXORA icon: obsidian background, cyan geometric N and hexagonal frame.
- Custom dark Obsidian palette, configured as the first-launch default theme.
- Windows NSIS installer packaging and portable ZIP artifact steps.
- Microsoft OAuth client ID is configurable through the repository secret `NEXORA_MSA_CLIENT_ID`; Microsoft sign-in is not enabled until a NEXORA-owned app registration is configured.

## Current validation
The latest workflow run is `51665099790`. At the last status check, checkout, branding, MSVC, Java 17 build-tool setup, Python setup and Qt installation had succeeded; CMake configuration was still running. Compilation, tests, installer packaging and artifact upload had not yet been confirmed.
A successful CI compile/test is not proof that the game launches. Minecraft 1.21.11 + Fabric must still be installed and launched to the Minecraft main menu on Windows before calling the client release-ready.

## Remaining milestones
1. Complete CMake configuration and fix any build errors.
2. Compile and run upstream tests.
3. Produce and inspect the NEXORA Windows installer and portable package.
4. Verify first launch, data directory behavior and Java 21 runtime setup.
5. Verify the Minecraft 1.21.11 + Fabric install/launch path and reach the game main menu.
6. Configure a NEXORA-owned Microsoft identity app before claiming Microsoft sign-in works.

## Security
Never commit Microsoft account tokens, session data, OAuth client secrets or private signing keys. Use repository secrets only for required public client configuration.
