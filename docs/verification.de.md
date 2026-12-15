**Deutsch** · [English](verification.md)

# Prüfungen und Grenzen für Support

## Implementierung

Der Referenzkatalog enthält 128 eindeutige benannte Indizes, davon 125 schreibbare und drei nur lesbare Versionswerte. Alle bisherigen Definitionen, Grenzen, Typen, Ganzzahlvorgaben, Einheiten und numerischen Protokoll-Auswahlwerte bleiben erhalten. CMD01 dekodiert die Referenznutzlast mit 43 Feldern; nicht jedes Rohfeld hat eine sinnvolle öffentliche Entität. Entitätsanlage wird anhand der tatsächlichen Plattformdefinitionen geprüft und nicht aus früheren Installationsaussagen übernommen.

Ziel ist ausschließlich die Reglerfamilie mit W600-Referenzprotokoll. Ein physischer Test ist für **eine HEIKO Thermal 9 mit W600** dokumentiert; eine umfassende Modell-/Firmware-Kompatibilitätsliste gibt es nicht. Weitere Markennamen im Referenzadapter beweisen keine Kompatibilität. Erfolgreiches Laden, Entitätszahl, Dashboard und simulierte Bestätigungen sind kein physischer Geräte-Abnahmetest.

Lokale CMD01-/CMD02-Bestätigungen, Cloud-Umschaltung, Erhalt der W600-Verbindung, Wiederverbindung, Befehlsserialisierung, CMD05-Schreiben mit anschließendem CMD07 und neuer passender CMD02-Antwort, Datenalter, CRC-Fehler und falsche Geräteidentität werden mit synthetischen Rahmen und Loopback-Servern geprüft. Parametertests betätigen keine Hardware. Ein Zeitablauf nach dem Senden beweist nicht, dass das Gerät den Wert abgelehnt hat.

Deutsch-/Englisch-/Polnisch-Schlüsselgleichheit, vollständige Katalog-Auswahlübersetzungen, angepasste Entitäts-IDs, Ausschluss deaktivierter/fremder Einträge, Paketstruktur/-inhalt, reproduzierbarer Archivbau und Datenschutzprüfungen werden automatisiert geprüft. CI verwendet einen frischen Checkout und getrennt einen Smoke-Test mit echtem HA Core 2026.9.4 / 2026.11.0 / 2026.12.2, nur lokalem Loopback und abgeschalteter Weiterleitung. Unit-Tests verwenden kleine HA-Attrappen. Beide Ebenen ersetzen keine physische Inbetriebnahme. CI-Ergebnisse stehen im Actions-Bereich; [Release-Nachweise](release-evidence.json) nennen abgeschlossene Prüfungen dieser Version.

## Nachweis des echten Hardwaretests

Der dokumentierte Test vom 2. Oktober 2026 nutzte die installierte Integration an einer HEIKO Thermal 9 mit W600. Home Assistant empfing aktuelle Messwerte und Einstellungen. Der Wechsel des Arbeitsmodus von Heizen auf Auto wurde durch die native Schreibbestätigung und frische CMD02-Rücklesung bestätigt. Auch eine Displaybeleuchtungs-Einstellung wurde zurückgestellt und rücklesebestätigt; der abschließende Parametervergleich zeigte nur den beabsichtigten Moduswechsel. Während einer echten Wasserentnahme zeigten die aufgezeichneten Messwerte Änderungen am Anforderungstemperatureingang, an Umwälzpumpe, Durchflusskontakt, aktiver DHW-Funktion, Verdichter und Vorlauftemperatur. Damit sind echte Kommunikation, einzelne erfolgreiche Schreibvorgänge und eine beobachtete Reglerreaktion belegt, über eine reine Socket-Verbindung oder Simulation hinaus.

Der Testexport enthält keine Versionsangabe des installierten Integrationspakets. Er belegt deshalb keinen gesonderten physischen Abnahmetest des veröffentlichten 0.7.0-Archivs. Schreiben des gesamten Katalogs, andere Regler/Firmware, physische Ventilstellung, dauerhaft warmes Trinkwasser, sofortige Zusatzheizung und Betrieb bei abgeschalteter Cloud-Weiterleitung bleiben ungeprüft. Die hydraulische Inbetriebnahme einer Anwendung ist von der Integrationskommunikation getrennt. Private Testexporte und Infrastrukturangaben sind nicht Bestandteil dieses Repositorys.

## Sicherheit und Vertraulichkeit

