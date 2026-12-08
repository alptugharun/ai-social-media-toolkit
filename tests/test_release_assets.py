from __future__ import annotations

import hashlib
import posixpath
import re
import tempfile
import unittest
import zipfile
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_release_assets as bra


class ReleaseAssetTests(unittest.TestCase):
    def build(self, parent: Path) -> Path:
        out = parent / "assets"
        bra.build_release_assets(ROOT, out, "v0.3.0-alpha.1")
        return out

    def test_builder_creates_measureable_release_assets(self):
        with tempfile.TemporaryDirectory() as temp:
            out = self.build(Path(temp))
            names = {p.name for p in out.iterdir()}
            self.assertEqual(
                {
                    "agent-skills-v0.3.0-alpha.1.zip",
                    "creator-context-builder-v0.3.0-alpha.1.zip",
                    "creator-frame-studio-v0.3.0-alpha.1.zip",
                    "ai-social-media-toolkit-plugin-0.6.0.zip",
                    "SHA256SUMS.txt",
                },
                names,
            )

    def test_skills_bundle_contains_every_skill_and_context_references(self):
        with tempfile.TemporaryDirectory() as temp:
            out = self.build(Path(temp))
            with zipfile.ZipFile(out / "agent-skills-v0.3.0-alpha.1.zip") as archive:
                names = set(archive.namelist())
            skill_names = {
                p.name for p in (ROOT / "skills").iterdir()
                if p.is_dir() and (p / "SKILL.md").is_file()
            }
            self.assertEqual(19, len(skill_names))
            for name in skill_names:
                self.assertIn(f"skills/{name}/SKILL.md", names)
            self.assertIn("references/CREATOR-CONTEXT-TEMPLATE.md", names)
            self.assertIn("references/EVIDENCE-POLICY.md", names)
            for required in (
                "skills/LICENSE",
                "LICENSE.md",
                "THIRD-PARTY-NOTICES.md",
                "docs/INSTALLATION.md",
                "docs/AGENT-SKILLS-FROM-ZERO.md",
                "docs/AGENT-SKILLS-FROM-ZERO_TR.md",
                "docs/HOW-TO-USE-EVERYTHING.md",
                "docs/START-FROM-ZERO.md",
                "docs/START-FROM-ZERO_TR.md",
                "examples/CREATOR-CONTEXT-EXAMPLE.md",
            ):
                self.assertIn(required, names)

    def test_extracted_skills_bundle_has_architect_read_first_resources(self):
        """Resolve the architect's direct first-read links using extracted ZIP bytes."""
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            out = self.build(parent)
            extracted = parent / "skills-pack"
            with zipfile.ZipFile(out / "agent-skills-v0.3.0-alpha.1.zip") as archive:
                names = archive.namelist()
                self.assertEqual(len(names), len(set(names)))
                archive.extractall(extracted)

            skill = extracted / "skills/plugin-mcp-architect/SKILL.md"
            section = skill.read_text(encoding="utf-8").split("## Read first\n", 1)[1]
            section = section.split("\n## ", 1)[0]
            links = re.findall(r"\]\(([^)#]+)(?:#[^)]+)?\)", section)
            self.assertEqual(3, len(links))
            expected = {
                "learning/AI-BUILDER-PATH.md",
                "integrations/README.md",
                "prompts/assistants/plugin-mcp-architect.md",
            }
            resolved = set()
            for target in links:
                local = (skill.parent / target).resolve()
                self.assertTrue(local.is_relative_to(extracted.resolve()), target)
                self.assertTrue(local.is_file(), target)
                relative = local.relative_to(extracted.resolve()).as_posix()
                resolved.add(relative)
                self.assertEqual((ROOT / relative).read_bytes(), local.read_bytes(), relative)
            self.assertEqual(expected, resolved)
            for relative in ("skills/LICENSE", "LICENSE.md", "THIRD-PARTY-NOTICES.md"):
                self.assertEqual((ROOT / relative).read_bytes(), (extracted / relative).read_bytes())

    def test_extracted_skill_and_plugin_bundles_preserve_shared_reference_paths(self):
        """Check direct root-relative Markdown references, not all links or host behavior."""
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            out = self.build(parent)
            expected = {
                "references/CREATOR-CONTEXT-TEMPLATE.md",
                "references/EVIDENCE-POLICY.md",
                "references/FOCUS-TRACTION-PLAYBOOK.md",
                "references/GITHUB-GROWTH-PLAYBOOK.md",
                "references/MAPS-AI-OPPORTUNITY-PLAYBOOK.md",
                "references/OPEN-SOURCE-MONETIZATION-PLAYBOOK.md",
                "references/PINTEREST-AUTOMATION-PLAYBOOK.md",
                "references/STRATEGIC-DECISION-FRAMEWORK.md",
            }
            for filename in (
                "agent-skills-v0.3.0-alpha.1.zip",
                "ai-social-media-toolkit-plugin-0.6.0.zip",
            ):
                with self.subTest(bundle=filename):
                    extracted = parent / filename.removesuffix(".zip")
                    with zipfile.ZipFile(out / filename) as archive:
                        names = archive.namelist()
                        self.assertEqual(len(names), len(set(names)))
                        archive.extractall(extracted)
                    found = set()
                    skills = sorted(extracted.glob("skills/*/SKILL.md"))
                    self.assertEqual(19, len(skills))
                    for skill in skills:
                        found.update(re.findall(
                            r"`(references/[A-Za-z0-9._-]+\.md)`",
                            skill.read_text(encoding="utf-8"),
                        ))
                    self.assertTrue(expected.issubset(found))
                    for relative in found | {"LICENSE.md", "skills/LICENSE", "THIRD-PARTY-NOTICES.md"}:
                        self.assertTrue((extracted / relative).is_file(), relative)
                        self.assertEqual((ROOT / relative).read_bytes(),
                                         (extracted / relative).read_bytes(), relative)
                    self.assertNotIn("tools/signal2content_score.py", names)

    def test_context_builder_asset_is_narrow(self):
        with tempfile.TemporaryDirectory() as temp:
            out = self.build(Path(temp))
            with zipfile.ZipFile(out / "creator-context-builder-v0.3.0-alpha.1.zip") as archive:
                names = set(archive.namelist())
            self.assertIn("creator-context-builder/SKILL.md", names)
            self.assertIn("LICENSE", names)
            self.assertFalse(any(name.startswith("creator-ops/") for name in names))

    def test_extracted_context_bundle_first_result_inputs(self):
        """Check local guide paths and original bytes, not host activation."""
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            out = self.build(parent)
            extracted = parent / "context"
            with zipfile.ZipFile(out / "creator-context-builder-v0.3.0-alpha.1.zip") as archive:
                names = archive.namelist()
                self.assertEqual(len(names), len(set(names)))
                archive.extractall(extracted)
            for relative in (
                "references/CREATOR-CONTEXT-TEMPLATE.md",
                "examples/CREATOR-CONTEXT-EXAMPLE.md",
                "LICENSE.md",
                "THIRD-PARTY-NOTICES.md",
            ):
                self.assertEqual((ROOT / relative).read_bytes(), (extracted / relative).read_bytes())
            self.assertEqual((ROOT / "skills/LICENSE").read_bytes(), (extracted / "LICENSE").read_bytes())
            for guide in ("README.md", "README_TR.md"):
                path = extracted / "creator-context-builder" / guide
                text = path.read_text(encoding="utf-8")
                for relative in (
                    "references/CREATOR-CONTEXT-TEMPLATE.md",
                    "examples/CREATOR-CONTEXT-EXAMPLE.md",
                ):
                    self.assertIn(relative, text)
                    self.assertTrue((extracted / relative).is_file())
                for target in re.findall(r"\]\(([^)#]+)(?:#[^)]+)?\)", text):
                    if target.startswith(("https://", "http://", "mailto:")):
                        continue
                    local = (path.parent / target).resolve()
                    self.assertTrue(local.is_relative_to(extracted.resolve()), target)
                    self.assertTrue(local.is_file(), target)
            self.assertFalse(any(name.startswith("creator-ops/") for name in names))

    def test_context_bundle_fails_if_shared_template_missing(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "skills" / "creator-context-builder").mkdir(parents=True)
            (root / "skills" / "creator-context-builder" / "SKILL.md").write_text("synthetic", encoding="utf-8")
            (root / "skills" / "LICENSE").write_text("synthetic license", encoding="utf-8")
            out = root / "context.zip"
            with self.assertRaises(FileNotFoundError):
                bra.build_context_bundle(root, out)
            self.assertFalse(out.exists())

    def test_frame_studio_asset_is_offline_app_without_tests(self):
        with tempfile.TemporaryDirectory() as temp:
            out = self.build(Path(temp))
            with zipfile.ZipFile(out / "creator-frame-studio-v0.3.0-alpha.1.zip") as archive:
                names = set(archive.namelist())
            for required in (
                "creator-frame-studio/index.html",
                "creator-frame-studio/app.js",
                "creator-frame-studio/styles.css",
                "creator-frame-studio/README.md",
            ):
                self.assertIn(required, names)
            self.assertIn("creator-frame-studio/LICENSE", names)
            self.assertFalse(any("/tests/" in name for name in names))

    def test_extracted_frame_studio_has_bilingual_offline_first_result(self):
        """Check the extracted first-use route; browser interaction is manual."""
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            out = self.build(parent)
            filename = "creator-frame-studio-v0.3.0-alpha.1.zip"
            extracted = parent / "frame"
            with zipfile.ZipFile(out / filename) as archive:
                names = archive.namelist()
                self.assertEqual(len(names), len(set(names)))
                archive.extractall(extracted)
            app = extracted / "creator-frame-studio"
            source = ROOT / "tools" / "creator-frame-studio"
            for name in ("index.html", "styles.css", "app.js", "README.md", "README_TR.md"):
                self.assertEqual((source / name).read_bytes(), (app / name).read_bytes(), name)
            self.assertEqual((ROOT / "tools/LICENSE").read_bytes(), (app / "LICENSE").read_bytes())
            html = (app / "index.html").read_text(encoding="utf-8")
            script = (app / "app.js").read_text(encoding="utf-8")
            for marker in ('href="styles.css"', 'src="app.js"', 'id="demoBtn"',
                           'id="exportOne"', 'value="image/png"'):
                self.assertIn(marker, html)
            for marker in ("Load sample project", "Export current image", "Örnek projeyi aç",
                           "Bu görseli dışa aktar", "w:1080,h:1350"):
                self.assertIn(marker, script)
            for guide, labels in (
                ("README.md", ("Load sample project", "Export current image")),
                ("README_TR.md", ("Örnek projeyi aç", "Bu görseli dışa aktar")),
            ):
                text = (app / guide).read_text(encoding="utf-8")
                for marker in ("creator-frame-studio/index.html", "styles.css", "app.js",
                               "1080 × 1350", "PNG", *labels):
                    self.assertIn(marker, text, guide)
            checksum = hashlib.sha256((out / filename).read_bytes()).hexdigest()
            self.assertIn(f"{checksum}  {filename}",
                          (out / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines())

    def test_skills_bundle_readme_local_links_resolve_inside_archive(self):
        with tempfile.TemporaryDirectory() as temp:
            out = self.build(Path(temp))
            with zipfile.ZipFile(out / "agent-skills-v0.3.0-alpha.1.zip") as archive:
                names = set(archive.namelist())
                readme = archive.read("skills/README.md").decode("utf-8")
            local_targets = re.findall(r"\]\((\.\./[^)#]+)(?:#[^)]+)?\)", readme)
            self.assertTrue(local_targets)
            for target in local_targets:
                normalized = posixpath.normpath(posixpath.join("skills", target))
                self.assertFalse(normalized.startswith("../"), target)
                self.assertIn(normalized, names, target)

    def test_extracted_skills_zip_resolves_local_beginner_routes(self):
        """Verify extracted bytes and first-use links, not actual agent-host execution."""
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            out = self.build(parent)
            extracted = parent / "extracted"
            with zipfile.ZipFile(out / "agent-skills-v0.3.0-alpha.1.zip") as archive:
                for name in archive.namelist():
                    parts = posixpath.normpath(name).split("/")
                    self.assertFalse(name.startswith("/") or ".." in parts, name)
                archive.extractall(extracted)

            readme = extracted / "skills" / "README.md"
            manual = extracted / "docs" / "HOW-TO-USE-EVERYTHING.md"
            start_en = extracted / "docs" / "START-FROM-ZERO.md"
            start_tr = extracted / "docs" / "START-FROM-ZERO_TR.md"
            for path in (readme, manual, start_en, start_tr):
                self.assertTrue(path.is_file(), str(path))
                markdown = path.read_text(encoding="utf-8")
                links = re.findall(r"\]\(([^)#]+)(?:#[^)]+)?\)", markdown)
                for target in links:
                    if target.startswith(("https://", "http://", "mailto:")) or "://" in target:
                        continue
                    local = (path.parent / target).resolve()
                    self.assertTrue(local.is_relative_to(extracted.resolve()), target)
                    self.assertTrue(local.is_file(), f"{path.relative_to(extracted)} -> {target}")

            for relative in (
                "skills/creator-context-builder/SKILL.md",
                "skills/LICENSE",
                "LICENSE.md",
                "THIRD-PARTY-NOTICES.md",
            ):
                self.assertEqual((ROOT / relative).read_bytes(), (extracted / relative).read_bytes())

    def test_extracted_installation_runtime_evidence_routes(self):
        """Verify the offline evidence guide and template, not host execution."""
        with tempfile.TemporaryDirectory() as temp:
            parent = Path(temp)
            out = self.build(parent)
            extracted = parent / "runtime-guides"
            with zipfile.ZipFile(out / "agent-skills-v0.3.0-alpha.1.zip") as archive:
                names = archive.namelist()
                self.assertEqual(len(names), len(set(names)))
                archive.extractall(extracted)

            for relative in (
                "docs/INSTALLATION.md",
                "docs/RUNTIME-VERIFICATION.md",
                "docs/RUNTIME-VERIFICATION-TEMPLATE.md",
                "LICENSE.md",
                "THIRD-PARTY-NOTICES.md",
            ):
                path = extracted / relative
                self.assertTrue(path.is_file(), relative)
                self.assertEqual((ROOT / relative).read_bytes(), path.read_bytes(), relative)

            for relative in ("docs/INSTALLATION.md", "docs/RUNTIME-VERIFICATION.md"):
                path = extracted / relative
                for target in re.findall(r"\]\(([^)#]+)(?:#[^)]+)?\)", path.read_text(encoding="utf-8")):
                    if target.startswith(("https://", "http://", "mailto:")):
                        continue
                    local = (path.parent / target).resolve()
                    self.assertTrue(local.is_relative_to(extracted.resolve()), target)
                    self.assertTrue(local.is_file(), f"{relative} -> {target}")

            guide = (extracted / "docs/RUNTIME-VERIFICATION.md").read_text(encoding="utf-8")
            self.assertIn("## Codex: one reproducible test", guide)
            self.assertIn("full source checkout", guide)
            self.assertIn("NOT TESTED", guide)
            for excluded in ("tools/install_skills.py", "tools/signal2content_score.py",
                             "examples/signal2content-opportunities.csv",
                             "packages/ai-workbench-mcp/README.md"):
                self.assertNotIn(excluded, names)

    def test_zip_outputs_are_reproducible(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            first = self.build(base / "one")
            second = self.build(base / "two")
            for name in (
                "agent-skills-v0.3.0-alpha.1.zip",
                "creator-context-builder-v0.3.0-alpha.1.zip",
                "creator-frame-studio-v0.3.0-alpha.1.zip",
                "ai-social-media-toolkit-plugin-0.6.0.zip",
            ):
                a = hashlib.sha256((first / name).read_bytes()).hexdigest()
                b = hashlib.sha256((second / name).read_bytes()).hexdigest()
                self.assertEqual(a, b, name)


if __name__ == "__main__":
    unittest.main()
