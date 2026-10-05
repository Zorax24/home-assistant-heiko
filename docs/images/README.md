# Dashboard screenshot provenance

Captured on 5 October 2026 using Chromium and the actual Home Assistant Core 2026.9.4 frontend, with integration 0.6.0 in a separate local demo configuration.

- Each language has an overview, complete settings view, and complete measurements/diagnosis view.
- Dashboards come from `build_dashboard` and the demo instance's actual entity registry. A localized markdown notice is added to mark simulated data.
- The real integration entities display synthetic values seeded in the isolated coordinator. They are illustrative, not commissioning recommendations or hardware-test evidence.
- Both the HTTP server and the integration listener bind to loopback only. Manufacturer forwarding is disabled; no heat pump, production Home Assistant or manufacturer cloud is contacted.
- The screenshot fixture excludes unavailable Windows Assist audio imports from service-description lookup. This affects unrelated voice assistance only; HEIKO code, entity rendering and dashboard definitions are unchanged.
- The captured panel excludes the sidebar, browser address bar, user profile and unrelated host repair notifications. No private identities, network topology or production data are included.
- Screenshots contain no EXIF or textual metadata. Generated authentication/storage files, logs and the local demo configuration are excluded from the repository.

English: `en-*.png`; German: `de-*.png`; Polish: `pl-*.png`. Settings captures show all catalog cards; click the GitHub image to open it at full resolution.
