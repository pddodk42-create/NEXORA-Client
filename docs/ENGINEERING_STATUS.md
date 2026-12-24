# NEXORA Client — engineering status

## Product target
- Windows desktop Minecraft Java launcher
- Minecraft 1.21.11
- Fabric loader
- Java 21 runtime
- Product name: NEXORA Client

## Upstream foundation
The selected technical foundation is Prism Launcher: https://github.com/PrismLauncher/PrismLauncher
Its upstream README explicitly permits forks and custom builds subject to GPL-3.0-only compliance, clear independent-project attribution, and replacement/removal of Prism's API keys when making a derivative build.

NEXORA is independent and is not endorsed by or affiliated with Prism Launcher, Mojang, or Microsoft.

## Current repository work
- Project README initialized.
- GitHub Actions Windows baseline build workflow added at `.github/workflows/windows-build.yml`.
- The workflow checks out the upstream source and its submodules, uses the upstream Windows dependency setup/package actions, configures API keys as empty strings, then builds and runs upstream tests.

## Important limitations
The workflow currently builds the upstream Prism baseline in CI; it does not yet produce a fully branded NEXORA launcher or configure a pre-created Minecraft 1.21.11 Fabric instance. Those are subsequent milestones.
A successful CI compile/test is not proof that the game launches on a user's PC. Final validation requires launching the produced Windows build, installing Minecraft 1.21.11 + Fabric, and reaching the Minecraft main menu.

## Next milestones
1. Run and fix the Windows CI baseline.
2. Pin the exact upstream commit used for reproducible builds.
3. Apply NEXORA product identity and app metadata without breaking updater/runtime behavior.
4. Configure and test Minecraft 1.21.11 + Fabric using the launcher's normal version metadata flow.
5. Produce a distributable Windows package.
6. Verify a real game launch on Windows.

## Security
Never commit Microsoft account tokens, session data, client secrets, or private signing keys. Use GitHub Actions secrets only when required.
