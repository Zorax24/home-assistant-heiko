"""Install the working tree with Core's Marketplace archive and manifest code."""

from io import BytesIO
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace
from zipfile import ZipFile

from homeassistant.components.marketplace.repositories.base import (
    RepositoryArchive,
    RepositoryManifest,
)
from homeassistant.components.marketplace.repositories.integration import IntegrationRepository

ROOT = Path(__file__).resolve().parents[1]


def source_archive():
    """Model GitHub's top-level directory, using tracked files with local edits."""
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode()
    data = BytesIO()
    with ZipFile(data, "w") as archive:
        for path in paths.split("\0"):
            if path:
                archive.write(ROOT / path, f"home-assistant-heiko-main/{path}")
    return RepositoryArchive(data.getvalue())


async def install(hass):
    archive = await hass.async_add_executor_job(source_archive)
    manager = SimpleNamespace(hass=hass, core=SimpleNamespace(config_path=hass.config.config_dir))
    repo = IntegrationRepository(manager, "Zorax24/home-assistant-heiko")
    repo.repository_manifest = RepositoryManifest.from_dict(json.loads(archive.read("hacs.json")))
    assert repo.repository_manifest.homeassistant == "2026.9.4"
    assert not repo.repository_manifest.zip_release
    repo.tree = archive.tree
    repo.treefiles = [entry.path for entry in repo.tree]
    assert repo.try_resolve_content()
    remote = repo.content.path.remote
    assert remote == "custom_components/heiko_w600"
    manifest = json.loads(archive.read(f"{remote}/manifest.json"))
    repo._use_integration_manifest(manifest)
    assert repo.data.domain == "heiko_w600" and repo.data.config_flow
    assert repo.data.manifest_name == repo.repository_manifest.name == "HEIKO W600"
    repo.content.path.local = repo.localpath
    await repo._async_extract_archive(archive)
    await repo.async_check_written_content()

    def verify_files():
        local = Path(repo.localpath)
        assert local == Path(hass.config.config_dir) / remote
        for path, member in archive.members.items():
            if path.startswith(remote + "/") and not member.is_dir():
                assert (local / Path(path).relative_to(remote)).read_bytes() == archive.read(path), path

    await hass.async_add_executor_job(verify_files)
