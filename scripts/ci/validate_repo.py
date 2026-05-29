#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote


REQUIRED_FILES = [
    "LICENSE",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "README.md",
    "AGENTS.md",
    ".gitignore",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    "VERSION",
    "CHANGELOG.md",
    "schemas/evidence-record.schema.json",
    "schemas/finding-record.schema.json",
    "schemas/waf-mapping.schema.json",
    "schemas/onboarding-input.schema.json",
    "schemas/governance-evidence.schema.json",
    "docs/evidence-traceability.md",
    "docs/evidence-collection.md",
    "docs/run-replay-and-diff.md",
    "docs/waf-mapping-contract.md",
    "docs/onboarding-wizard.md",
    "docs/onboarding-manual-portal.md",
    "docs/customer-onboarding-checklist.md",
    "docs/identity-safety-controls.md",
    "docs/security-architecture.md",
    "docs/data-flow-diagram.md",
    "docs/governance-model.md",
    "docs/data-retention-and-handling.md",
    "docs/governance-evidence.md",
    "docs/report-provenance.md",
    "scripts/ci/check_traceability_schema_fixtures.py",
    "scripts/ci/check_traceability_integrity.py",
    "scripts/ci/check_onboarding_fixtures.py",
    "scripts/ci/generate_governance_evidence.py",
    "scripts/ci/check_report_provenance_fixture.py",
    "scripts/audit/trace.py",
    "scripts/audit/manifest.py",
    "scripts/audit/common.py",
    "scripts/audit/collect_policy.py",
    "scripts/audit/collect_advisor.py",
    "scripts/audit/collect_resources.py",
    "scripts/audit/run_collection.py",
    "scripts/audit/preflight_azure.py",
    "scripts/audit/replay_run.py",
    "scripts/audit/diff_runs.py",
    "scripts/audit/generate_findings.py",
    "scripts/onboarding/validate_onboarding_input.py",
    "scripts/onboarding/create_readonly_sp.py",
    "scripts/onboarding/verify_readonly_sp.py",
    "scripts/onboarding/verify_manual_setup.py",
    "scripts/onboarding/check_permission_minimums.py",
    "scripts/audit/generate_report_manifest.py",
    "scripts/audit/verify_report_manifest.py",
]

REQUIRED_COMMAND_FILES = [
    ".opencode/commands/prepare.md",
    ".opencode/commands/authenticate.md",
    ".opencode/commands/audit.md",
    ".opencode/commands/plan.md",
    ".opencode/commands/test.md",
    ".opencode/commands/docs-sync.md",
    ".opencode/commands/precommit.md",
    ".opencode/commands/mode-status.md",
    ".opencode/commands/mode-balanced-objective.md",
    ".opencode/commands/cloud-plan.md",
    ".opencode/commands/cloud-verify.md",
    ".opencode/commands/cloud-arch-review.md",
    ".opencode/commands/agent-audit.md",
    ".opencode/commands/repo-bootstrap-check.md",
    ".opencode/commands/decision-log.md",
    ".opencode/commands/onboarding-check.md",
    ".opencode/commands/platform-scorecard.md",
    ".opencode/commands/framework-pack.md",
    ".opencode/commands/governance-evidence.md",
]

REQUIRED_TEMPLATE_FILES = [
    "templates/module/module.json",
    "templates/module/README.md",
    "templates/module/instructions.md",
    "templates/module/checklist.md",
    "templates/module/migration.md",
    "templates/module/pipelines/github-actions/README.md",
    "templates/module/pipelines/azure-devops/README.md",
]

CLOUD_POLICY_REQUIRED_CHECKS = {
    "azure": {
        "terraform-fmt",
        "terraform-validate",
        "security-static-scan",
        "policy-check",
        "pipeline-github-actions",
        "pipeline-azure-devops",
        "well-architected-review",
        "zero-trust-baseline",
        "defense-in-depth",
        "hub-spoke-architecture",
    },
    "aws": {
        "terraform-fmt",
        "terraform-validate",
        "security-static-scan",
        "policy-check",
        "pipeline-github-actions",
        "pipeline-azure-devops",
        "well-architected-review",
        "zero-trust-baseline",
        "defense-in-depth",
    },
}

LOCAL_APP_REQUIRED_CHECKS = {
    "dockerfile-policy-check",
    "compose-policy-check",
    "container-security-baseline",
    "sample-app-smoke",
    "pipeline-github-actions",
    "pipeline-azure-devops",
}


IGNORE_PREFIXES = (
    "http://",
    "https://",
    "mailto:",
    "tel:",
    "#",
    "javascript:",
)


def find_markdown_files(root: Path) -> list[Path]:
    md_files = []
    for path in root.rglob("*.md"):
        parts = set(path.parts)
        if ".git" in parts or "node_modules" in parts:
            continue
        md_files.append(path)
    return md_files


def extract_links(text: str) -> list[str]:
    links = []

    # Inline markdown links: [text](target)
    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
        target = match.group(1).strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1].strip()
        if " " in target:
            target = target.split(" ", 1)[0].strip()
        links.append(target)

    return links


