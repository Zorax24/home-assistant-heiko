"""Real HA Lovelace lifecycle tests with isolated storage and loopback listener.

No frontend server, user login, heat pump, or manufacturer endpoint is used.
"""
from __future__ import annotations
import asyncio
from importlib.metadata import version
import copy
import json
from pathlib import Path
import shutil
import tempfile
import sys
import importlib
from types import MappingProxyType
from unittest.mock import patch

from homeassistant import loader
from homeassistant.core import HomeAssistant
from homeassistant.helpers import frame
from homeassistant.config_entries import ConfigEntry, ConfigEntries
from homeassistant.setup import async_setup_component
from homeassistant.components import frontend, lovelace
from homeassistant.components.lovelace.dashboard import LovelaceStorage
from homeassistant.helpers import area_registry as ar, device_registry as dr, entity_registry as er
from homeassistant.helpers import issue_registry as ir
from homeassistant.helpers.storage import Store

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "heiko_w600"

async def fixture(folder, language="en", enabled=True, entry_id=None, collision=False):
    shutil.copytree(ROOT/"custom_components",Path(folder)/"custom_components",dirs_exist_ok=True,ignore=shutil.ignore_patterns("__pycache__"))
    if "custom_components" in sys.modules:
        sys.modules["custom_components"].__path__=[str(Path(folder)/"custom_components")]
        importlib.invalidate_caches()
    hass=HomeAssistant(folder)
    hass.config.language=language
    hass.config_entries=ConfigEntries(hass,{})
    frame.async_setup(hass)
    loader.async_setup(hass)
    await hass.config_entries.async_initialize()
    await ar.async_load(hass)
    dr.async_setup(hass)
    await dr.async_load(hass)
    await er.async_load(hass)
    assert await lovelace.async_setup(hass,{"lovelace":{"mode":"storage","resource_mode":"storage"}})
    if collision:
        frontend.async_register_built_in_panel(hass,"lovelace",frontend_url_path="heiko-heat-pump",sidebar_title="User dashboard")
    entry=ConfigEntry(data={"listen_host":"127.0.0.1","listen_port":0,"upstream_host":"127.0.0.1","upstream_port":1,"stale_seconds":180,"upstream_enabled":False,"auto_dashboard":enabled},
                      options={},domain=DOMAIN,title="HEIKO W600",unique_id="heiko_w600_single_instance",entry_id=entry_id,
                      version=1,minor_version=1,source="user",discovery_keys=MappingProxyType({}),subentries_data=[])
    assert await async_setup_component(hass,DOMAIN,{})
    if entry_id is None:
        await hass.config_entries.async_add(entry)
    else:
        entry = hass.config_entries.async_get_known_entry(entry_id)
    await hass.async_block_till_done()
    assert hass.data[DOMAIN][entry.entry_id]._server is not None
    return hass,entry


def collection(hass):
    return hass.data["websocket_api"]["lovelace/dashboards/list"][0].__self__.storage_collection


def heiko_paths(hass):
    return [path for path in hass.data["lovelace"].dashboards if path and path.startswith("heiko-")]


