# Kana Dojo v4 – Kana-Trainer mit Pixel-Charakteren

## Projektbeschreibung
Eigenständige Weiterentwicklung des Kana-Trainers (basiert auf `..\index.html`, Stand v3).
Browser-App zum Lernen von Hiragana & Katakana mit Gamification – alles in einer
einzigen Datei `index.html`, kein Build und kein Server nötig.

Das alte Projekt im übergeordneten Ordner bleibt unberührt; diese App nutzt einen
eigenen Spielstand-Speicher (localStorage-Key `kana_dojo_v4`).

## IST-Stand (01.01.2027)
Live unter https://darkorgron.github.io/kana-dojo/, Cache **`kana-dojo-v42`**. Letzte Änderung: Fußzeile im Fortschritt mit Datenschutz, Impressum und Link zu inspired-by-japan.com (01.01.2027).
**Der Verlauf steht in `CHANGELOG.md`** (Berichte, Gründe, Messwerte je Funktion). Nicht komplett lesen, sondern gezielt nach der Überschrift suchen.

## ⏭️ Nächster Schritt
1. **Ronny, 02.01.2027:** die drei Links unten im Fortschritt antippen (v42), Sicherungsdatei einmal wiederherstellen (Voraussetzung für Schritt 5), Symbol freigeben.
2. **Schritt 4** nach Ronnys Freigabe: Branch `schritt-4-symbol` (v43, Tests grün) nach `main` übernehmen und live prüfen.
3. **Schritt 5:** mit Ronny die GitHub-Organisation der iBj anlegen, dann umziehen. Danach weiter bis Schritt 13, jeweils einzeln erklären.
4. Nach dem Launch: Gott-Level, Battle-Modus, Kanji-Ausbau Richtung 500. Gestrichen: Tastatur-Eingabe, neue Effekt-Sprites.

