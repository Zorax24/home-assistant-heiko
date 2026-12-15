**Deutsch** · [English](README.md) · [Polski](README.pl.md)

# HEIKO W600 für Home Assistant

Das W600-Modul deiner HEIKO-Wärmepumpe sendet Temperaturen, Betriebszustände und Einstellungen direkt an Home Assistant. Im Dashboard siehst du zum Beispiel Vorlauf und Rücklauf und kannst die Heizkurve anpassen, sofern dein Regler das unterstützt.

Für den lokalen Betrieb brauchst du Home Assistant ab 2026.9.4 und eine TCP-Verbindung vom W600 zu Home Assistant. Wenn du die Hersteller-App weiter nutzen möchtest, aktiviere die Weiterleitung an MyHeatPump.

[Installation](#installation) · [Wärmepumpe verbinden](#wärmepumpe-verbinden) · [Updates](#updates) · [Fehlerbehebung](#fehlerbehebung-und-support)

## Dashboard

Die Bilder zeigen simulierte Messwerte und Beispieleinstellungen aus Version 0.6.0 unter Home Assistant 2026.9.4.

### Übersicht und Bedienung

![Übersicht und Bedienung](docs/images/de-overview.png)

<details>
<summary>Einstellungen und Servicehinweise</summary>

![Einstellungen und Servicehinweise](docs/images/de-settings.png)

</details>

<details>
<summary>Messwerte und Diagnose</summary>

![Messwerte und Diagnose](docs/images/de-measurements.png)

</details>

## Installation

### Home Assistant ab 2026.11 – Marketplace

**Schon über HACS installiert?** Vor dem Core-Update ein Backup erstellen. Der [Marketplace übernimmt HACS](https://www.hacs.xyz/docs/marketplace/) einschließlich eigener Repositories. HEIKO installiert lassen und den bestehenden Eintrag unter Geräte & Dienste behalten.

**Neuinstallation**

1. Als Administrator **Einstellungen → Marketplace → Über Link hinzufügen** öffnen. Den Sicherheitshinweis lesen und GitHub auf Aufforderung verbinden.
2. `https://github.com/Zorax24/home-assistant-heiko` eingeben und **Hinzufügen** wählen. Falls nach dem Typ gefragt wird, **Integration** auswählen.
3. **HEIKO W600** öffnen, installieren und Home Assistant neu starten.
4. [HEIKO W600 einrichten](https://my.home-assistant.io/redirect/config_flow_start/?domain=heiko_w600) oder **Einstellungen → Geräte & Dienste → Integration hinzufügen** öffnen.

**Home Assistant 2026.9.4 bis 2026.10.x** – In HACS unter **⋮ → Benutzerdefinierte Repositories** dieselbe URL als Integration hinzufügen, HEIKO herunterladen und mit dem Neustart fortfahren.

### Manuelle ZIP-Installation

Vorher Home Assistant sichern. Bei einem Update zusätzlich den bisherigen Integrationsordner aufbewahren.

1. [Installations-ZIP herunterladen](https://github.com/Zorax24/home-assistant-heiko/releases/download/v0.7.1/heiko_w600-ha-0.7.1.zip) und entpacken.
2. Den enthaltenen Ordner `custom_components/heiko_w600` nach `/config/custom_components/` auf deinem Home-Assistant-Rechner kopieren.
3. Home Assistant neu starten. Dann [HEIKO W600 hinzufügen](https://my.home-assistant.io/redirect/config_flow_start/?domain=heiko_w600) anklicken oder **Einstellungen → Geräte & Dienste → Integration hinzufügen** verwenden.

Danach liegt die Datei unter `/config/custom_components/heiko_w600/manifest.json`. Manche Editoren nennen `/config` stattdessen `/homeassistant`. Das Installations-ZIP verwenden, nicht das GitHub-Quellcode-ZIP. Die Prüfsumme steht unter [Releases](https://github.com/Zorax24/home-assistant-heiko/releases).

## Wärmepumpe verbinden

1. In der Einrichtung `0.0.0.0` und TCP-Port `8899` belassen, sofern der Port frei ist. Bewusst wählen, ob an MyHeatPump weitergeleitet werden soll.
2. Im W600 als Ziel seiner bestehenden TCP-Client-Verbindung die **aus seinem LAN/VPN erreichbare Adresse von Home Assistant** und Port `8899` beziehungsweise den gewählten Port eintragen. Das bisherige W600-Ziel vorher sichern.
3. Auf aktuelle Messwerte und Einstellungen warten und danach das automatisch erstellte Dashboard öffnen.

Der W600 baut die Verbindung auf. `0.0.0.0` ist niemals seine Zieladresse; HA-Webport `8123` gehört zu einem anderen Dienst. **Den Listener nicht ins Internet freigeben.** Das konfigurierbare Hersteller-Referenzziel lautet `www.myheatpump.com:18899`. Bei abweichenden Modul-Einstellungen, Docker/VPN oder fehlenden Daten helfen die [Netzwerk- und W600-Details](docs/network.de.md).

Für die manuelle Installation benötigst du Zugriff auf das Konfigurationsverzeichnis. Die Bedienelemente werden aktiv, sobald der Regler gültige Einstellungen übermittelt.

## Funktionen und tägliche Bedienung

- Temperaturen für Vorlauf, Rücklauf, Außenluft und Warmwasser sowie Betriebszustände von Verdichter und Pumpen. Welche Sensoren Werte liefern, hängt von der Anlage ab.
- **128 benannte Katalogparameter**, davon **125 schreibbare Bedienelemente** und drei nur lesbare Versionswerte. Die Entitätszahl einer Installation kann wegen Registry-Einstellungen abweichen; sie ist keine Kompatibilitätszusage.
- Alltag: Ein/Aus, Betriebsmodus, Raum- und Warmwasser-Sollwerte und Heizkurvenverschiebung. **Alle Einstellungen** enthält zusätzlich Service- und Schutzparameter. Diese beeinflussen unter anderem Frostschutz, elektrische Lasten, Legionellenfunktion, Ventile, Pumpen und Estrichtrocknung. Vor Änderungen eine fachkundige Person hinzuziehen. Referenzgrenzen beweisen nicht, dass ein Wert für dein Gerät sicher ist.
- **Messwerte abfragen / Einstellungen abfragen** senden ausdrücklich Leseanfragen und setzen keine Parameter.
- Schreibvorgänge werden nacheinander ausgeführt und verlangen aktuelle Einstellungen. Erst ein neuer passender CMD02-Einstellungsrahmen bestätigt den angeforderten Wert. Ein Zeitablauf bedeutet **unbekanntes Geräteergebnis**; vor Wiederholung den aktuellen Wert prüfen.
- CRC- und Identitätsprüfung, Überwachung des Datenalters, begrenzte Rahmenverarbeitung, Wiederverbindungen und datensparsame herunterladbare Diagnose.

Betriebsmodi und Auswahltexte stammen aus dem Katalog. Tatsächliche Verfügbarkeit hängt vom Regler ab. Die Integration ist kein `climate`-Raumthermostat und berechnet weder COP noch Energieerträge.

Pumpen und Verdichter zeigen **Ein/Aus**. **Nicht verfügbar** bedeutet, dass kein aktueller gültiger Messwert vorliegt, nicht dass das Gerät aus ist. Funktions- und Freigabeschalter beschreiben die Erlaubnis zum Betrieb; sie belegen keinen laufenden Heizbetrieb und keine laufende Pumpe. Bestehende Dashboard-Texte sind statisch: Nach einem Update erneut exportieren, um die neuen Namen zu übernehmen. Eigene Namen bleiben erhalten.

## Sprachen

Die Integration unterstützt Deutsch, Englisch und Polnisch. Die Systemsprache bestimmt die Standardnamen der Entitäten. Eigene Namen bleiben erhalten. Für ein Dashboard in einer anderen Sprache wähle beim Export `de`, `en` oder `pl`.

## Automatisches Dashboard

Mit der Option **Dashboard automatisch erstellen (einmalig)** erscheint **Wärmepumpe** in der Seitenleiste. Die drei Ansichten **Übersicht**, **Alle Einstellungen** und **Messwerte und Diagnose** verwenden deine aktivierten Entitäten und die Systemsprache von Home Assistant.

Home Assistant legt das Dashboard einmal pro Integrationseintrag an. Ist die Adresse belegt, erhält das neue Dashboard eine freie Adresse. Deine Änderungen bleiben bei Updates und Neustarts erhalten. Auch wenn du die Option abschaltest oder die Integration entfernst, bleibt das Dashboard bestehen.

Wenn du das Dashboard gelöscht hast oder unter **Reparaturen** ein Fehler beim Erstellen erscheint, kannst du über den Export eine neue Kopie anlegen. Der Export funktioniert auch ohne Lovelace.

## Manueller Dashboard-Export

1. **Einstellungen → Werkzeuge → Aktionen** öffnen; ältere HA-Versionen nennen den Bereich Entwicklerwerkzeuge.
2. **Wärmepumpen-Dashboard erzeugen** beziehungsweise `heiko_w600.export_dashboard` auswählen.
3. `de`, `en` oder `pl` wählen. Ohne Angabe wird die HA-Systemsprache verwendet; weitere Sprachen fallen auf Englisch zurück. Im YAML-Modus:

   ```yaml
   action: heiko_w600.export_dashboard
   data:
     language: de
   ```

4. Aktion ausführen. Das YAML **innerhalb des Antwortfeldes `yaml`** kopieren; dessen äußere Zeile und die zusätzliche Einrückung von zwei Leerzeichen weglassen.
5. Unter Einstellungen → Dashboards ein **neues leeres Dashboard** anlegen. Bearbeiten → Dashboard-Menü → Raw-Konfigurationseditor öffnen, YAML einfügen und speichern.

Der Export verwendet deine registrierten Entitäten einschließlich umbenannter IDs. Deaktivierte Entitäten werden ausgelassen und ausdrücklich angepasste Namen erhalten. Er **schreibt oder überschreibt selbst kein Dashboard**. Die drei Ansichten heißen Übersicht, Alle Einstellungen und Messwerte und Diagnose. Kurze Namen ersetzen wiederholte Gerätepräfixe. Für eine andere Export-Sprache erneut erzeugen; bestehende Dashboard-Texte sind statisch. Entitätsübersetzungen folgen den HA-Sprachmechanismen.

## Schalter für die Herstellercloud

**MyHeatPump-Weiterleitung** erscheint im Dashboard und bei den Konfigurationsentitäten der Integration. Der Schalter ist bereits ohne W600-Verbindung verfügbar. Seine Auswahl bleibt über Neustarts und Optionsänderungen erhalten.

- **Ein:** Der vollständige TCP-Datenstrom des W600 wird zum konfigurierten Herstellerziel weitergeleitet; Herstellerantworten und -befehle gehen zurück zum Gerät. Enthalten sein können Protokoll-Gerätekennungen, Messwerte, Betriebszustände und Einstellungen. Herstellerbefehle können die Wärmepumpe verändern. Die Integration fügt keine Konto-Zugangsdaten hinzu und filtert den Rohdatenstrom nicht nach einzelnen Feldern. Sie verschlüsselt den Referenz-TCP-Transport nicht.
- **Aus:** Keine Herstellerverbindung; eine vorhandene Verbindung wird geschlossen. Gültige lokale CMD01-/CMD02-Rahmen erhalten lokale CMD03-/CMD04-Bestätigungen. Lokale Messwerte, Leseanfragen und Schreiben mit aktueller Rücklesebestätigung bleiben implementiert. Die Live-Fernfunktionen von MyHeatPump erhalten diesen Datenstrom nicht mehr; beim Hersteller bereits gespeicherte Daten werden nicht gelöscht. Das tatsächliche Geräteverhalten dieses Modus ist für diese Version noch nicht bestätigt.

Das Umschalten setzt selbst keinen Wärmepumpenparameter und erhält die W600-Verbindung. Bestehende Installationen behalten ihre gespeicherte Auswahl. Fehlt der bisherige Schaltzustand, gilt wie in 0.4.0 **Ein**. Eine konfigurierte Auswahl wird nicht stillschweigend geändert.

## Updates

Erstelle ein Backup und sichere eigene Dashboards sowie den bisherigen Integrationsordner. Prüfe bei älteren Installationen die [Änderungen an Automationen ab 0.5.1](CHANGELOG.md).

- **Marketplace** – Öffne **Einstellungen → Marketplace → Installiert → HEIKO W600** und wähle **Aktualisieren**.
- **HACS** – Öffne HEIKO W600 in HACS und installiere das angebotene Update.
- **ZIP** – Ersetze den Ordner `/config/custom_components/heiko_w600` vollständig durch die neue Version.

Starte Home Assistant neu. Behalte den vorhandenen Eintrag unter **Geräte & Dienste** und prüfe dort die Version. Im Dashboard sollten wieder aktuelle Messwerte erscheinen.

### Wiederherstellen und entfernen

Zur Rückkehr den alten Integrationsordner und bei Bedarf das Dashboard wiederherstellen und HA neu starten. Bei ebenfalls zurückzunehmenden Konfigurationsänderungen das HA-Backup wiederherstellen. Zum Entfernen zuerst ein funktionierendes W600-Ziel wiederherstellen, falls der W600 diesen Listener benötigt. Anschließend Integration unter Geräte & Dienste entfernen, ihren Komponentenordner löschen und HA neu starten. Verweise in Dashboards und Automationen bereinigen. Das Entfernen setzt keine Wärmepumpenparameter zurück und löscht keine Herstellerdaten.

## Fehlerbehebung und Support

| Symptom | Prüfen |
|---|---|
| Warte auf Wärmepumpe | W600-TCP-Ziel, erreichbare LAN-/VPN-Route, gleicher Listener-Port und Firewall-Regeln. |
| Listener startet nicht | Port bereits belegt, Bind-Adresse nicht am HA-Rechner vorhanden oder fehlende Berechtigung. Freien Port verwenden und im W600 entsprechend setzen. |
| Keine Messwerte / nicht verfügbar | Eine TCP-Verbindung genügt nicht: aktuelle, korrekt adressierte und gültige CMD01- und CMD02-Daten sind erforderlich. Datenalter und Zähler prüfen. |
| Herstellercloud nicht erreichbar | Ziel und ausgehende TCP-Verbindung prüfen. Die lokale W600-Sitzung bleibt offen; bei aktiver Weiterleitung ersetzt lokale Auto-Bestätigung jedoch nicht die Cloud. |
| Schreiben nicht bestätigt | Aktuelle Einstellungen prüfen; nicht fortlaufend wiederholen oder unveränderten Gerätewert annehmen. |
| Integration nach Kopieren nicht vorhanden | Exakten Ordnerpfad, Vollständigkeit und HA-Protokoll prüfen. HA neu starten und Browsercache aktualisieren. |

Für Support HA-Version, Integrationsversion und bekannte nicht identifizierende Modell-/Regler-/Firmwareangaben nennen. Im Integrationsmenü **Diagnosedaten herunterladen** verwenden. Diagnose lässt konfigurierte Adressen und Ports, Konto-/Gerätekennungen, Rohrahmen sowie tatsächliche Temperaturen und Parameterwerte weg. Enthalten sind Softwareversion, Datenalter, Feldzahlen und Verbindungs-/Cloud-Flags. Jeden Anhang vor Weitergabe prüfen. Keine Zugangsdaten, Rohmitschnitte, privaten Screenshots oder vollständigen Serien-/MAC-Nummern posten. Siehe [technische Prüfungen](docs/verification.de.md).

## Projekt und Lizenz

[Technische Prüfungen](docs/verification.de.md) · [Entwicklung und Tests](docs/development.md) · [Herkunft des Codes](THIRD_PARTY_NOTICES.md) · [MIT-Lizenz](LICENSE)

Unabhängiges Community-Projekt ohne Herstellerzertifizierung. Bei der Entwicklung kamen KI-Assistenten zum Einsatz.
