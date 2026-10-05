"""Create one separate editable dashboard through HA's live Lovelace collection.

The collection adapter is internal to HA and guarded; errors never stop telemetry.
Never instantiate a second collection or write raw Lovelace storage files.
"""
from __future__ import annotations

import asyncio
import logging

from .const import DOMAIN
from .dashboard import build_dashboard

_LOGGER = logging.getLogger(__name__)


def choose_dashboard_path(occupied):
    """Choose a free path without taking over an existing panel."""
    base = "heiko-heat-pump"
    path = base
    index = 2
    while occupied(path):
        path = f"{base}-{index}"
        index += 1
    return path


async def async_ensure_dashboard(hass, entry):
    """Create once after entity setup; keep custom edits and intentional deletion."""
    config = {**entry.data, **entry.options}
    if not config.get("auto_dashboard", True) or "lovelace" not in hass.data:
        return False  # No UI configured: manual export remains available.

    try:
        return await _async_create_dashboard(hass, entry)
    except Exception as err:
        _LOGGER.warning("Automatic dashboard adapter unavailable (%s); use dashboard export", type(err).__name__)
        _report_failure(hass, entry)
        return False


def _report_failure(hass, entry):
    from homeassistant.helpers import issue_registry as ir
    ir.async_create_issue(hass, DOMAIN, f"dashboard_{entry.entry_id}", is_fixable=False,
                          is_persistent=True, severity=ir.IssueSeverity.WARNING,
                          translation_key="dashboard_creation_failed")


async def _async_create_dashboard(hass, entry):
    from homeassistant.components import frontend
    from homeassistant.components.lovelace.const import LOVELACE_DATA
    from homeassistant.components.lovelace.dashboard import DashboardsCollection, ConfigNotFound
    from homeassistant.helpers import entity_registry as er, issue_registry as ir
    from homeassistant.helpers.storage import Store

    issue_id = f"dashboard_{entry.entry_id}"
    store = Store(hass, 1, f"{DOMAIN}.dashboard.{entry.entry_id}")
    lock = hass.data.setdefault(f"{DOMAIN}_dashboard_lock", asyncio.Lock())

    def report_failure():
        _report_failure(hass, entry)

    async with lock:
        try:
            record = await store.async_load()
            if record is not None:
                if record.get("status") != "complete":
                    report_failure()
                return record.get("status") == "complete"

            # HA exposes the already-loaded collection via its bound list handler.
            # Sharing that instance preserves concurrent UI changes and HA listeners.
            handler = hass.data.get("websocket_api", {}).get("lovelace/dashboards/list")
            collection = getattr(getattr(handler[0], "__self__", None),
                                 "storage_collection", None) if handler else None
            if not isinstance(collection, DashboardsCollection):
                raise RuntimeError("Lovelace collection adapter unavailable")

            data = hass.data[LOVELACE_DATA]
            path = choose_dashboard_path(lambda path: frontend.async_panel_exists(hass, path)
                                         or path in data.dashboards
                                         or any(item["url_path"] == path for item in collection.async_items()))
            dashboard = build_dashboard(entry.entry_id, er.async_get(hass).entities.values(),
                                        hass.config.language)
            # Persist intent before any Lovelace mutation. Even after a crash, never
            # overwrite an existing dashboard or duplicate an incomplete creation.
            await store.async_save({"status": "attempted", "url_path": path})
            item = await collection.async_create_item({"url_path": path, "title": dashboard["title"],
                                                 "icon": "mdi:heat-pump", "show_in_sidebar": True,
                                                 "require_admin": False})
            registered = data.dashboards.get(path)
            if registered is None or registered.config.get("id") != item["id"]:
                raise RuntimeError("Dashboard registration changed during creation")
            try:
                await registered.async_load(False)
            except ConfigNotFound:
                await registered.async_save(dashboard)
            # If the user already saved content during creation, keep that content.
            await store.async_save({"status": "complete", "url_path": path})
            ir.async_delete_issue(hass, DOMAIN, issue_id)
            return True
        except Exception as err:
            # Do not reveal paths, settings, entity IDs or full exception messages.
            _LOGGER.warning("Automatic dashboard creation failed (%s); use dashboard export",
                            type(err).__name__)
            report_failure()
            return False
