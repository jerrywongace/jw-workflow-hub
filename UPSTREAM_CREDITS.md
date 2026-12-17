# Upstream Attributions & Adaptation Notes

The workflow templates in `jw-workflow-hub` were inspired by structural patterns from open-source Dify and n8n community templates, and then refactored, hardened, and standardized for internal enterprise automation:

- **Dify DSL Schema Reference**: `aircrushin/awesome-dify-workflow` (community Dify DSL YAML structure `version: 0.1.5` / `kind: app`).
- **n8n Workflow JSON Reference**: `ritik-prog/n8n-automation-templates-5000` (MIT License — standard `nodes` / `connections` graph schema).

## Hardening & Refactoring Applied by Jerry Wong (`jerrywongace`)

1. Stripped hardcoded URLs/tokens and replaced them with explicit `${ENV_VAR}` placeholders.
2. Enabled Dify `sensitive_word_avoidance` and `retriever_resource` citation flags where applicable.
3. Added `src/wf_lint.py` to enforce schema completeness, `jw-` naming conventions, and zero-secret checks in CI.