async def main():
    for language,title in (("en","Heat pump"),("de","Wärmepumpe"),("pl","Pompa ciepła")):
        with tempfile.TemporaryDirectory(prefix="heiko-dashboard-") as folder:
            hass,entry=await fixture(folder,language,collision=language=="de")
            try:
                from custom_components.heiko_w600.dashboard_install import async_ensure_dashboard
                path="heiko-heat-pump-2" if language=="de" else "heiko-heat-pump"
                dashboard=hass.data["lovelace"].dashboards[path]
                config=await dashboard.async_load(False)
                assert config["title"]==title and len(config["views"])==3
                assert dashboard.config["show_in_sidebar"] is True
                marker=await Store(hass,1,f"{DOMAIN}.dashboard.{entry.entry_id}").async_load()
                assert marker=={"status":"complete","url_path":path}
                config=copy.deepcopy(config)
                config["views"][0]["title"]="User customization"
                await dashboard.async_save(config)
                assert await async_ensure_dashboard(hass,entry)
                assert await dashboard.async_load(False)==config
                assert await hass.config_entries.async_reload(entry.entry_id)
                assert await dashboard.async_load(False)==config
                # The same live collection retains independently created user dashboards.
                item=await collection(hass).async_create_item({"url_path":"user-dashboard","title":"User dashboard","show_in_sidebar":True,"require_admin":False})
                await hass.data["lovelace"].dashboards[item["url_path"]].async_save({"views":[]})
                assert await async_ensure_dashboard(hass,entry)
                assert "user-dashboard" in hass.data["lovelace"].dashboards
                if language=="en":
                    # Cold HA instance reloads dashboard and marker from actual disk stores.
                    saved_id=entry.entry_id
                    await hass.async_stop(force=True)
                    hass,entry=await fixture(folder,language,entry_id=saved_id)
                    dashboard=hass.data["lovelace"].dashboards[path]
                    assert await dashboard.async_load(False)==config
                    assert len(heiko_paths(hass))==1
                await collection(hass).async_delete_item(dashboard.config["id"])
                assert await hass.config_entries.async_reload(entry.entry_id)
                assert path not in hass.data["lovelace"].dashboards
                issue_translations=await __import__('homeassistant.helpers.translation',fromlist=['async_get_translations']).async_get_translations(hass,language,"issues",{DOMAIN})
                assert any("dashboard_creation_failed" in key for key in issue_translations)
            finally:
                await hass.async_stop(force=True)

    with tempfile.TemporaryDirectory(prefix="heiko-dashboard-options-") as folder:
        hass,entry=await fixture(folder,enabled=False)
        try:
            assert not heiko_paths(hass)
            registry=er.async_get(hass)
            sensor=next(e for e in registry.entities.values() if e.unique_id.endswith('_par04'))
            renamed=registry.async_update_entity(sensor.entity_id,new_entity_id='sensor.custom_demo_flow',name='Custom flow')
            disabled=next(e for e in registry.entities.values() if e.unique_id.endswith('_par05'))
            registry.async_update_entity(disabled.entity_id,disabled_by=er.RegistryEntryDisabler.USER)
            hass.config_entries.async_update_entry(entry,options={'auto_dashboard':True})
            assert await hass.config_entries.async_reload(entry.entry_id)
            config=await hass.data['lovelace'].dashboards['heiko-heat-pump'].async_load(False)
            rows=[r for v in config['views'] for c in v['cards'] for r in c.get('entities',[])]
            assert any(r['entity']==renamed.entity_id and r['name']=='Custom flow' for r in rows)
            assert all(r['entity']!=disabled.entity_id for r in rows)
        finally:
            await hass.async_stop(force=True)

    # An unsupported adapter fails safely before changing dashboards.
    with tempfile.TemporaryDirectory(prefix="heiko-dashboard-failure-") as folder:
        hass,entry=await fixture(folder,enabled=False)
        try:
            hass.config_entries.async_update_entry(entry,options={'auto_dashboard':True})
            handler=hass.data['websocket_api']['lovelace/dashboards/list']
            hass.data['websocket_api']['lovelace/dashboards/list']=(lambda:None,None)
            assert not await async_ensure_dashboard(hass,entry)
            assert not heiko_paths(hass)
            assert hass.data[DOMAIN][entry.entry_id]._server is not None
            assert ir.async_get(hass).async_get_issue(DOMAIN,f'dashboard_{entry.entry_id}') is not None
            hass.data['websocket_api']['lovelace/dashboards/list']=handler
            # Creation failed before any mutation: a later normal setup can succeed.
            assert await async_ensure_dashboard(hass,entry)
        finally:
            await hass.async_stop(force=True)

    # Even a user save between dashboard registration and initial content is kept.
    with tempfile.TemporaryDirectory(prefix="heiko-dashboard-concurrent-edit-") as folder:
        hass,entry=await fixture(folder,enabled=False)
        try:
            hass.config_entries.async_update_entry(entry,options={'auto_dashboard':True})
            current=collection(hass)
            create=current.async_create_item
            custom={'title':'User saved during creation','views':[]}
            async def create_and_edit(data):
                item=await create(data)
                await hass.data['lovelace'].dashboards[item['url_path']].async_save(custom)
                return item
            with patch.object(current,'async_create_item',create_and_edit):
                assert await async_ensure_dashboard(hass,entry)
            assert await hass.data['lovelace'].dashboards['heiko-heat-pump'].async_load(False)==custom
        finally:
            await hass.async_stop(force=True)

    # A save failure after registration is recorded; retries never overwrite edits.
    with tempfile.TemporaryDirectory(prefix="heiko-dashboard-save-failure-") as folder:
        hass,entry=await fixture(folder,enabled=False)
        try:
            hass.config_entries.async_update_entry(entry,options={'auto_dashboard':True})
            async def failed_save(*args,**kwargs):raise OSError('synthetic save failure')
            with patch.object(LovelaceStorage,'async_save',failed_save):
                assert not await async_ensure_dashboard(hass,entry)
            assert hass.data[DOMAIN][entry.entry_id]._server is not None
            dashboard=hass.data['lovelace'].dashboards['heiko-heat-pump']
            custom={'title':'Recovered by user','views':[]}
            await dashboard.async_save(custom)
            assert not await async_ensure_dashboard(hass,entry)
            assert await dashboard.async_load(False)==custom
            assert len(heiko_paths(hass))==1
        finally:
            await hass.async_stop(force=True)
    print(json.dumps({'ha_core':version('homeassistant'),'automatic_dashboard':'passed','languages':['en','de','pl'],'collision':'passed','edited_and_deleted':'preserved','cold_restart':'passed','opt_out':'passed','custom_entities':'passed','nonfatal_failures':'passed','hardware_contact':False}))

if __name__=='__main__':asyncio.run(main())
