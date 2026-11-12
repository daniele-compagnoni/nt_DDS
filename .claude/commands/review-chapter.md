---
description: Independent review of chapter N (correctness, completeness, build)
argument-hint: <chapter number>
---
Use the `chapter-reviewer` agent on chapter **$ARGUMENTS** (file and brief per `plan/chapters.json`). Afterwards apply the fixes it reports (or list those needing the user's decision), re-run lint/build, and if clean set the brief `Status: reviewed`.