def is_ignored_link(target: str) -> bool:
    if not target:
        return True
    return target.startswith(IGNORE_PREFIXES)


def validate_required_files(root: Path) -> list[str]:
    errors = []
    for rel in REQUIRED_FILES:
        if not (root / rel).exists():
            errors.append(f"Missing required file: {rel}")
    return errors


def validate_required_commands(root: Path) -> list[str]:
    errors = []
    for rel in REQUIRED_COMMAND_FILES:
        if not (root / rel).exists():
            errors.append(f"Missing required command file: {rel}")
    return errors


def validate_required_templates(root: Path) -> list[str]:
    errors = []
    for rel in REQUIRED_TEMPLATE_FILES:
        if not (root / rel).exists():
            errors.append(f"Missing required template file: {rel}")
    return errors


def validate_markdown_links(root: Path) -> list[str]:
    errors = []
    for md_file in find_markdown_files(root):
        text = md_file.read_text(encoding="utf-8", errors="replace")
        for target in extract_links(text):
            if is_ignored_link(target):
                continue

            target = unquote(target)
            target_no_anchor = target.split("#", 1)[0]
            if not target_no_anchor:
                continue

            resolved = (md_file.parent / target_no_anchor).resolve()
            if not resolved.exists():
                rel_md = md_file.relative_to(root)
                errors.append(
                    f"Broken local link in {rel_md}: {target}"
                )
    return errors


def find_module_manifests(root: Path) -> list[Path]:
    manifests = []
    overlays_dir = root / ".opencode" / "overlays"
    if overlays_dir.exists():
        manifests.extend(overlays_dir.glob("*/module.json"))
    template_manifest = root / "templates" / "module" / "module.json"
    if template_manifest.exists():
        manifests.append(template_manifest)
    return manifests


def validate_single_manifest(path: Path) -> list[str]:
    required_keys = {
        "id",
        "version",
        "displayName",
        "namespace",
        "cloud",
        "activation",
        "dependencies",
        "conflicts",
        "governance",
        "exceptions",
    }
    errors = []

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # pragma: no cover
        return [f"Invalid JSON in {path}: {exc}"]

    missing = sorted(required_keys - set(data.keys()))
    if missing:
        errors.append(f"{path}: missing manifest keys: {', '.join(missing)}")
        return errors

    if data.get("governance", {}).get("iac") != "terraform-first":
        errors.append(f"{path}: governance.iac must be 'terraform-first'")

    pipeline_targets = data.get("governance", {}).get("pipelineTargets", [])
    expected_targets = {"github-actions", "azure-devops"}
    if not expected_targets.issubset(set(pipeline_targets)):
        errors.append(
            f"{path}: governance.pipelineTargets must include github-actions and azure-devops"
        )

    activation = data.get("activation", {})
    if "profiles" not in activation:
        errors.append(f"{path}: activation.profiles is required")
    if "defaultTargetRequiredWhenMultiCloud" not in activation:
        errors.append(
            f"{path}: activation.defaultTargetRequiredWhenMultiCloud is required"
        )

    exceptions = data.get("exceptions", {})
    if "allowed" not in exceptions or "rules" not in exceptions:
        errors.append(f"{path}: exceptions.allowed and exceptions.rules are required")
    else:
        for idx, rule in enumerate(exceptions.get("rules", []), start=1):
            for field in ["type", "scope", "rationale", "expiry", "approval"]:
                if field not in rule:
                    errors.append(f"{path}: exceptions.rules[{idx}] missing field '{field}'")

    cloud = data.get("cloud")
    if cloud in CLOUD_POLICY_REQUIRED_CHECKS:
        required_checks = set(data.get("governance", {}).get("requiredChecks", []))
        missing_checks = sorted(CLOUD_POLICY_REQUIRED_CHECKS[cloud] - required_checks)
        if missing_checks:
            errors.append(
                f"{path}: missing cloud policy requiredChecks for {cloud}: {', '.join(missing_checks)}"
            )

        profiles = set(data.get("activation", {}).get("profiles", []))
        expected_profiles = {cloud, "multi-cloud"}
        if not expected_profiles.issubset(profiles):
            errors.append(
                f"{path}: activation.profiles must include {cloud} and multi-cloud"
            )

        if data.get("activation", {}).get("defaultTargetRequiredWhenMultiCloud") is not True:
            errors.append(
                f"{path}: activation.defaultTargetRequiredWhenMultiCloud must be true for cloud modules"
            )

    if data.get("id") == "local-app-platform":
        required_checks = set(data.get("governance", {}).get("requiredChecks", []))
        missing_checks = sorted(LOCAL_APP_REQUIRED_CHECKS - required_checks)
        if missing_checks:
            errors.append(
                f"{path}: missing local-app requiredChecks: {', '.join(missing_checks)}"
            )

    if data.get("id") in set(data.get("dependencies", [])):
        errors.append(f"{path}: dependencies cannot include the module id itself")
    if data.get("id") in set(data.get("conflicts", [])):
        errors.append(f"{path}: conflicts cannot include the module id itself")
    overlap = set(data.get("dependencies", [])) & set(data.get("conflicts", []))
    if overlap:
        errors.append(
            f"{path}: dependencies and conflicts overlap: {', '.join(sorted(overlap))}"
        )

    return errors


