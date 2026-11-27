"""
OAEM minimal adoption/bootstrap module for Plug-and-Play Slice 1.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any


class OAEMManifestError(ValueError):
    pass


class OAEMBootstrap:
    def __init__(self, project_root: str):
        self.project_root = Path(project_root).resolve()
        self.manifest_path = self.project_root / ".oaem.yaml"

    def load_manifest(self) -> dict[str, Any]:
        if not self.manifest_path.exists():
            raise FileNotFoundError("Manifest file .oaem.yaml not found.")

        content = self.manifest_path.read_text(encoding="utf-8")
        return self._parse_minimal_yaml(content)

    def _parse_minimal_yaml(self, content: str) -> dict[str, str]:
        data: dict[str, str] = {}
        for raw_line in content.splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" not in line:
                raise OAEMManifestError("Manifesto inválido: linha sem chave/valor.")
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if not key or not value:
                raise OAEMManifestError("Manifesto inválido: chave ou valor ausente.")
            data[key] = value
        return data

    def validate_manifest(self, manifest: dict[str, Any]) -> bool:
        required_keys = ["oaem", "mode"]
        for key in required_keys:
            if key not in manifest:
                raise OAEMManifestError(f"Manifesto inválido: chave obrigatória ausente: {key}")

        if manifest["mode"] not in {"toolkit", "method-only"}:
            raise OAEMManifestError("Manifesto inválido: mode deve ser 'toolkit' ou 'method-only'.")

        return True

    def detect_git(self) -> bool:
        return (self.project_root / ".git").exists()

    def detect_existing_instructions(self) -> list[str]:
        known_instruction_files = [
            "AGENTS.md",
            "CLAUDE.md",
            ".github/copilot-instructions.md",
            "README.md",
            "CONTRIBUTING.md",
        ]
        found = []
        for relative_path in known_instruction_files:
            if (self.project_root / relative_path).exists():
                found.append(relative_path)
        return found

    def inspect_project(self) -> dict[str, Any]:
        return {
            "project_root": str(self.project_root),
            "manifest_path": str(self.manifest_path),
            "git_detected": self.detect_git(),
            "existing_instruction_files": self.detect_existing_instructions(),
            "existing_entries": sorted(path.name for path in self.project_root.iterdir()),
        }

    def bootstrap(self) -> dict[str, Any]:
        manifest = self.load_manifest()
        self.validate_manifest(manifest)
        inspection = self.inspect_project()
        return {
            "status": "Pronto",
            "project": str(self.project_root),
            "mode": manifest["mode"],
            "manifest": str(self.manifest_path),
            "oaem": manifest["oaem"],
            "git_detected": inspection["git_detected"],
            "existing_instruction_files": inspection["existing_instruction_files"],
            "modified_files": [],
            "copied_oaem_source": False,
            "copied_skills": False,
            "copied_adapters": False,
        }

    def render_human_report(self) -> str:
        result = self.bootstrap()
        checks = [
            "- manifesto válido",
            f"- instalação OAEM referenciada externamente via contrato {result['oaem']}",
            "- arquivos existentes preservados",
            "- nenhuma sobrescrita necessária",
        ]
        return "\n".join(
            [
                "## OAEM",
                "",
                "Status: Pronto",
                f"Projeto detectado: {result['project']}",
                f"Modo: {result['mode']}",
                "Manifesto: .oaem.yaml",
                "",
                "Verificações:",
                *checks,
                "",
                "O que você precisa fazer:",
                "",
                "Abra seu agente normalmente.",
            ]
        )


if __name__ == "__main__":
    bootstrap = OAEMBootstrap(os.getcwd())
    try:
        print(bootstrap.render_human_report())
    except Exception as exc:
        print(f"Erro: {exc}")
