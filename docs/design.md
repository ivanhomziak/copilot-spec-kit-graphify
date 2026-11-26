# Design and limitations

Official Spec Kit owns core generated artifacts. This starter owns overlay instructions, prompts, docs and optional template additions. Target repository owns source, Graphify and existing governance.

Installation uses a temporary staging directory, preflight collision checks and exclusive file creation. No overwrite; existing global instructions are retained for manual integration. On caught errors, newly created files are removed and new empty directories removed where possible. No Git mutations or upgrades. Clean-tree policy requires committing or safely stashing before repeat runs. Ignored files are checked at planned destinations.

Staging assumes upstream artifacts are relocatable; verify actual CLI in the target. Preview may download dependencies and run upstream code; not a sandbox. Pinned release tag is not an independently verified digest. Not crash-safe or safe against concurrent/untrusted local writers; use a dedicated checkout. Existing installations require compatibility review. Overrides may hide presets; inspect resolution before opting in. No Graphify CLI syntax assumed. No automatic approval, headless dispatch or deployment. Manual-invocation and disabled-event options are requested during fresh init but do not constitute a security boundary. Copilot client support varies. End-to-end pilot required.
