# Standalone Windows build

From the checkout, use the locked build group:

    uv sync --locked --group build
    uv run --group build pyinstaller --noconfirm packaging/repocheck.spec
    .\dist\repocheck.exe --help
    .\dist\repocheck.exe python-hyper/h11 --saved --json

The spec bundles the same engine and JSON resources without retraining. Build on the target OS. A Windows build does not verify macOS.

Place repocheck.exe and packaging/Open-RepoCheck.cmd together in a portable folder. The launcher keeps errors visible and opens repository entry. The executable runs without an external Python installation. These commands publish no release.

Verify help, saved inference, JSON parsing, and unavailable results outside the checkout and from a path containing spaces. Record OS, model hash, commit, and results. Preserve documented exit codes.

The executable is unsigned. Uploading, signing, publishing, and deploying are separate release work.
