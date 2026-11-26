# Copilot + Spec Kit + Graphify

Stack-neutral bootstrap for an existing Git project with Jira Markdown stories, Graphify and Copilot. Official Spec Kit core is obtained from pinned release v1.4.5, not forked here.

## Setup

Requires Python 3.11+, Git and uv (`brew install uv` on macOS). Obtain corporate approval for dependencies and AI processing. Use a clean, committed checkout; clone the starter outside it.

```bash
git clone https://github.com/ivanhomziak/copilot-spec-kit-graphify.git
cd copilot-spec-kit-graphify
git -C /path/to/project switch -c chore/spec-kit-setup
python3 install.py --target /path/to/project
python3 install.py --target /path/to/project --apply
```

Preview is default and does not write to the target. For fresh installations it downloads and runs the pinned CLI in a disposable directory. Apply repeats staging and refuses collisions. Existing global Copilot instructions are kept and flagged for manual integration: review `docs/spec-kit/copilot-policy.md` and merge its relevant instructions into your existing file. Existing Spec Kit installations receive only the overlay; no upgrade. No Graphify installation or graph mutation. No Git commits or pushes.

Optional additive template overrides:
```bash
python3 install.py --target /path/to/project --templates
python3 install.py --target /path/to/project --templates --apply
```
Use the same flags for preview and apply. Existing differing overrides block the install. Overrides can hide preset contributions: inspect resolution first on existing installations.

## First run

1. Inspect Git status, diff and new files.
2. Open Copilot in the target. Explicitly attach/read `.github/prompts/spec-kit-repository-audit.prompt.md` and follow it (or use its slash prompt if supported).
3. Review findings and authorize specific configuration-only fixes with `.github/prompts/spec-kit-remediation.prompt.md`.
4. Run `/speckit-constitution` with `docs/spec-kit/constitution-bootstrap.md`; ratify actual project rules. The official placeholder constitution is intentionally retained until this step.
5. Check installed CLI and template resolution:
```bash
cd /path/to/project
uvx --from 'git+https://github.com/github/spec-kit.git@v1.4.5' specify check
uvx --from 'git+https://github.com/github/spec-kit.git@v1.4.5' specify preset resolve spec-template
```
6. Verify Copilot recognizes skills, run baseline tests and a small pilot story using `docs/spec-kit/workflow.md`. Commit approved configuration separately.

Offline installer tests: `python3 -m unittest discover -s tests -v`.

## References
- https://github.com/github/spec-kit
- https://github.github.com/spec-kit/integrations/copilot.html
- https://github.github.com/spec-kit/how-to/customization.html
- https://github.com/github/awesome-copilot
- https://github.com/mnriem/spec-kit-java-brownfield-demo
- https://github.com/mnriem/spec-kit-spring-react-demo

See `docs/design.md` for ownership, risks and limitations. Instructions are not a security boundary. No company-specific rules are assumed. Review official generated files before opening an agent session.
