[Deutsch](README.de.md) · [English](README.md) · **Polski**

# HEIKO W600 dla Home Assistant

Moduł W600 pompy ciepła HEIKO przesyła temperatury, stany pracy i ustawienia bezpośrednio do Home Assistant. Panel pokazuje temperaturę zasilania i powrotu oraz pozwala zmienić krzywą grzewczą, jeśli sterownik obsługuje tę funkcję.

Do pracy lokalnej wystarczy Home Assistant w wersji 2026.9.4 lub nowszej i połączenie TCP z modułu W600 do Home Assistant. Aby nadal korzystać z MyHeatPump, włącz przekazywanie danych.

[Instalacja](#szybki-start-i-instalacja) · [Połączenie](#połączenie-z-pompą-ciepła) · [Aktualizacje](#aktualizacje) · [Pomoc](#rozwiązywanie-problemów)

## Panel

Dane symulowane w wersji 0.6.0 na Home Assistant 2026.9.4. Ustawienia są przykładowe.

### Przegląd i sterowanie

![Przegląd i sterowanie](docs/images/pl-overview.png)

<details>
<summary>Ustawienia i ostrzeżenia serwisowe</summary>

![Ustawienia i ostrzeżenia serwisowe](docs/images/pl-settings.png)

</details>

<details>
<summary>Pomiary i diagnostyka</summary>

![Pomiary i diagnostyka](docs/images/pl-measurements.png)

</details>

## Szybki start i instalacja

### Home Assistant od 2026.11 – Marketplace

**HEIKO jest już zainstalowane przez HACS?** Przed aktualizacją Core wykonaj kopię zapasową. [Marketplace przejmuje HACS](https://www.hacs.xyz/docs/marketplace/), w tym własne repozytoria. Zachowaj instalację HEIKO i dotychczasowy wpis w urządzeniach i usługach.

**Nowa instalacja**

1. Jako administrator otwórz **Ustawienia → Marketplace → Dodaj z linku**. Przeczytaj ostrzeżenie i połącz konto GitHub, gdy pojawi się prośba.
2. Wpisz `https://github.com/Zorax24/home-assistant-heiko` i wybierz **Dodaj**. Jeśli pojawi się pytanie o typ, wybierz **Integracja**.
3. Otwórz **HEIKO W600**, zainstaluj integrację i uruchom ponownie Home Assistant.
4. [Skonfiguruj HEIKO W600](https://my.home-assistant.io/redirect/config_flow_start/?domain=heiko_w600) lub otwórz **Ustawienia → Urządzenia i usługi → Dodaj integrację**.

**Home Assistant od 2026.9.4 do 2026.10.x** – W **HACS → ⋮ → Repozytoria niestandardowe** dodaj ten sam adres jako integrację, pobierz HEIKO i kontynuuj od ponownego uruchomienia.

### Ręczna instalacja ZIP

Najpierw utwórz kopię zapasową Home Assistant. Przy aktualizacji zachowaj również poprzedni folder integracji.

1. [Pobierz instalacyjny plik ZIP](https://github.com/Zorax24/home-assistant-heiko/releases/download/v0.7.1/heiko_w600-ha-0.7.1.zip) i rozpakuj go.
2. Skopiuj zawarty w nim folder `custom_components/heiko_w600` do `/config/custom_components/` na urządzeniu z Home Assistant.
3. Uruchom ponownie Home Assistant, a następnie kliknij [Dodaj HEIKO W600](https://my.home-assistant.io/redirect/config_flow_start/?domain=heiko_w600) lub otwórz **Ustawienia → Urządzenia i usługi → Dodaj integrację**.

Plik manifestu powinien znajdować się pod ścieżką `/config/custom_components/heiko_w600/manifest.json`. Niektóre edytory nazywają katalog `/config` jako `/homeassistant`. Użyj instalacyjnego ZIP z wydania, a nie archiwum kodu źródłowego GitHub. Suma kontrolna znajduje się w [wydaniach](https://github.com/Zorax24/home-assistant-heiko/releases).

## Połączenie z pompą ciepła

Wymagania: Home Assistant od wersji 2026.9.4 (testowano z 2026.9.4, 2026.11.0, 2026.12.2), W600 korzystający z referencyjnego protokołu TCP oraz działające połączenie LAN lub VPN. Instalacja ZIP wymaga dostępu do katalogu konfiguracji HA.

1. Podczas konfiguracji integracji pozostaw adres nasłuchiwania `0.0.0.0` i port TCP `8899`, jeżeli port jest wolny. Świadomie wybierz, czy chcesz przekazywać dane do MyHeatPump.
2. W istniejącej konfiguracji klienta TCP modułu W600 ustaw **adres Home Assistant osiągalny z sieci LAN lub VPN modułu** oraz port `8899` albo inny wybrany port. Przed zmianą zapisz poprzedni adres i port docelowy W600.
3. Poczekaj na aktualne pomiary i ustawienia, następnie otwórz automatycznie utworzony panel.

To **W600 nawiązuje połączenie z Home Assistant**. Adres `0.0.0.0` służy do nasłuchiwania i nigdy nie jest adresem docelowym W600. Port interfejsu WWW HA `8123` obsługuje inną usługę. **Nie udostępniaj portu nasłuchiwania w internecie.** Referencyjny adres producenta to `www.myheatpump.com:18899`; można go zmienić w konfiguracji integracji. [Szczegóły sieci, W600, Docker i VPN — po angielsku](docs/network.md).

Elementy sterowania są dostępne dopiero po odebraniu aktualnych, zweryfikowanych ustawień. Samo połączenie TCP nie dowodzi poprawnego odbioru danych.

## Języki

Konfiguracja, opcje, nazwy encji, wartości wyboru, komunikaty, akcje i eksport panelu są dostępne po polsku, niemiecku i angielsku. Home Assistant używa języka systemowego do domyślnych nazw encji. Własne nazwy użytkownika pozostają zachowane. Eksport panelu obsługuje `pl`, `de` i `en`; bez wskazania języka używa języka systemowego HA, a dla innych języków angielskiego. Istniejące panele mają stałe napisy i nie są automatycznie zastępowane. Tłumaczenia korzystają z [oficjalnego mechanizmu Home Assistant](https://developers.home-assistant.io/docs/internationalization/custom_integration/).

## Funkcje i codzienna obsługa

- Temperatura zasilania, powrotu, powietrza zewnętrznego i ciepłej wody oraz stany sprężarki i pomp. Dostępność pomiarów zależy od wyposażenia instalacji.
- **128 nazwanych parametrów**, w tym **125 elementów umożliwiających zapis** i trzy wartości wersji tylko do odczytu. Liczba encji może zależeć od ustawień rejestru i nie jest gwarancją zgodności urządzenia.
- Ustawienia codzienne: włączanie i wyłączanie, tryb pracy, zadana temperatura pomieszczenia i ciepłej wody oraz przesunięcie krzywej grzewczej.
- Widok **Wszystkie ustawienia** obejmuje również parametry serwisowe i ochronne. Mogą wpływać na ochronę przed zamarzaniem, obciążenia elektryczne, dezynfekcję ciepłej wody, zawory, pompy i suszenie jastrychu. Przed zmianą skonsultuj się z wykwalifikowanym serwisantem. Zakres z katalogu nie dowodzi, że każda wartość jest bezpieczna dla Twojej instalacji.
- Akcje żądania pomiarów i ustawień wysyłają zapytania odczytu; nie zmieniają parametrów.
- Zapisy wykonywane są kolejno i wymagają aktualnych ustawień. Żądana wartość jest potwierdzana dopiero przez nową, zgodną ramkę ustawień CMD02. Przekroczenie czasu oznacza **nieznany wynik po stronie urządzenia**: przed ponowieniem sprawdź aktualną wartość.
- Kontrola CRC i identyfikacji, kontrola wieku danych, ograniczona obsługa ramek, ponowne połączenia i diagnostyka ograniczająca ujawnianie danych prywatnych.

Tryby i wartości wyboru pochodzą z katalogu; ich faktyczna dostępność zależy od sterownika. Integracja nie jest termostatem typu `climate` i nie oblicza COP ani sum energii.

Stany pomp i sprężarki to **Włączone/Wyłączone**. **Niedostępne** oznacza brak aktualnego poprawnego odczytu, a nie wyłączenie urządzenia. Przełączniki funkcji i zezwoleń określają możliwość pracy; nie potwierdzają, że pompa lub ogrzewanie właśnie pracują.

## Automatyczny panel

Po skonfigurowaniu integracji na pasku bocznym pojawia się osobny panel **Pompa ciepła** z widokami Przegląd, Wszystkie ustawienia oraz Pomiary i diagnostyka. Pozostaw włączoną opcję **Utwórz panel automatycznie (jednorazowo)** podczas konfiguracji; można ją później wyłączyć w opcjach integracji. Panel używa rzeczywistych, włączonych encji i języka systemowego HA (`pl`, `de` lub `en`; pozostałe języki używają angielskiego). Nie trzeba kopiować YAML.

Panel jest tworzony raz dla danego wpisu integracji, również przy pierwszym uruchomieniu po aktualizacji starszej instalacji do 0.7.0. Istniejące panele nigdy nie są nadpisywane. Jeśli adres jest zajęty, wybierany jest wolny. Nowy panel można normalnie edytować; własne zmiany pozostają po restartach i aktualizacjach. Wyłączenie opcji nie usuwa już utworzonego panelu. Usunięty przez użytkownika panel nie jest automatycznie odtwarzany. Po usunięciu integracji panel również pozostaje i można go usunąć osobno.

Aby utworzyć nową kopię, zmienić język lub zaktualizować stałe etykiety, użyj eksportu poniżej. Niekompletne lub nieudane tworzenie powoduje ostrzeżenie w sekcji Naprawy. Wtedy użyj eksportu: automatyczne ponawianie nie zastępuje treści, które użytkownik mógł już zmienić. Bez Lovelace dostępny pozostaje eksport. Tworzenie panelu nie wysyła poleceń do pompy i nie zmienia ustawień chmury.

## Ręczny eksport panelu

1. Otwórz **Narzędzia deweloperskie → Akcje**; nazwa i położenie tego obszaru mogą zależeć od wersji HA.
2. Wybierz akcję generowania panelu pompy ciepła: `heiko_w600.export_dashboard`.
3. Wybierz język `pl`. W trybie YAML użyj:

   ```yaml
   action: heiko_w600.export_dashboard
   data:
     language: pl
   ```

4. Wykonaj akcję i skopiuj YAML **z wnętrza pola odpowiedzi `yaml`**. Pomiń zewnętrzną linię tego pola i usuń dodatkowe wcięcie dwóch spacji.
5. W **Ustawienia → Panele** utwórz **nowy pusty panel**. Przejdź do edycji, otwórz menu panelu i edytor konfiguracji YAML, wklej zawartość i zapisz.

Eksport korzysta z rzeczywistych encji w Twoim rejestrze, również po zmianie ich identyfikatorów. Pomija wyłączone encje i zachowuje własne nazwy. **Sam nie zapisuje ani nie nadpisuje żadnego panelu.** Tworzy trzy widoki: Przegląd, Wszystkie ustawienia oraz Pomiary i diagnostyka. Krótkie etykiety nie powtarzają stale nazwy urządzenia. Aby zmienić język lub zastosować nowe etykiety po aktualizacji, wykonaj ponowny eksport; istniejące napisy są statyczne.

## Włączanie i wyłączanie przekazywania do MyHeatPump

Przełącznik przekazywania do MyHeatPump jest dostępny w panelu i wśród encji konfiguracyjnych integracji, nawet przed połączeniem W600. Wybrany stan jest zapisywany i pozostaje po restartach oraz zmianach opcji.

- **Włączone:** cały strumień bajtów TCP z W600 trafia do skonfigurowanego serwera producenta. Odpowiedzi i polecenia producenta wracają do urządzenia. Strumień może zawierać identyfikatory urządzenia, pomiary, stany pracy i ustawienia. Polecenia producenta mogą zmieniać pracę pompy. Integracja nie dodaje danych logowania do konta, nie filtruje poszczególnych pól i nie szyfruje referencyjnego transportu TCP.
- **Wyłączone:** integracja zamyka istniejące połączenie z producentem i nie otwiera kolejnego. Poprawne lokalne ramki CMD01/CMD02 otrzymują lokalne potwierdzenia CMD03/CMD04. Zaimplementowano lokalne odczyty, zapytania i zapisy z aktualnym potwierdzeniem odczytem. Funkcje zdalne MyHeatPump przestają otrzymywać ten strumień. Wyłączenie nie usuwa danych zapisanych wcześniej u producenta. Rzeczywiste zachowanie urządzenia w tym trybie nie zostało potwierdzone dla tego wydania.

Zmiana przełącznika sama nie ustawia parametru pompy i zachowuje połączenie W600. Istniejące instalacje zachowują zapisany stan. Gdy stan ze starszej wersji nie istnieje, domyślnie przyjmowane jest **włączenie**, zgodnie z wersją 0.4.0. Zapisany wybór nie jest zmieniany bez wiedzy użytkownika.

## Aktualizacje

Przed aktualizacją wykonaj kopię zapasową Home Assistant, paneli i folderu integracji. Sprawdź [zmiany w automatyzacjach od wersji 0.5.1](CHANGELOG.md).

- **Marketplace** – Otwórz **Ustawienia → Marketplace → Zainstalowane → HEIKO W600** i wybierz **Aktualizuj**.
- **HACS** – Zainstaluj aktualizację HEIKO W600 w HACS.
- **ZIP** – Zastąp cały folder `/config/custom_components/heiko_w600` nową wersją.

Uruchom ponownie Home Assistant. Zachowaj istniejący wpis w sekcji **Urządzenia i usługi**, sprawdź wersję i odczyty na panelu.

Aby wrócić do poprzedniej wersji, przywróć wcześniejszy folder integracji oraz, jeśli potrzeba, panel, a następnie uruchom ponownie HA. Jeśli trzeba także cofnąć zmiany konfiguracji, przywróć kopię zapasową HA.

## Usuwanie integracji

Jeśli W600 korzysta z serwera tej integracji, najpierw przywróć mu działający adres docelowy. Usuń integrację w **Urządzenia i usługi**, usuń folder jej komponentu i uruchom ponownie HA. Usuń odwołania do encji z paneli i automatyzacji. Usunięcie integracji nie cofa parametrów pompy i nie usuwa danych z serwerów producenta.

## Rozwiązywanie problemów

| Objaw | Co sprawdzić |
|---|---|
| Oczekiwanie na pompę | Adres docelowy klienta TCP W600, osiągalność przez LAN/VPN, zgodność portów i reguły zapory. |
| Serwer nasłuchujący nie uruchamia się | Zajęty port, adres nasłuchiwania nieobecny na komputerze HA lub brak uprawnień. Wybierz wolny port i ustaw ten sam w W600. |
| Brak pomiarów / niedostępne | Samo połączenie TCP nie wystarcza. Potrzebne są aktualne, poprawnie adresowane ramki CMD01 i CMD02. Sprawdź wiek danych i liczniki. |
| Chmura niedostępna | Adres serwera i możliwość nawiązania wychodzącego połączenia TCP. Lokalna sesja W600 pozostaje otwarta, ale przy włączonym przekazywaniu lokalne automatyczne potwierdzenia nie zastępują chmury. |
| Zapis niepotwierdzony | Sprawdź aktualne ustawienia. Nie ponawiaj stale zapisu ani nie zakładaj, że wartość w urządzeniu pozostała bez zmian. |
| Brak integracji po skopiowaniu | Dokładna ścieżka folderu, pełna zawartość pakietu i logi HA. Uruchom ponownie HA i odśwież pamięć podręczną przeglądarki. |

## Diagnostyka i zgłoszenia

Podaj wersję HA, wersję integracji i znane informacje o modelu, sterowniku lub oprogramowaniu bez identyfikatorów prywatnego urządzenia. W menu integracji pobierz diagnostykę. Eksport pomija skonfigurowane adresy i porty, identyfikatory konta i urządzenia, surowe ramki oraz rzeczywiste temperatury i wartości ustawień. Zawiera wersję oprogramowania, wiek i liczniki danych oraz stany połączenia i chmury.

Przejrzyj każdy załącznik przed udostępnieniem. Nie publikuj haseł, tokenów, surowego ruchu sieciowego, zrzutów ekranu z prywatnymi danymi ani pełnych numerów seryjnych i adresów MAC.

## Projekt i licencja

[Testy](docs/verification.md) · [Dokumentacja dla programistów](docs/development.md) · [Pochodzenie kodu](THIRD_PARTY_NOTICES.md) · [Licencja MIT](LICENSE)

Niezależny projekt społeczności bez certyfikacji producenta. W pracach nad kodem korzystano z pomocy narzędzi AI.