Exportierte Dashboards kennzeichnen Service-/Schutzgruppen und enthalten eine Warnung. Kataloggrenzen werden vor Schreibbefehlen geprüft. Der Katalog ist eine rekonstruierte Referenz und beweist nicht sämtliche Firmware-Verriegelungen, Einheiten, Abhängigkeiten oder sicheren Inbetriebnahmewerte. Keine neue Service-Sperre wird stillschweigend aktiviert; automatisierte Repository-Tests schreiben nicht an echte Geräte.

Die herunterladbare HA-Diagnose enthält nur freigegebene Metadaten: Softwareversion, Verbindungs-/Frische-/Cloud-Flags, Datenalter, Feldzahlen und unterstützte Konfigurationsbereiche. Konfigurierte Adressen/Ports, Zeitstempel, tatsächliche Parameter-/Messwerte, Rohrahmen, Gerätekennungen und Geheimnisse fehlen. HA-Zustandsattribute können dennoch Betriebsinformationen enthalten. Screenshots, Protokolle und Supportanhänge immer zusätzlich selbst prüfen.

Das bereinigte Repository wurde aus einer Dateiauswahlliste mit neuer Git-Historie erstellt. Persönliche Deployment-Notizen, Netzwerkpläne, Protokolle, Screenshots, Sicherungen und alte Archive sind nicht enthalten. Lokales Gitleaks wird durch eigene Prüfungen auf private Angaben, Pfade und Adressen sowie manuelle Quellcode-/Dokument-/Archivprüfung ergänzt. Kein Scanner beweist das Fehlen aller denkbaren privaten Zeichenfolgen. Auffälligkeiten vertraulich an den Maintainer melden; sensible Angaben nicht in öffentliche Issues aufnehmen.

## Hardwaretest für 0.7.1

Auf einer HEIKO Thermal 9 mit W600 blieben nach manueller Installation und Neustart von Core 2026.12.2 alle 176 Entitäts-IDs erhalten. Wir stellten die Displaybeleuchtung von fünf auf drei Minuten und wieder zurück. Beide Aufträge zeigten zunächst „Warte auf Bestätigung“ und erst nach passender Rücklesung „Bestätigt“. Danach entsprachen alle 128 gemeldeten Parameter wieder den Ausgangswerten. Dieser Test umfasst einen Regler und einen Schreibparameter.

## [Marketplace](https://www.home-assistant.io/integrations/marketplace/#custom-repositories)

Unter Home Assistant Core 2026.12.2 wechselte der Marketplace über die Oberfläche von v0.7.0 auf v0.7.1. Nach dem Neustart stimmten die installierten Dateien mit dem Release überein. Alle 176 Entitäts-IDs und vier Dashboards blieben erhalten. Das W600 lieferte wieder aktuelle Daten.

Die Dateien von 0.7.1 lagen vor dem Update bereits manuell auf dem System. Der Test belegt die Übernahme durch den Marketplace. Den Wechsel vom unveränderten Programmcode der Version 0.7.0 deckt der isolierte Update-Test ab.

Der Wechsel von HEIKO 0.7.0 unter Core 2026.9.4 auf 0.7.1 unter 2026.11.0 und 2026.12.2 behielt den Konfigurationseintrag, alle 176 Entitäts-IDs einschließlich einer Umbenennung und ein bearbeitetes Dashboard. Getestet mit isoliertem HA-Speicher und lokalem Repository-Archiv, ohne HACS-Datenmigration oder Wärmepumpe.

## Automatische Dashboard-Erstellung

Prüfungen mit echtem Home Assistant Core 2026.9.4 verwenden die vorhandene Lovelace-Collection und echte HA-Speicherung. Geprüft sind alle drei Sprachen und Ansichten, Seitenleiste, freie Adressen bei Konflikten, eigene/deaktivierte Entitäten, Abschalten, Reload und vollständiger Neustart, unabhängige Nutzerdashboards, erhaltene Änderungen und bewusstes Löschen. Simulierte Adapter-/Speicherfehler lassen den Listener laufen und erzeugen übersetzte Reparaturhinweise.

Der Adapter greift über den gebundenen Handler `lovelace/dashboards/list` auf die bestehende Collection zu. Das ist eine interne HA-Schnittstelle, keine stabile öffentliche API für Custom Integrations. Änderungen daran werden geprüft; bei fehlender Unterstützung bleibt der Export als sicherer Ersatz. Quellen: [HA-Lovelace-Code](https://github.com/home-assistant/core/blob/2026.9.4/homeassistant/components/lovelace/__init__.py) und [Collection-Code](https://github.com/home-assistant/core/blob/2026.9.4/homeassistant/helpers/collection.py). Die Erstellung erfolgt einmal pro Integrationseintrag und erhält eigene Änderungen sowie bewusstes Löschen. Keine produktive Installation und kein gesonderter physischer Test von 0.7.0 wurden durchgeführt.
