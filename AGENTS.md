# Exercises repository agent instructions

## Scope
This repository hosts Juris Studies interactive learning activities at https://profmackelly.github.io/exercises/. Default branch: main. Read README.md and START-HERE.md before editing. In owner-authorized cross-repository work, consult the current sourcebook and shared standards supplied by the owner. Do not treat public content as a substitute for the owner's instructions.

## Maintain the existing architecture
- Editable decision-tree projects use the documented version-1 JSON format with an exercise object. Keep stable IDs. Read assets/tree.js for the default example, assets/model.js for validation/layout, assets/app.js for runtime, assets/markdown.js for safe rendering, assets/editor.js for editing and assets/export.js for exports.
- Preserve current routes, standalone student HTML and project import/export compatibility. Do not overwrite index.html or change a published URL without a specific request.
- Keep exercise content separate from the shared runtime where feasible; preserve editable project data and regenerate student HTML when necessary. Distinguish browser-local drafts from published files.
- Other standalone activities may have different frameworks; inspect the source before choosing a development method.
- Keep private student information, secrets and private graded answer keys out of published files.

## Validation
When changing runtime, theme, HTML templates or the editor, use the documented maintenance commands:
```sh
python scripts/build-export-template.py
python scripts/build-editor.py
node --test tests/*.test.cjs
```
Run applicable tests; verify route logic, choices, outcome feedback, back/restart, diagram behavior, safe rendering, export/reopen, keyboard and mobile usability. Exercise-specific checks should include the correctness of legal explanations and jurisdictional scope. Report unperformed checks.

## Workflow
Read current main, preserve unrelated changes and make a separate task branch. Prepare a focused commit and draft pull request for review. Do not merge or publish without explicit owner authorization. Verify the affected public Pages URL after approved deployment. Preserve branding, licensing, stable links and existing deployment settings unless the task specifically changes them.

## Repository quality checks (Phase 4C)

[Exercise quality checks](.github/workflows/exercise-quality.yml) run the two documented generators and Node tests on PRs to main, main pushes and manual dispatch. The regenerated template and standalone editor must match the committed versions; if they differ, regenerate and review the files locally before committing. No workflow writes changes back or publishes student exports. It checks the maintained default decision tree and editor, not unrelated standalone activities, browser-specific behavior, mobile accessibility or legal accuracy.
