[Deutsch](README.de.md) · **English** · [Polski](README.pl.md)

# HEIKO W600 for Home Assistant

Connect a HEIKO heat pump to Home Assistant over your local network. The W600 module sends temperatures, operating states and settings directly to Home Assistant. The dashboard shows flow and return temperatures and lets you adjust the heating curve on supported controllers.

Requires Home Assistant 2026.9.4 or later and a TCP connection from the W600 to Home Assistant. Local operation works without a cloud account. Enable forwarding to keep using MyHeatPump.

[Installation](#installation) · [Connect the heat pump](#connect-the-heat-pump) · [Updates](#updates) · [Troubleshooting](#troubleshooting-and-support)

## Dashboard

Simulated readings in version 0.6.0 on Home Assistant 2026.9.4. Settings are examples only.

### Overview and controls

![Overview and controls](docs/images/en-overview.png)

<details>
<summary>Settings and service warnings</summary>

![Settings and service warnings](docs/images/en-settings.png)

</details>

<details>
<summary>Measurements and diagnosis</summary>

![Measurements and diagnosis](docs/images/en-measurements.png)

</details>

## Installation

### Home Assistant 2026.11 and later – Marketplace

**Already installed through HACS?** Back up Home Assistant before updating Core. [Marketplace takes over from HACS](https://www.hacs.xyz/docs/marketplace/), including custom repositories. Leave HEIKO installed and keep its existing entry in Devices & services.

**New installation**

1. As an administrator, open **Settings → Marketplace → Add from link**. Review the warning and connect GitHub when prompted.
2. Enter `https://github.com/Zorax24/home-assistant-heiko` and select **Add**. Choose **Integration** if prompted for a type.
3. Open **HEIKO W600**, install it and restart Home Assistant.
4. [Set up HEIKO W600](https://my.home-assistant.io/redirect/config_flow_start/?domain=heiko_w600) or open **Settings → Devices & services → Add integration**.

**Home Assistant 2026.9.4 through 2026.10.x** – In **HACS → ⋮ → Custom repositories**, add the same URL as an integration, download HEIKO and continue from the restart step.

### Manual ZIP installation

Make a Home Assistant backup first. If updating, keep the previous component folder.

1. [Download the installation ZIP](https://github.com/Zorax24/home-assistant-heiko/releases/download/v0.7.1/heiko_w600-ha-0.7.1.zip) and extract it.
2. Copy its `custom_components/heiko_w600` folder into `/config/custom_components/` on your Home Assistant host.
3. Restart Home Assistant, then click [Add HEIKO W600](https://my.home-assistant.io/redirect/config_flow_start/?domain=heiko_w600) or use **Settings → Devices & services → Add integration**.

The final path is `/config/custom_components/heiko_w600/manifest.json`. Some editors call `/config` `/homeassistant`. Use the installation ZIP, not GitHub's source ZIP. A checksum is available under [Releases](https://github.com/Zorax24/home-assistant-heiko/releases).

## Connect the heat pump

1. In the integration setup, keep the listener defaults `0.0.0.0` and TCP port `8899` if that port is free. Choose deliberately whether to forward to MyHeatPump.
2. Set the W600's existing TCP client destination to your Home Assistant host's **reachable LAN/VPN address** and port `8899` (or your chosen port). Save the previous W600 destination before changing it.
3. Wait for fresh measurements and settings, then open the automatically created dashboard.

The W600 opens the connection. `0.0.0.0` is never its destination; HA's web port `8123` is a different service. **Do not expose the listener to the internet.** The manufacturer reference endpoint is `www.myheatpump.com:18899`, configurable in setup. Check [network and W600 details](docs/network.md) if your module's settings differ, you use Docker/VPN, or no data arrives.

Manual installation requires access to the configuration directory. Controls become available once the controller sends valid, up-to-date settings.

## Features and daily use

- Flow, return, outdoor and hot water temperatures, plus compressor and pump states. Available readings depend on the equipment installed.
- A catalog of **128 named settings**, including **125 writable controls** and three read-only version values. The installed entity count can vary with registry settings; it is not a compatibility guarantee.
- Normal controls: power, operating mode, room and hot-water targets, heating-curve shifts. **All settings** also includes service and protection settings. These can affect frost protection, electrical loads, anti-legionella operation, valves, pumps and screed drying. Ask a qualified technician before changing them. Reference ranges do not prove a value is safe for your device.
- **Request measurements / Request settings** send explicit read requests. They do not set a parameter.
- Writes are serialized and require fresh settings. A requested value is only confirmed after a new matching CMD02 settings frame. A timeout means an **unknown device outcome**; inspect the current value before retrying.
- CRC checks, identity checks, freshness monitoring, bounded frame parsing, reconnect handling and privacy-restricted downloadable diagnostics.

The supported operating modes and the choice labels come from the catalog. Actual availability depends on the controller. This is not a `climate` thermostat integration and does not calculate COP or energy totals.

Pump/compressor status uses **On/Off**. **Unavailable** means there is no fresh valid reading, not that the device is off. Function/enable switches describe permission to operate; they do not prove that heating or a pump is currently running. Existing exported dashboard labels are static; regenerate the export after an update to apply revised names. Explicit custom names are preserved.

## Languages

Setup, entity names and dashboards are available in English, German and Polish. Home Assistant uses the system language for default entity names and keeps custom names. Choose `en`, `de` or `pl` when exporting a dashboard in a different language.

## Automatic dashboard

After you configure the integration, a separate **Heat pump** dashboard appears in the sidebar with Overview, All settings, and Measurements and diagnosis. Keep **Create dashboard automatically (once)** enabled during setup; you can turn it off in the integration options. The dashboard uses your actual enabled entities and Home Assistant's system language (`en`, `de` or `pl`, otherwise English). No YAML copying is needed.

Creation happens once per integration entry, including the first start after upgrading an older installation to 0.7.0. Existing dashboards are never overwritten. A conflicting address gets a new free address. You can edit the new dashboard normally; changes survive restarts and updates. Disabling the option does not delete a dashboard already created. A dashboard you delete is not automatically recreated. Removing the integration also leaves the dashboard for you to remove separately.

If you want a new copy, another language, or updated static labels, use the manual export below. An interrupted or failed creation produces a Repairs warning; use the export rather than expecting automatic retries to replace potentially edited content. Installations without Lovelace use the export only. Dashboard creation sends no heat-pump commands and changes no cloud settings.

## Manual dashboard export

1. Open **Settings → Tools → Actions** (called Developer tools on some HA versions).
2. Select **Generate heat-pump dashboard** / `heiko_w600.export_dashboard`.
3. Choose `en`, `de` or `pl`, or omit the language to use the HA system language (other languages fall back to English). In YAML mode:

   ```yaml
   action: heiko_w600.export_dashboard
   data:
     language: en
   ```

4. Run the action and copy the YAML **inside the `yaml` response field**; omit its wrapper and remove the wrapper's two-space indentation.
5. Create a **new empty dashboard** under Settings → Dashboards. Edit it, open the dashboard menu → Raw configuration editor, paste the YAML and save.

The export reads your own entity registry, including renamed IDs. It skips disabled entities and preserves explicitly customized names. It **never writes or overwrites any dashboard**. The three views are Overview, All settings, and Measurements and diagnosis. Short labels replace repeated device prefixes. For another export language, generate it again; existing dashboard labels are static. Entity translations follow HA's language mechanisms.

## Manufacturer cloud switch

**MyHeatPump forwarding** appears in the dashboard and integration configuration entities. It is available even before the W600 connects, and the chosen state persists across restarts and option changes.

- **On:** relay the full W600 TCP byte stream to the configured manufacturer endpoint, and relay manufacturer responses and commands back to the device. This can include protocol device identifiers, measurements, operating states and settings. Manufacturer-originated commands may change the pump. The integration adds no account credentials and does not filter the raw stream by field. The reference TCP transport is not encrypted by this integration.
- **Off:** close/prevent the manufacturer socket. Valid local CMD01/CMD02 frames get local CMD03/CMD04 acknowledgements. Local readings, read requests and writes with fresh readback remain implemented. MyHeatPump's live remote functions stop receiving this stream; data already held by the manufacturer is not deleted. Physical behavior in this mode remains unverified for this release.

Switching forwarding does not itself set a pump parameter. The W600 socket is preserved. Existing installations keep their saved state; missing legacy state means **on**, matching 0.4.0. Nothing silently changes a configured cloud choice.

## Updates

Back up Home Assistant and keep a copy of your dashboards and component folder. For older installations, review the [automation changes in 0.5.1](CHANGELOG.md).

- **Marketplace** – Open **Settings → Marketplace → Installed → HEIKO W600** and select **Update**.
- **HACS** – Open HEIKO W600 in HACS and install the available update.
- **ZIP** – Replace the entire `/config/custom_components/heiko_w600` folder with the new version.

Restart Home Assistant. Keep the existing entry under **Devices & services**, check its version and look for fresh readings on the dashboard.

### Restore or remove the integration

To roll back, restore the previous component folder (and dashboard if required), restart HA, and restore the HA backup if configuration changes also need reverting. To remove, first restore a working W600 destination if it depended on this listener, remove the integration in Devices & services, then remove its component folder and restart HA. Remove dashboard rows and automations that reference removed entities. Removing this integration does not undo pump parameters or delete manufacturer data.

## Troubleshooting and support

| Symptom | What to check |
|---|---|
| Waiting for heat pump | W600 TCP client destination, reachable local/VPN route, matching listener port and firewall rules. |
| Listener cannot start | Port already used, bind address absent on the HA host, or permission problem. Use a free port and matching W600 setting. |
| No measurements / unavailable | Connection alone is insufficient: fresh, correctly addressed, valid CMD01 and CMD02 data are required. Check data ages and counters. |
| Cloud unavailable | Check configured endpoint and outgoing TCP reachability. The local W600 session stays open, but while forwarding is enabled local auto-ACK is not substituted for the cloud. |
| Write not confirmed | Inspect fresh settings; do not repeatedly retry or assume the device stayed unchanged. |
| Integration absent after copying | Check the exact folder path, full package contents and HA logs; restart HA and refresh the browser cache. |

For support, provide HA version, integration version, non-identifying model/controller/firmware details if known, and **Download diagnostics** from the integration menu. Diagnostics omit configured hosts, ports, account/device IDs, raw frames and actual temperatures/settings; they include software version, freshness ages/counts and connection/cloud flags. Review every attachment before sharing. Do not post credentials, raw traffic, screenshots with private details, or full serial/MAC addresses. See [technical details and verification](docs/verification.md).

## Project and license

[Verification](docs/verification.md) · [Development and testing](docs/development.md) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [MIT license](LICENSE)

Independent community project without manufacturer certification. Developed with assistance from AI coding tools.
