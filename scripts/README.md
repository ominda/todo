Build scripts

- `build-all.ps1` - PowerShell script to build all Docker images locally. Usage:

  .\scripts\build-all.ps1 -Tag dev

- `Makefile` - Targets for `build-user`, `build-task`, `build-project`, `build-frontend`, and `build-all` (useful on systems with `make`).

Notes:
- Images are tagged using the pattern `todo-<service>:<tag>` (default `dev`).
- CI pipelines should build and tag images with CI build numbers and push to a registry.