## Was heute gilt (Regeln der App)
**Nicht eigenmächtig ändern:** Schwellenwerte und Spiellogik nur nach Ronnys Entscheidung.
| Thema | Regel | Bericht in CHANGELOG.md |
|---|---|---|
| Inhalt | 617 Einträge in 48 Gruppen: 208 Kana, 256 Wörter, 153 Schilder-Kanji. Auswahl nach Reise-Nutzen | Paket G, Paket H |
| Lernpfad | linear Hiragana → Katakana → Wörter → Kanji, kein Filter | Lernpfad linear |
| Fragen | vier Knöpfe, keine Tastatur. Kana → Romaji, Wort → deutsche Bedeutung, Kanji → Bedeutung oder Lesung (50/50) | Paket G, Paket H |
| Leitner | richtig = eine Box höher, falsch = Box 1, gemeistert = Box 5 | Paket 1 |
| Freischaltung | nächste Gruppe bei ≥ 80 % der letzten 20 Antworten (mind. 10) **oder** wenn weniger als 10 Einträge im Training sind | 80-%-Regel, Zweite Freischalt-Grenze |
| Neue Karte | wird vorgestellt, die erste Frage danach ist eine ungewertete Übungsfrage | Paket B |
| 💡-Karte | zeigt während einer offenen Frage nie das Gefragte, sonst alles | 💡-Karte |
| Box zerstören | bis zu drei Versuche, nur der erste wird gewertet; nach einem Fehler weiter per „Weiter →" | Eigene Tagesziele, Weiter-Button |
| Tagesziele | 10 in Folge · 20 richtige · 30 Fragen, frei ab 1. Im Profimodus sind 10/20/30 die Untergrenze. Tageswechsel 0 Uhr Gerätezeit | Eigene Tagesziele |
| Profimodus (= „Meistermodus") | 3 Herzen je Tag, 7 s (Kana) / 10 s (Wörter), ein Versuch. 0 Herzen sperrt nur diesen Modus | Paket 4 |
| Figuren | Stufen bei 500 / 1.250 / 2.500, Puzzle-Teile bei 1.000 / 2.000 / 3.000 / 4.000 richtigen Antworten **je Figur** (`S.charOk`) | Neue Schwellen, Paket F |
| Perfekter Tag | ≥ 50 gewertete Antworten ohne Fehler, ≥ 8 von 16 Reihen einer Kana-Schrift frei, Auswertung am Folgetag | Paket B |
| Fehlerliste | nur die letzten 5 Kalendertage, ohne Gemeistertes | Fehlerliste |
| Fuji | 10 m je Lerntag (eigenes Ziel „Fragen" erreicht, unabhängig vom Modus), wachsender Rückfall bei Pausen, erreichte Punkte sicher, kein Gipfeldatum, sieben Siegel | Fuji, **zweite** Fassung |
| Startbildschirm | bei jedem Start 4 s, Tippen überspringt, Bild wechselt täglich | Startbildschirm |
| Sicherung | Datei, die der Nutzer selbst ablegt; Hinweis ab 7 Lerntagen alle 30 Tage | Spielstand sichern |
| Abzeichen | 141. Verdiente werden nie aberkannt, IDs nicht umbenennen | Neue Schwellen |

## Technik-Fallen
- **Neue Zustandsfelder immer in `defaultState()`**, additiv. Felder mit Startwert `null` zusätzlich in `leseSicherung()` ergänzen, sonst fehlen sie nach
  dem Wiederherstellen. Bei unverträglichen Änderungen `format` der Sicherung erhöhen.
- **Datum nur über `getToday()`/`dateOffset()`** (Ortszeit, Kalenderrechnung). Nie `toISOString()` oder Millisekunden addieren (Zeitumstellung).
- Leitner-Schlüssel ist `char`. Wer ein Zeichen oder Wort umbenennt, verliert dessen Fortschritt.
- `MIN_IN_LERNUNG` steht hinter der Funktion, `computeUnlocks()` deshalb nicht im IIFE beim Laden aufrufen.
- Das Gerüst der Missions-Kreise nicht bei jedem Aufruf neu bauen, sonst keine Animation.
- Navigationsleiste ist auf schmalen Handys fast voll: neue Tabs nur als Symbol, Breite bei 360 px messen.
- **Neue Zeichen in `index.html`** (Wörter, Kanji, Sonderzeichen): `python3 tools/schriften_bauen.py` laufen lassen, sonst fehlen sie in der Schrift.
  `test_start.py` meldet fehlende Zeichen.
- `sw.js` legt nur die Startseite als `index.html` ab. Weitere Seiten (Datenschutz) sind offline nur da, wenn sie in `CORE` stehen und dort behandelt werden.
- Neue Kanji/Wörter: Einträge an den Datenblock anhängen, ggf. Gruppe in `KANJI_GROUPS`/`GROUP_ORDER`/`masterySets` und `tools/badges_bauen.py` (Tabelle `KG`).
- Neue 💡-Erklärung im Fortschritt-Tab: Eintrag in `INFO_TEXTE` plus Lampe in der Überschrift.
- WebFetch liefert bekannte Adressen aus dem Zwischenspeicher, deshalb `sw.js?v=NN` abfragen.

## 🏪 Play Store (Stand 30.12.2026)
Ausführliche Anleitung zur Kontoanmeldung (auch als Vorlage für Conversion Junkies): Odoo-Karte 817 „Kana App", Notizen vom 29.12.2026.
**Konto: ✅ fertig eingerichtet (30.12.2026).** Organisationskonto der iBj - inspired by Japan GmbH; Identität und Organisation von Google nach
einem Tag bestätigt, Telefonnummer, Händlerstatus und Website bestätigt. „App erstellen" ist freigeschaltet, noch keine App angelegt.
**Domain:** `kana.inspired-by-japan.com` zeigt per CNAME auf GitHub Pages, bei GitHub und in der Search Console bestätigt. Im Repo noch **nicht**
aktiviert. ⚠️ Der Spielstand hängt an der Domain: erst umziehen, wenn Ronnys Sicherung vorliegt.
**Leitlinien (Ronny, 29.12.2026):** kostenlos, keine Einnahmen, möglichst keine Datenerhebung. Das Fernziel „Registrierung über Shopify"
widerspricht dem und ist nach dem Launch neu zu entscheiden (Vorschlag Claude: Rabattcode ohne Anmeldung als Belohnung).
**App-Vorbereitung:** Spielstand-Export/Import ✅ (v40) · Schriften lokal und Netz-Zeitgrenze ✅ (v41) · Datenschutz und Impressum ✅ (v42) · offen: eigenes Maskable-Icon · `assetlinks.json`, Bubblewrap/TWA · Store-Texte und Screenshots.

### Fahrplan bis zur Veröffentlichung (Stand 30.12.2026, für den nächsten Chat)
Ronny veröffentlicht zum ersten Mal eine App: jeden Schritt in einfachen Worten erklären, einzeln durchgehen, nichts voraussetzen.
Anforderungen am 30.12.2026 in der Play-Console-Hilfe nachgeschlagen; Einordnungen von Claude sind markiert.
| # | Schritt | Wer | Fertig, wenn |
|---|---|---|---|
| 1 | ✅ Spielstand-Export/Import (v40). Ronny 01.01.2027: Sichern klappt, Datei liegt in Google Drive. Das Wiederherstellen hat er noch nicht ausdrücklich bestätigt, **vor Schritt 5 kurz testen lassen** | Claude baut, Ronny sichert seinen Stand | Sicherung liegt vor und lässt sich einlesen |
| 2 | ✅ v41, von Ronny am 01.01.2027 im Flugmodus geprüft. Schriften lokal, Netzwerk-Timeout im Service Worker | Claude | kein Aufruf an Google Fonts mehr, Start ohne Netz unter 3 s |
| 3 | ✅ v42. Datenschutz: Shopify-Seite `inspired-by-japan.com/pages/kana-dojo-datenschutz` (Adresse für die Play Console), Impressum: das des Shops. Bei neuen Funktionen, Umzug des Hostings oder Registrierung den Text anpassen. Von ChatGPT und Gemini gegengeprüft, anwaltliche Prüfung offen | Claude entwirft, Ronny gibt frei (ggf. rechtlich prüfen lassen) | öffentliche Adresse erreichbar |
| 4 | 🔶 gebaut auf Branch `schritt-4-symbol`, wartet auf Ronnys Freigabe. Gleiches Zeichen ohne Rahmen, Alternative mit Pinselschrift gezeigt | Claude | Icon wird auf Android nicht beschnitten |
| 5 | Umzug auf `kana.inspired-by-japan.com` (CNAME-Datei, HTTPS) – **erst nach 1**. Dabei in eine GitHub-Organisation **der iBj** im Tarif „Team" wechseln, Repo privat (Ronny will upgraden, wenn der Vertrag passt). Geprüft 01.01.2027: Der Vertrag zur Datenverarbeitung (DPA) gilt für „Team", nicht genannt ist der Gratis-Tarif; GitHub Pages wird weder genannt noch ausgeschlossen. Recherche 01.01.2027: Das BayLDA sieht bei rein statischen Seiten ohne Tracking keine Auftragsverarbeitung (FAQ 19.07.2018), die für uns zuständige sächsische Behörde verlangt bei Hostern in der Regel einen Vertrag. Empfehlung Claude: „Team" nehmen, dann passt es nach beiden Ansichten; die Anfrage beim GitHub-Support entfällt. Beim Anlegen prüfen, dass das „GitHub Customer Agreement" auf die iBj GmbH läuft, Vertrag als PDF ablegen. Nicht die Organisation `conversionjunkies` nehmen: andere Firma, der Vertrag gilt je Rechtsträger. Organisation unter Ronnys Login DarkOrgRon anlegen (kein neuer Benutzer), Claude dort freischalten, Repo **übertragen** statt neu anlegen. DNS über Marcus, in einem Rutsch: neuer TXT-Eintrag (Domain-Bestätigung bei GitHub gilt je Konto, also für die Organisation neu) und CNAME `kana` von `darkorgron.github.io` auf `<organisation>.github.io`. Search Console und Play Console bleiben gültig, die TXT-Einträge von Google nicht löschen. Danach Abschnitt 4 der Datenschutzseite anpassen | Claude, Ronnys Okay | App läuft dort, Ronnys Stand eingelesen |
| 6 | ✅ Paketname `com.inspiredbyjapan.kanadojo` (Ronny, 01.01.2027) | Ronny | erledigt |
| 7 | Android-App bauen: TWA per Bubblewrap, Ziel Android 16 / API 36, Format AAB | Claude | Datei gebaut |
| 8 | App in der Play Console anlegen, Play App Signing akzeptieren | gemeinsam, Bedingungen akzeptiert Ronny | App-Eintrag vorhanden |
| 9 | `assetlinks.json` mit den Fingerabdrücken aus der Play Console (App- und Upload-Schlüssel) | Claude | App startet ohne Browserleiste |
| 10 | Interner Test auf Ronnys Handy | Ronny | Installation über den Play Store klappt |
| 11 | App-Inhalte ausfüllen: Datenschutz-Adresse, Werbung ja/nein, App-Zugriff, Altersfreigabe, Zielgruppe, Datensicherheit | gemeinsam | keine offenen Aufgaben im Dashboard |
| 12 | Store-Eintrag: Name, Kurzbeschreibung (max. 80 Zeichen), Beschreibung, Icon 512×512, Vorstellungsgrafik 1024×500, Screenshots (min. 2, besser 4+ mit 1080×1920) | Claude entwirft, Ronny gibt frei | vollständig |
| 13 | Länder wählen (Vorschlag: DE, AT, CH), zur Prüfung einreichen | Ronny | Google gibt frei |
Hinweise:
- **Kein 12-Tester-Test nötig:** Die Pflicht (12 Tester, 14 Tage) nennt Google nur für neue persönliche Konten, unseres ist ein Organisationskonto.
- **Datenschutz-Adresse ist Pflicht**, auch wenn die App keine Daten erhebt, und muss zusätzlich in der App verlinkt sein.
- **Zielgruppe (Einordnung Claude):** nicht Kinder angeben, sonst greifen die strengeren Regeln für Familien-Apps. Die Pixel-Figuren können Google
  trotzdem nachfragen lassen.
- **Werbung ja/nein (Einordnung Claude):** Startbildschirm mit eigener Marke ist eher keine Anzeige; beim Ausfüllen den Wortlaut prüfen.
- ⚠️ **Signaturschlüssel und Passwort nie ins Repo** (öffentlich!). Ronny legt sie sicher ab, ohne den Upload-Schlüssel sind Updates umständlich.
- Kostenlose Apps lassen sich später nicht auf kostenpflichtig umstellen (passt zur Leitlinie).

**Entschieden (Ronny, 01.01.2027):** Paketname `com.inspiredbyjapan.kanadojo`, nach der Veröffentlichung nicht mehr änderbar. Ronny folgt bei
technischen Fragen zum Store Claudes Empfehlung, weil er es zum ersten Mal macht: Empfehlung nennen und begründen statt offen fragen.

**Shopify statt GitHub (geprüft 01.01.2027):** geht nicht. Shopify nimmt keine HTML-Dateien an, und ein Service Worker (offline üben) lässt sich im Shop nicht
für die App einrichten. Auch Shopify sähe die IP-Adresse.

**Learnings für weitere Apps:** `PLAYSTORE-LEITFADEN.md`, nach jedem Schritt ergänzen (Repo ist öffentlich: keine internen Daten). Dasselbe auf der Odoo-Karte 817.
**Für Schritt 12:** Store-Symbol ist `icon-maskable-512.png`, nicht `icon-512.png` (dessen Rahmen stößt an die runden Ecken). In den Text: „Einmal mit Internet öffnen, danach komplett offline nutzbar."

## Ideen für später

### 💡 Idee für NACH dem Live-Gang: Battle-Modus (Ronny, 20.09.2026)
**Idee:** Zwei Spieler in der Nähe verbinden sich und spielen gleichzeitig; jeder Fehler des Gegners
(falscher Button) gibt der Gegenseite einen Punkt. Sieger ab fester Punktzahl (Ronnys Präferenz)
oder wenn die Herzen weg sind (wie Profimodus).
**Machbarkeit (Claude, 20.09.2026):** **Nicht per Bluetooth** – Web Bluetooth erlaubt nur Browser →
BLE-Zubehör, keine Handy-zu-Handy-Verbindung; iOS hat Web Bluetooth gar nicht. Gilt auch für die
TWA im Play Store. Realistische Wege (Datenmenge minimal, eine Nachricht je Antwort):
1. **Raum-Code + WebRTC** (Favorit): 4-stelliger Code, danach Peer-to-Peer-Datenkanal. Braucht
   erstmals einen kleinen Signaling-Dienst (nur Handschlag, sieht keine Spieldaten) → Datenschutz
   und Wartung bedenken.
2. **QR-Code-Handschlag ohne Server:** Offer/Answer per QR gegenseitig scannen, dann WebRTC
   (auch nur im WLAN). Kein Server, aber zwei Scans.
3. **Hot-Seat an einem Gerät:** abwechselnd am selben Handy, Punkte zählen. Klein, kein Netz –
   sinnvoll als erster Schritt, um den Spielmodus zu testen, bevor Verbindungstechnik gebaut wird.
**Offene Regel:** Fairness bei unterschiedlichem Lernstand – gemeinsamer Pool (nur Gruppen, die
beide freigeschaltet haben) oder jeder sein Stand als Handicap. Aufwand: Weg 3 klein, Weg 1/2
mittel–groß (Verbindung, Abbruch, Ergebnis-Bildschirm, Abzeichen).
**Entscheidungen Ronny (20.09.2026):** **Weg 2 (QR-Handschlag)** ist gesetzt – Absicht: Battle nur,
wenn man wirklich beisammen sitzt (man muss den Bildschirm des anderen scannen); kein Raum-Code, kein
Server, Verbindung lebt nur fuer die Session. **Jeder spielt mit eigenem Spielstand** (eigene
Leitner-Fragen) = natuerliches Handicap, kein gemeinsamer Pool. Technik-Hinweise: gemeinsames WLAN
oder Hotspot noetig (bewusst keine Internet-Vermittlung); SDP fuer den QR eindampfen; Scanner:
BarcodeDetector (Android) + eingebetteter Fallback fuers iPhone. **Offen: Tempo.** Punkte nur aus
Gegner-Fehlern belohnen langsames Antworten -> Claude-Vorschlag: Profimodus-Countdown im Battle Pflicht
(Zeitablauf = Fehler) plus feste Rundenlaenge (z. B. 3 min / 30 Fragen) oder Zielpunktzahl.
**Status:** Idee, bewusst erst nach Play-Store-Launch.

### Gott-Level (nach dem Play-Store-Launch)
Bedingung (mit Kanji): alle Gruppen freigeschaltet + **alle** Einträge (Kana, Wörter, Kanji) in Box 5 +
≥ 99 % richtige in den **letzten 500** Antworten (`recentAcc`, keine Lebenszeit-Quote).
Belohnung: alle vier Charaktere auf Stufe 4, alle 16 Puzzle-Teile, exklusives Abzeichen „Kana-Gott".
**Nicht** die Zeit-Abzeichen (Streak, Lerntage, perfekte Tage) – die bleiben zu verdienen.
Einmal erreicht, dauerhaft (Flag), auch wenn Boxen später wieder fallen.

## Starten
`index.html` doppelklicken – oder im übergeordneten Ordner
`npx http-server -p 4173` und dann `http://localhost:4173/kana-dojo-v4/` öffnen.

## Online-Version & GitHub (seit 07.07.2026)
- **Live-URL:** https://darkorgron.github.io/kana-dojo/
- **GitHub-Repo:** https://github.com/DarkOrgRon/kana-dojo (öffentlich, Account DarkOrgRon)
- Hosting über GitHub Pages (Branch `main`, Root-Verzeichnis)
- **Updates veröffentlichen:** Änderungen in diesem Ordner machen, dann
  `git add -A`, `git commit -m "Beschreibung"`, `git push` – nach 1–2 Minuten ist die Live-Seite aktuell.
  Bei geänderten Dateien (Icons, sw.js-Logik) zusätzlich die `CACHE`-Version in `sw.js` hochzählen.
  Seit der Network-First-Umstellung erscheinen Updates auf dem Handy direkt beim nächsten Öffnen (kein „2× öffnen" mehr nötig).
- **gh CLI:** liegt unter `/c/Program Files/GitHub CLI` (in Bash per `export PATH="$PATH:/c/Program Files/GitHub CLI"` ergänzen). Login besteht (Account DarkOrgRon).
- **Versionierung auf GitHub:** jeder `git commit` ist ein dauerhaft abrufbarer Stand in der Historie (`git log`), einsehbar auch unter https://github.com/DarkOrgRon/kana-dojo/commits/main. Frühere Stände lassen sich jederzeit wiederherstellen. Die lokalen `index_vN_*.html`-Backups sind per `.gitignore` bewusst NICHT im Repo (Git-Historie übernimmt diese Rolle online).

## PWA (installierbare App)
- `manifest.json` – App-Name, Icons, Standalone-Modus (ohne Browserleiste), Hochformat
- `sw.js` – Service Worker, macht die App nach dem ersten Besuch offline nutzbar
- `icon-192.png` / `icon-512.png` – App-Icons (goldenes 道-Zeichen auf dunklem Grund)
- Installation auf Android: Live-URL in Chrome öffnen → Menü ⋮ → „App installieren"
- Backup vor PWA-Umbau: `index_v4_2026-07-07_pre-pwa.html` (lokal, nicht im Repo)

## Konventionen
- **Führende Ablage (Ronny, 13.12.2026):** Alle Regeln, der Stand und die Arbeitsweise der App stehen in **dieser Datei**
  im Repo. Das claude.ai-Projekt „iBj - Kana Trainer App" verweist nur hierher. Weiterer Kontext (Strategie, Kanäle,
  Learnings) kommt aus dem iBj-Second-Brain (iBj-Laufwerk, Ordner „0000 SECOND BRAIN", Drive-ID
  `1dki8gHX1nwHMPmZMuBCqSlbBbG5O2UyX`), nicht aus lokalen Ordnern.
- **Doku:** Diese Datei kurz halten (heute geltende Regeln, Stand, nächster Schritt). Jeder Umsetzungsbericht kommt in die `CHANGELOG.md`, oben.
- **Arbeitsweise:** in einem frischen Klon von `DarkOrgRon/kana-dojo` bauen. Ein Paket nach dem anderen, danach testet Ronny auf dem Handy.
  Änderungen an der App gehen erst nach seiner Freigabe im Chat live.
- **Prüfung vor jedem Push:** `python3 tools/tests/alle.py` muss „ALLES OK" melden, für neue Funktionen einen Test ergänzen, Screenshot zeigen.
  `CACHE` in `sw.js` im selben Commit hochzählen (nur wenn sich die App ändert).
- **Prüfung nach dem Push:** Deployment auf `success` (`gh api repos/DarkOrgRon/kana-dojo/deployments`), danach `sw.js?v=NN` per WebFetch auf die neue
  Cache-Version prüfen. `curl` auf die Live-Seite ist aus der Cloud gesperrt.
- **Backup ist die Git-Historie.** Die lokalen `index_vN_*.html` und der Byte-Vergleich aus den „Verbindlichen Arbeitsregeln" der Pakete A–C sind ersetzt.
  Der lokale Ordner `H:\Meine Ablage\Projekte\kana-trainer\kana-dojo-v4` ist nicht automatisch aktuell: vorher `git pull`. Maßgeblich ist `origin/main`.
- Spielstand-Key nur bei unverträglichen Änderungen an der Datenstruktur hochzählen.