def read_command_agent_reference(command_file: Path) -> str | None:
    text = command_file.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"(?m)^agent:\s*([^\s]+)\s*$", text)
    if match:
        return match.group(1).strip()
    return None


def validate_overlay_assets(
    root: Path,
    manifest_path: Path,
    namespace: str,
    command_registry: dict[str, Path],
    agent_registry: dict[str, Path],
) -> list[str]:
    errors = []
    rel_manifest = manifest_path.relative_to(root)
    overlay_dir = manifest_path.parent
    rel_overlay = overlay_dir.relative_to(root)

    commands_dir = overlay_dir / "commands"
    agents_dir = overlay_dir / "agents"
    pipelines_gha = overlay_dir / "pipelines" / "github-actions"
    pipelines_ado = overlay_dir / "pipelines" / "azure-devops"
    readme_file = overlay_dir / "README.md"
    instructions_file = overlay_dir / "instructions.md"

    if not commands_dir.exists() or not any(commands_dir.glob("*.md")):
        errors.append(f"{rel_manifest}: missing commands/*.md in overlay {rel_overlay}")
    if not agents_dir.exists() or not any(agents_dir.glob("*.md")):
        errors.append(f"{rel_manifest}: missing agents/*.md in overlay {rel_overlay}")

    if not pipelines_gha.exists() or not any(pipelines_gha.glob("*.yml")):
        errors.append(
            f"{rel_manifest}: missing pipelines/github-actions/*.yml in overlay {rel_overlay}"
        )
    if not pipelines_ado.exists() or not any(pipelines_ado.glob("*.yml")):
        errors.append(
            f"{rel_manifest}: missing pipelines/azure-devops/*.yml in overlay {rel_overlay}"
        )

    if not readme_file.exists():
        errors.append(f"{rel_manifest}: missing README.md in overlay {rel_overlay}")
    if not instructions_file.exists():
        errors.append(f"{rel_manifest}: missing instructions.md in overlay {rel_overlay}")

    for command_file in commands_dir.glob("*.md"):
        command_id = command_file.stem
        if not command_id.startswith(f"{namespace}-"):
            errors.append(
                f"{command_file.relative_to(root)}: command id '{command_id}' must start with namespace '{namespace}-'"
            )

        if command_id in command_registry and command_registry[command_id] != command_file:
            errors.append(
                f"Command collision: '{command_id}' used by {command_registry[command_id].relative_to(root)} and {command_file.relative_to(root)}"
            )
        command_registry[command_id] = command_file

        agent_ref = read_command_agent_reference(command_file)
        if agent_ref and not agent_ref.startswith(f"{namespace}-"):
            errors.append(
                f"{command_file.relative_to(root)}: agent '{agent_ref}' must start with namespace '{namespace}-'"
            )

    for agent_file in agents_dir.glob("*.md"):
        agent_id = agent_file.stem
        if not agent_id.startswith(f"{namespace}-"):
            errors.append(
                f"{agent_file.relative_to(root)}: agent id '{agent_id}' must start with namespace '{namespace}-'"
            )

        if agent_id in agent_registry and agent_registry[agent_id] != agent_file:
            errors.append(
                f"Agent collision: '{agent_id}' used by {agent_registry[agent_id].relative_to(root)} and {agent_file.relative_to(root)}"
            )
        agent_registry[agent_id] = agent_file

    return errors


def validate_module_manifests(root: Path) -> list[str]:
    manifests = find_module_manifests(root)
    errors = []
    namespaces = {}
    module_ids = {}
    command_registry = {}
    agent_registry = {}

    for manifest_path in manifests:
        rel = manifest_path.relative_to(root)
        for err in validate_single_manifest(manifest_path):
            errors.append(err.replace(str(manifest_path), str(rel)))

        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            continue

        ns = data.get("namespace")
        module_id = data.get("id")
        if ns:
            if ns in namespaces and namespaces[ns] != rel:
                errors.append(
                    f"Namespace collision: '{ns}' used by {namespaces[ns]} and {rel}"
                )
            namespaces[ns] = rel
        if module_id:
            if module_id in module_ids and module_ids[module_id] != rel:
                errors.append(
                    f"Module id collision: '{module_id}' used by {module_ids[module_id]} and {rel}"
                )
            module_ids[module_id] = rel

        # Apply stronger coexistence/collision checks only to real overlay modules,
        # not the template manifest under templates/module.
        if rel.parts[:3] == (".opencode", "overlays", rel.parts[2]):
            if ns:
                errors.extend(
                    validate_overlay_assets(
                        root,
                        manifest_path,
                        ns,
                        command_registry,
                        agent_registry,
                    )
                )

    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    errors = []
    errors.extend(validate_required_files(root))
    errors.extend(validate_required_commands(root))
    errors.extend(validate_required_templates(root))
    errors.extend(validate_markdown_links(root))
    errors.extend(validate_module_manifests(root))

    if errors:
        print("Repository validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
