# Kana Dojo v4 – Kana-Trainer mit Pixel-Charakteren

## Projektbeschreibung
Eigenständige Weiterentwicklung des Kana-Trainers (basiert auf `..\index.html`, Stand v3).
Browser-App zum Lernen von Hiragana & Katakana mit Gamification – alles in einer
einzigen Datei `index.html`, kein Build und kein Server nötig.

Das alte Projekt im übergeordneten Ordner bleibt unberührt; diese App nutzt einen
eigenen Spielstand-Speicher (localStorage-Key `kana_dojo_v4`).

## IST-Stand (31.12.2026, aktuellste Version live)
Alle Änderungen sind auf GitHub gepusht und live unter https://darkorgron.github.io/kana-dojo/.
Aktueller Service-Worker-Cache: `kana-dojo-v40`. Letzte Funktionsänderung: Spielstand sichern und wiederherstellen (31.12.2026).
Seit 05.12.2026 öffnet die nächste Gruppe auch dann, wenn **weniger als 10 freigeschaltete Einträge noch nicht in Box 5** sind
(Abschnitt „✅ Zweite Freischalt-Grenze").
Seit 20.09.2026 zeigt die Zeile über dem Quiz eine **Fortschritts-Pille** (Balken über alle 617 Einträge,
Tipp dreht sie um und zeigt drei Zahlen) neben dem Profi-Schalter (Abschnitt „✅ Gesamt-Fortschrittsbalken").
Seit 18.09.2026 gibt es **keinen Hiragana/Katakana-Filter mehr** – der Lernpfad ist linear
Hiragana → Katakana → Wörter → Kanji (Abschnitt „✅ Lernpfad linear").
Neu seit 15.09.2026: Tab 🧩 Puzzle-Bild (F), 256 Kana-Wörter mit **deutscher Bedeutung** in 9 Gruppen (G)
und **153 Schilder-Kanji-Wörter in 7 Gruppen mit zwei Fragetypen** (H). Deployed sind die Ausbau-Pakete 1–5
(08.08.2026), die Pakete A–E (21.08.2026) sowie F, G und H (15.09.2026). Badge-Gesamtzahl: **141**.
Dateigröße `index.html`: ca. 345 KB (Stand 29.12.2026) (davon ~155 KB Sprite-Raster, ~40 KB Wort-/Kanji-Daten).

## ⏭️ WO WEITERMACHEN (Stand 30.12.2026)
Ronny hat die App drei Wochen getestet: **„für das Erlernen der Kana sehr gut"**. Am 15.09.2026
wurden die nächsten Schritte entschieden (Abschnitt „📋 Ausbauplan Herbst 2026" unten) und
**Pakete F, G und H am 15.09. umgesetzt**, am 18.09.2026 nach Ronnys Test („macht wirklich viel Spaß,
fühlt sich sehr rund an") der **Lernpfad linear** gemacht (Cache `kana-dojo-v24`).

Am 20.09.2026 kam auf Ronnys Idee der **Gesamt-Fortschrittsbalken** in die frei gewordene Zeile
(Cache `kana-dojo-v25`).

Am 24.09.2026 (Ronnys Testreihe 2–3-Zeichen-Wörter): die **💡-Karte verrät während einer offenen
Frage nicht mehr die Lösung** (Cache `kana-dojo-v27`, Abschnitt „✅ 💡-Karte").

Am 16.10.2026: **Nach einer falschen Antwort hält die App an**, bis „Weiter →" getippt wird
(Cache `kana-dojo-v28`, Abschnitt „✅ Weiter-Button nach Fehler").

Am 24.10.2026: **Neue Schwellen** für Charakterstufen (500 / 1.250 / 2.500) und Puzzle-Teile
(1.000 / 2.000 / 3.000 / 4.000), Cache `kana-dojo-v29`, Abschnitt „✅ Neue Schwellen".

Am 05.12.2026: **Zweite Freischalt-Grenze** (< 10 Einträge im Training → nächste Gruppe öffnet), Cache `kana-dojo-v30`.

Am 13.12.2026 (Ronnys Befund: 7 Tage keine neuen Begriffe, 4. Geisha-Puzzle-Teil fehlte):
**80-%-Regel auf die letzten 20 Antworten je Gruppe**, Leitner-Übersicht über **alle** freigeschalteten Einträge mit
„Im Training" und „Freigeschaltet: x von 48 Gruppen", **richtige Antworten je Figur** in Charakterauswahl und Puzzle-Tab
(Cache `kana-dojo-v31`); danach **💡-Erklärungen** im Fortschritt-Tab als Overlay (Cache `kana-dojo-v32`).

Am 28.12.2026 (Ronnys Ideen): **Fehlerliste zum Nachlesen** und **Tagesmissionen als drei Kreise** (Cache `kana-dojo-v34`,
Abschnitt „✅ Fehlerliste und Missions-Kreise").

Am 29.12.2026 (Ronnys Idee): **Startbildschirm mit Marke** (Cache `kana-dojo-v35`, Abschnitt „✅ Startbildschirm mit Marke").

**Play Store wieder aufgenommen (Ronny, 29.12.2026;** war seit 05.12.2026 zurückgestellt**):** Stand im Abschnitt „🏪 Play Store" unten.

Am 30.12.2026 (Ronnys Feedback): Startbildschirm **bei jedem Start 4 s**, Missions-Kreise mit feinem Rahmen und gedämpftem Grün
(Cache `kana-dojo-v36`).

Am 31.12.2026 (Ronnys Ideen vor dem Store): **Tagesziel-Fehler behoben, eigene Tagesziele, Box zerstören** (Cache `kana-dojo-v37`,
Abschnitt „✅ Eigene Tagesziele und Box zerstören").

Ronnys Test zu v37 (31.12.): „fühlt sich wirklich sehr gut an", besonders das mehrfache Raten.
Ebenfalls am 31.12.2026: **Fuji-Aufstieg** (Cache `kana-dojo-v38`, Abschnitt „✅ Fuji-Aufstieg"), auf Ronnys Wunsch vor Export/Import gezogen.

Ronnys Test zu v38: Optik gut, aber „2033 erst den Gipfel erreichen … motiviert mich nicht". Deshalb **10 m je Lerntag, Anmarsch zum Startpunkt,
sieben Gipfelsiegel** (Cache `kana-dojo-v39`).

Ronnys Test zu v39: „Sieht gut aus und macht Spaß auf mehr". Danach **Spielstand-Sicherung** (Cache `kana-dojo-v40`, Abschnitt „✅ Spielstand sichern").

**Nächster Schritt:** Ronny testet Sichern und Wiederherstellen auf dem Handy, dann Schritt 2 des Fahrplans im Abschnitt „🏪 Play Store".
**Freischaltung bestätigt (Ronny, 28.12.2026):** Nach den Änderungen vom 13.12. kommen wieder neue Begriffe dazu, es fühlt sich
nicht mehr monoton an, „als ob man auf der Stelle treten würde". Schwellen so lassen. Die Kanji-Gruppen hängen hinter den Wortgruppen an der Kette
(erste Kanji-Gruppe 数 öffnet nach みちあんない). Paket 6 (Eigenwerbung) ist seit 29.12.2026 als Startbildschirm umgesetzt (passt zum Ziel,
Verkäufe anzustoßen), dann Play Store (TWA), zuletzt Gott-Level.
Kanji-Ausbau in Tranchen (Richtung 500) ist vorbereitet: neue Einträge einfach an den Datenblock
anhängen, ggf. neue Gruppe in `KANJI_GROUPS`/`GROUP_ORDER`/`masterySets`/`badges_bauen.py` (Tabelle `KG`).

Reihenfolge:
1. ~~Paket F – Puzzle-Bild~~ ✅ umgesetzt 15.09.2026
2. ~~Paket G – Kana-Wörter mit Bedeutung~~ ✅ umgesetzt 15.09.2026 (Bericht im Abschnitt „✅ Paket G")
3. ~~Paket H – Schilder-Kanji~~ ✅ umgesetzt 15.09.2026 (Bericht im Abschnitt „✅ Paket H")
4. ~~Paket 6 – iBj-Eigenwerbung~~ ✅ als Startbildschirm umgesetzt 29.12.2026
5. **Play Store als TWA** (bewusst NACH Kanji – Ronnys Entscheidung 15.09.)
6. **Gott-Level** (mit Kanji in der Bedingung)
Gestrichen: ~~Paket 7 Tastatur-Eingabe~~ (15.09.), ~~Effekt-Sprites~~ (15.09.).
Fernziel unverändert: Registrierung/Accounts über Shopify mit Bonuspunkten als Shop-Rabattcodes.

## 🏪 Play Store (Stand 30.12.2026)
Ausführliche Anleitung zur Kontoanmeldung (auch als Vorlage für Conversion Junkies): Odoo-Karte 817 „Kana App", Notizen vom 29.12.2026.
**Konto: ✅ fertig eingerichtet (30.12.2026).** Organisationskonto der iBj - inspired by Japan GmbH; Identität und Organisation von Google nach
einem Tag bestätigt, Telefonnummer, Händlerstatus und Website bestätigt. „App erstellen" ist freigeschaltet, noch keine App angelegt.
**Domain:** `kana.inspired-by-japan.com` zeigt per CNAME auf GitHub Pages, bei GitHub und in der Search Console bestätigt. Im Repo noch **nicht**
aktiviert. ⚠️ Der Spielstand hängt an der Domain: **zuerst Export/Import bauen**, dann umziehen.
**Leitlinien (Ronny, 29.12.2026):** kostenlos, keine Einnahmen, möglichst keine Datenerhebung. Das Fernziel „Registrierung über Shopify"
widerspricht dem und ist nach dem Launch neu zu entscheiden (Vorschlag Claude: Rabattcode ohne Anmeldung als Belohnung).
**App-Vorbereitung (noch nicht begonnen):** Spielstand-Export/Import · Schriften lokal statt Google Fonts · Netzwerk-Timeout im Service Worker
(Ladehänger beim Start) · eigenes Maskable-Icon · Datenschutzseite · `assetlinks.json`, Bubblewrap/TWA · Store-Texte und Screenshots.

### Fahrplan bis zur Veröffentlichung (Stand 30.12.2026, für den nächsten Chat)
Ronny veröffentlicht zum ersten Mal eine App: jeden Schritt in einfachen Worten erklären, einzeln durchgehen, nichts voraussetzen.
Anforderungen am 30.12.2026 in der Play-Console-Hilfe nachgeschlagen; Einordnungen von Claude sind markiert.
| # | Schritt | Wer | Fertig, wenn |
|---|---|---|---|
| 1 | Spielstand-Export/Import (gebaut 31.12.2026, v40; Ronnys Handy-Test offen) | Claude baut, Ronny sichert seinen Stand | Sicherung liegt vor und lässt sich einlesen |
| 2 | Schriften lokal, Netzwerk-Timeout im Service Worker | Claude | kein Aufruf an Google Fonts mehr, Start ohne Netz unter 3 s |
| 3 | Datenschutzseite + Impressum, in der App verlinkt | Claude entwirft, Ronny gibt frei (ggf. rechtlich prüfen lassen) | öffentliche Adresse erreichbar |
| 4 | Maskable-Icon | Claude | Icon wird auf Android nicht beschnitten |
| 5 | Umzug auf `kana.inspired-by-japan.com` (CNAME-Datei, HTTPS) – **erst nach 1** | Claude, Ronnys Okay | App läuft dort, Ronnys Stand eingelesen |
| 6 | Paketname festlegen (endgültig) | Ronny | Okay im Chat |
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

**Offene Entscheidung:** Paketname, Vorschlag `com.inspiredbyjapan.kanadojo` (später nicht mehr änderbar, Ronnys Okay fehlt).

## 📋 Ausbauplan Herbst 2026: Puzzle, Wortschatz, Kanji (Stand 15.09.2026 – NICHT umgesetzt)
Grundlage: Ronnys Testlauf 21.08.–15.09.2026 und seine Entscheidungen vom 15.09.2026.
Umsetzung erst nach Startsignal, paketweise mit Test-Stopp.

### Entscheidungen vom 15.09.2026 (verbindlich)
- **Tastatur-Eingabe (Paket 7) ist gestrichen.** Es bleibt bei der 4-Button-Auswahl – auch für
  Wörter und Kanji. Begründung Ronny: Touch-Bedienung; und Kanji lassen sich ohnehin nicht tippen.
- **Effekt-Sprites (Shuriken/Fächer) bleiben wie sie sind** – nicht weiter verfolgen.
- **Kanji vor dem Store.** Reihenfolge: Puzzle (F) → Kana-Wörter mit Bedeutung (G) →
  Schilder-Kanji (H) → iBj-Eigenwerbung (6) → Play Store → Gott-Level.
- **Gott-Level zurückgestellt**, bis Kanji ausgebaut sind – die Kanji sollen in die Bedingung
  einfließen (sonst verschiebt ein späterer Kanji-Ausbau das Ziel für Nutzer, die es schon haben).
- **Wörter zuerst, Kanji über Wörter** – keine isolierten Kanji mit Lesungslisten. Der Tourist liest
  Wörter (出口), nicht Einzelzeichen; Lesungen sind erst auf Wortebene eindeutig.
- **Bestehende Wörter (128 Stück in 2文字…混合) werden auf Bedeutungs-Abfrage umgestellt:**
  Frage = japanisches Wort, Antwort = **deutsche Bedeutung** (statt bisher Romaji-Lesung).
  Bei Einzel-Kana bleibt die Romaji-Abfrage (Zeichen haben keine Bedeutung).

---

### ✅ Paket F – Puzzle-Bild (umgesetzt 15.09.2026)
Backup vorher `index_v19_2026-09-15_pre-paketF.html`, Cache `kana-dojo-v20`.
**So gebaut wie spezifiziert**, mit zwei Abweichungen beim Bauen:
- **Tab heißt nur „🧩"** (Symbol, mit Tooltip „Puzzle-Bild"). Mit Text „🧩 Bild" wurde die
  Navigationsleiste 402 px breit – auf 375 px wäre der Ton-Button abgeschnitten gewesen.
  Zusätzlich `.nav-btn` Innenabstand 10 → 8 px. Gemessen danach: 367 px, eine Zeile.
- `puzzle.jpg` 900×1599 (Qualität 82, progressiv) = **383 KB**, in `sw.js` zu `CORE`.
**Nachbesserung 15.09. (Ronnys Test):** Hinweistext unter dem Raster war zweizeilig. Gemessen: nur
„Je Charakter ein Teil bei 1.000 · 2.500 · 5.000 · 10.000" (302 px) passt in die 343 px Textbreite;
der Zusatz „… richtigen Antworten – das Gesicht kommt zuletzt" ist weg (Ronny wollte den Gesichts-
Hinweis ohnehin nicht). `white-space:nowrap` als Schutz. Cache `kana-dojo-v21`.
**Wortliste Paket G:** Entwurf zur Freigabe liegt als `WORTLISTE_Paket-G_Entwurf.md` im Projektordner
(128 Bestandswörter bewertet, 80 Lehnwörter + 64 Alltagswörter neu, 4 Entscheidungsfragen).
**Getestet (Browser, 375 px):** Zuordnung deckt 16 Zellen genau einmal (4 je Charakter) ·
Ninja 999 → 0 Teile, 1.000 → 1 Teil (1,0), 9.999 → 3 Teile ohne Gesicht, 10.000 → 4 Teile mit
Gesicht (0,1) · alle vier auf 10.000 → 16 · Toast genau einmal (`puzzleShown`) · Raster 343×609
im Verhältnis 0,563 = Bild, Kacheln ohne Lücken, gesperrte Kacheln `rgb(0,0,0)` · Bild lädt ·
Vollbild 360×640 passt in den Viewport · keine Konsolenfehler.
**Befund 混合 (für Paket G):** Alle 15 Wörter der Gruppe sind **konstruierte** Zusammensetzungen
(さけバー, まちマップ, でんしゃルート, ゆかたパーティー …) – kein Schild, kein Speisekarten-Eintrag, kein
Wörterbuch-Wort. Als Kana-Lese-Übung mit Schriftwechsel sinnvoll, als Vokabel mit deutscher
Bedeutung nicht. **Ronnys Leitlinie (15.09.):** alles weglassen, was auf einer Reise nicht hilft.
Vorschlag: 混合 in Paket G **auflösen** – die Schriftwechsel-Übung übernehmen echte Wörter, die es
wirklich gibt und die Kana mit Kanji kombinieren (東京タワー, 新幹線ホーム, お土産, 駅ビル …);
die kommen mit Paket H ohnehin. Leitner-Boxen der 15 Wörter verfallen dabei (unkritisch).
Ebenfalls zu prüfen: die übrigen 113 Bestandswörter nach demselben Maßstab (Reise-Nutzen);
Kandidaten zum Streichen z. B. reine Übungs-Wörter ohne Alltagsbezug.

### Spezifikation Paket F (Referenz, wie umgesetzt)
**Ziel:** Alle vier Charaktere hochleveln lohnt sich sichtbar. Ein Bild mit allen vier Figuren wird
in 16 gleich großen Teilen freigespielt.
**Quelle:** `sprites-quelle/puzzle-collage.png` (941×1672, 3 MB, KI-generiert, Nutzungsrechte liegen
vor, fiktive Figuren → kein EU-AI-Act-Hinweis nötig laut Ronnys Einordnung vom 21.08.).
**Auslieferung:** `puzzle.jpg`, **900 px breit** (≈ 380 KB, gemessen), im App-Ordner, in `sw.js`
zu `CORE` hinzufügen (offline verfügbar). NICHT als Base64 in die HTML (die hat 265 KB).
**Schwellen (Option B, Ronny):** eigene Schwellen je Charakter auf `S.charOk[ch]`:
`PUZZLE_TIERS=[1000,2500,5000,10000]` – unabhängig von den Charakterstufen (500/2500/10000),
die bleiben unverändert. 2.500 und 10.000 fallen mit Stufenaufstiegen zusammen → gemeinsamer Toast.
**Zellen-Zuordnung** (4×4, Zeile/Spalte 0-basiert; am 15.09. am Bild ausgemessen, Rastervorschau
in der Sitzung geprüft). Regel: das **Gesicht** kommt zuletzt (10.000), die drei anderen Teile
liegen räumlich beim Charakter → „wer den Ninja levelt, sieht den Ninja erscheinen".
| Charakter | 1.000 | 2.500 | 5.000 | **10.000 = Gesicht** |
|---|---|---|---|---|
| Ninja | (1,0) Fuß | (0,0) | (0,2) | **(0,1)** |
| Geisha | (2,1) Kimono | (2,0) | (1,2) Fächer | **(1,1)** |
| Samurai | (3,3) | (2,3) Katana | (0,3) Banner | **(1,3)** |
| Sumo | (3,0) | (3,1) | (3,2) | **(2,2)** |
Alle 16 Zellen genau einmal vergeben (geprüft: je Charakter 4).
**Darstellung (Ronny):** eigener Tab „🧩" in der Navigation. Gesperrte Teile **reines Schwarz,
keine Umrandung, keine Lücken** – das Bild muss am Ende als Ganzes wirken. Freigespielte Teile
zeigen den Bildausschnitt (CSS `background-image` + `background-size:400% 400%` +
`background-position`, 16 Kacheln ohne `gap`). Oben „7 / 16", antippen → Vollbild-Overlay mit
demselben Stand. Bei 16/16 kleine Feier (Partikel + Toast „Bild vollständig!").
**Zustand:** Freischaltung wird **aus `charOk` berechnet**, kein eigener Fortschritt gespeichert
(kann nie inkonsistent werden, charOk sinkt nie). Nur `S.puzzleShown` (Zahl bereits gemeldeter Teile)
für den Toast „🧩 Neues Puzzle-Teil! 7 von 16" in `handleAnswer`.
**Später:** Gott-Level setzt zusätzlich ein Flag, das alle 16 freischaltet.
**Tests:** Zuordnung deckt 16 Zellen genau einmal · charOk 999→1000 gibt Teil, Toast einmalig ·
Gesicht erst bei 10.000 · Layout 375 px ohne Lücken · Offline nach SW-Update · Altspielstand lädt.

### ✅ Paket G – Kana-Wörter mit Bedeutung (umgesetzt 15.09.2026)
Backup vorher `index_v20_2026-09-15_pre-paketG.html`, Cache `kana-dojo-v22`, Commit `6cade93`.
Wortliste: `WORTLISTE_Paket-G_Entwurf.md` – **von Ronny komplett freigegeben** (alle 128 Bestandswörter
behalten, auch いぬ/サングラス/ジョギング; 混合 aufgelöst; alle neuen Wörter übernommen; おみず-Dublette
zu みず gestrichen).
**Daten (256 Wörter, 9 Gruppen):** 2文字 30 · 3文字 31 · 旅カナ 40 (Katakana, Unterwegs & Hotel) ·
4文字 32 · あいさつ 22 (Redewendungen) · 5文字 20 · 食カナ 40 (Katakana, Essen & Einkaufen) ·
たべもの 21 (Essen & Geschmack) · みちあんない 20 (Unterwegs, Hiragana). Jeder Eintrag hat jetzt `de`.
`GROUP_ORDER`/`WORD_GROUPS` = `2文字,3文字,旅カナ,4文字,あいさつ,5文字,食カナ,たべもの,みちあんない`
(neue Gruppen zwischen die alten geschoben, damit die Lehnwörter früh kommen).
**Logik (im Code als „Paket G" kommentiert):** `istWort(k)`, `antwortText(k)` (Wort → `de`, Kana →
`romaji`), `loesungText(k)` („Bahnhof (eki)"). `handleAnswer` vergleicht über `char` (eindeutig),
Button-Färbung über `antwortText`. `pickDistractors`: bei Wörtern zuerst eigene Gruppe, dann andere
freigeschaltete Wortgruppen, Dubletten-Schlüssel ist die Bedeutung. Rückmeldung richtig:
„✓ Richtig! – choko", falsch: „✗ Tatami-Matte (tatami)". Vorstellungs-Karte jetzt auch für
Wörter („✨ Neues Wort!", statt Eselsbrücke „📖 Bedeutung: …"), erste Frage danach ungewertet wie bei
Kana; Schriftgröße auf der Karte nach Wortlänge (`min(84, 290/len)` px – コインランドリー passt).
Antwort-Buttons: `.ans-btn.wort` 17 px ohne Sperrung, Umbruch erlaubt, `min-height` 56 px.
**Badges 127** (statt 119): `mix_unlock`/`mix_box5` weg, je neue Gruppe ein Freischalt- und ein
Meisterschafts-Abzeichen (`tabi_`, `aisatsu_`, `shoku_`, `tabemono_`, `michi_`). Generator
`tools/badges_bauen.py` angepasst (Tabelle `WG`); `tools/badges_neu.js` ist Zwischenausgabe, nicht im Repo.
**Altspielstand:** Leitner-Boxen der Bestandswörter bleiben (Schlüssel `char`). Ein altes `混合` in
`S.unlocked`/`S.gStats` stört nicht (kommt in `GROUP_ORDER` nicht mehr vor). Zwei ggf. verdiente
Abzeichen (`mix_unlock`, `mix_box5`) fallen aus der Zählung – der Zähler ignoriert verwaiste IDs.
**Getestet (Browser, 375 px):** 300 gezogene Fragen → immer 4 verschiedene Button-Texte, Wort-Fragen
nur mit Wort-Distraktoren und umgekehrt · Kette mit eingeschobenen Gruppen (5文字 19/20 → 食カナ frei) ·
Intro-Karte über den echten Weg, Übungsfrage „zählt nicht" (`total` +0), gewertete Frage `charOk` +1
und Box 1 · Fortschritt und Badge-Seite rendern (127 Karten) · kein horizontales Scrollen · keine
Konsolenfehler · Live-Dateien nach Push byte-identisch mit `origin/main`.

### Spezifikation Paket G (Referenz, wie geplant)
**Ziel:** Nach den Zeichen echte Wörter – und zwar so, dass man versteht, was man liest.
**Datenmodell:** Worteinträge bekommen `de` (deutsche Bedeutung). Bestehend:
`{char:'すし',romaji:'sushi',group:'2文字',script:'h'}` → `+ de:'Sushi'`. Leitner-Schlüssel bleibt
`char` → **Fortschritt der 128 bestehenden Wörter bleibt erhalten.**
**Fragetyp Wörter:** Frage zeigt das Wort, die 4 Buttons zeigen **deutsche Bedeutungen**.
Rückmeldung zeigt zusätzlich die Lesung („✓ Richtig! すし – sushi"). Später optional die Umkehrung
(Bedeutung → Wort). Einzel-Kana unverändert (Romaji-Buttons).
**Technik-Hinweise:** `handleAnswer` vergleicht heute `pick.romaji===currentQ.q.romaji` – braucht
einen generischen Antwortschlüssel je Fragetyp. `pickDistractors` braucht einen Bedeutungs-Modus
(andere Wörter, bevorzugt gleiche Gruppe, keine Bedeutungs-Dubletten). Antwort-Buttons müssen
längere deutsche Texte tragen (Umbruch im 2-Spalten-Raster prüfen). `lang="ja"` auf
`#char-display` setzen, damit japanische Glyphformen gerendert werden (relevant ab Kanji).
**Vorstellungs-Karte für Wörter aktivieren** (heute für WORD_GROUPS übersprungen): Wort, Lesung,
Bedeutung. Die erste Abfrage danach ist wie bei Kana eine ungewertete Übungsfrage.
**Inhalt:**
1. Deutsche Bedeutungen für die **128 bestehenden Wörter** nachtragen. ⚠️ Die Gruppe 混合
   enthält konstruierte Mischwörter (さけバー, まちマップ, でんしゃルート) – beim Nachtragen prüfen,
   ob sie als „Vokabel" tragfähig sind oder durch echte Wörter ersetzt werden.
2. Neue Gruppe **カタカナ語 (Lehnwörter)**, ~80–100: カラオケ, コンビニ, ラーメン, ホテル, タクシー,
   バス, トイレ, カメラ, スーパー, レストラン … – der Aha-Moment für deutsche Lerner.
3. Neue Gruppe **Alltag/Reise (Hiragana)**, ~50–80: Grüße, Höflichkeit, Zahlen, Essen, Orientierung.
Inhalte entwirft Claude (JLPT-N5-/Reise-Standardwortschatz), Ronny prüft mit seiner
Japan-Erfahrung gegen. Datenqualität schlägt Menge: ein falsches „richtig" lehrt Falsches.
**Einordnung in `GROUP_ORDER`:** neue Gruppen in `WORD_GROUPS` aufnehmen; Vorschlag: Lehnwörter
direkt nach `2文字` (früher Erfolgsmoment), Alltag nach `3文字`. Freischaltung über die bestehende
Kette (10 Antworten, 80 %). Meisterschafts-Abzeichen je neuer Gruppe (`MASTERY_SETS` erweitern,
`tools/badges_bauen.py` anpassen).
**Tests:** Wortfrage zeigt 4 verschiedene Bedeutungen, genau eine richtig · Leitner-Box der alten
Wörter unverändert nach Migration · Vorstellungs-Karte + Übungsfrage bei Wörtern · Buttons mit
langen Bedeutungen brechen sauber um (375 px) · Profimodus 10 s bleibt.

### ✅ Eigene Tagesziele und Box zerstören (umgesetzt 31.12.2026)
Cache `kana-dojo-v37`. Backup = Git-Historie (Vorstand `dab5b13`).
**Befund (Ronny):** Zehner-Ziel nach zwei Antworten erreicht. Ursache: Die Tageszähler wurden um 0 Uhr geleert, die laufende Kombo
`S.combo` aber nicht. Jetzt zählt die Mission über `S.dailyCombo`; die Gesamt-Kombo (Kopfzeile, Abzeichen) läuft weiter.
`pruefeTageswechsel()` (vor jeder Antwort, beim Zurückholen, alle 30 s) leert die Kreise auch bei offener App um 0 Uhr.
**Tagesziele:** Kreise antippen oder Knopf im Fortschritt-Tab → Dialog (`openZiele`, nutzt `#info-overlay`). `S.ziele {combo,ok,fragen}`,
Standard **10 · 20 · 30**, einstellbar ab **1** (Kaizen). Im **Profimodus** („🔥 Profi"; Ronny nennt ihn auch
„Meistermodus", dasselbe, 31.12.) sind die Standardwerte die Untergrenze, nach oben offen; `S.ziele` bleibt dabei unberührt, nach dem Ausschalten
(oder dem letzten Herz) gelten wieder die eigenen Werte. Beim Umschalten und Verstellen wird der heutige Stand sofort
neu abgeglichen, ohne Meldung. Ziel „Fragen" zählt über `S.dailyCards` **jede** Karte (auch falsch und Übungsfragen);
Kopfzeile „Heute", Verlauf und „Perfekter Tag" zählen weiter nur gewertete Antworten.
**Box zerstören:** bis zu drei Versuche (`MAX_VERSUCHE`), **nur der erste wird gewertet**. Fehlversuch → Knopf gesperrt, ein Riss mehr, Text „e = え"
(was man angetippt hat), keine Lösung. Treffer → Box zerspringt. Treffer im 2./3. Versuch → Lösung + „Weiter →". Dritter Fehler → Lösung +
„Weiter →", Box bleibt ganz. Profimodus unverändert (ein Versuch, Countdown, Herzen). 💡 verrät während der Versuche nichts.
**Getestet (Browser, 375×812 und 360×640):** alter Fehler nachgestellt und behoben · Tageswechsel 23:58 → 00:01 ohne Antwort ·
Altspielstand · Grenzen 1 (normal) und 10/20/30 (Profi), Umschalten hin und zurück · Wertung nach Versuch 2 und 3 unverändert · Profimodus inkl. Zeitablauf und letztem Herz ·
60 gemischte Fragen · Übungsfrage · Reset · kein Querscrollen · keine JS-Fehler (45 Prüfungen).

### ✅ Spielstand sichern (umgesetzt 31.12.2026)
Cache `kana-dojo-v40`. Backup = Git-Historie (Vorstand `6cc85c2`).
**Grundsatz:** Die App sendet nichts und hat keinen Zugriff auf eine Cloud. Sie erzeugt eine Datei, der Nutzer legt sie selbst ab.
**Sichern:** Fortschritt-Tab, über dem Reset. „Jetzt sichern" öffnet das Teilen-Menü des Handys (`navigator.share`), sonst Download; „Als Datei auf dieses
Gerät laden" immer Download. Datei `kana-dojo-sicherung-JJJJ-MM-TT.txt`, Inhalt JSON `{app, format:1, gespeichert, stand}` (`.txt`, weil Chrome `.json`
nicht teilt). ⚠️ Ob die Datei wirklich in Drive ankam, erfährt die App nicht; sie merkt sich nur die Übergabe (`S.gesichert`).
**Wiederherstellen:** Datei wählen → Vergleich „Jetzt / Sicherung", erst dann ersetzen. Der alte Stand bleibt in `kana_dojo_v4_vorher` (Knopf „rückgängig").
Auf einem neuen Handy: Knopf unter der Figurenauswahl. Die Zeit zwischen Sicherung und Wiederherstellung kostet am Fuji nichts, der Streak reißt normal.
**Prüfung der Datei (`leseSicherung`):** nur Felder aus `defaultState()` mit passendem Typ, HTML-Zeichen entfernt. ⚠️ Neue Felder mit Startwert `null` werden
dort bewusst nicht automatisch übernommen und müssen einzeln ergänzt werden. Bei unverträglichen Änderungen `format` erhöhen.
**Erinnerung:** Zeile im Quiz ab 7 Lerntagen, wenn nie oder vor mindestens 30 Tagen gesichert; „Später" = 7 Tage Ruhe (`S.erinnertAm`).
**Getestet (Browser, 375×812 und 360×640):** Hin- und Rückweg Feld für Feld · Teilen, Abbruch, verweigert · fremde, leere, neuere und manipulierte Dateien ·
14 Tage Lücke ohne Fuji-Rückfall · rückgängig · Erinnerungsgrenzen · alle früheren Prüfungen (45 und 33). Teilen-Menü und Drive nur auf echtem Handy prüfbar.

### ✅ Fuji-Aufstieg, zweite Fassung (umgesetzt 31.12.2026, gültig)
Cache `kana-dojo-v39`. Backup = Git-Historie (Vorstand `c029130`). ⚠️ Ersetzt Zahlen, Zustand und Stationen der ersten Fassung in den zwei Abschnitten darunter.
**Regeln (Ronny):** 1 Schritt je geübtem Tag = **10 m**. Zuerst der **Anmarsch** vom Meer (0 m) zum Startpunkt (1.450 m, Tag 145), auch dort Rückfall möglich.
Übungstag, wachsender Rückfall (1, 2, 3 …) und Unabhängigkeit vom Profimodus wie bisher.
**Vorschläge Claude, von Ronny bestätigt:** (1) gesicherte Rastpunkte im Anmarsch: Teehaus 400 m (Tag 40, erfunden) und Sengen-Schrein 850 m (Tag 85);
(2) nach dem Gipfel neuer Aufstieg ab der Küste, jeder Gipfel ein Siegel, sieben Siegel = Meister (2.646 Tage, gut sieben Jahre);
(3) **kein Gipfeldatum**, nur „noch n Tage" bis zum nächsten Punkt.
**Punkte (`FUJI_PUNKTE`, Schritt = Höhe/10 aufgerundet):** 0 · 40 · 85 · 145 · 152 · 170 · 184 · 201 · 231 · 239 · 270 · 310 · 358 · Gipfel 378. Alle gesichert.
**Zustand:** `S.fuji {schritte, punkt, gipfel, luecke, verlust, bis, geuebt, max}`; `punkt` = Index in `FUJI_PUNKTE`. Übernahme aus v38 in `fujiNachholen()`
(Feld `station` vorhanden, `punkt` fehlt): Schritte bleiben, Punkt wird neu bestimmt.
**Bilder:** unter Tag 145 `anmarschLandschaft()` (Küste, Teefelder, Schrein, Fuji in der Ferne), danach `fujiLandschaft()`. Beide teilen sich Himmel und Berg.
**Getestet:** 4.000 Zufallstage über mehrere Aufstiege gegen eine Gegenrechnung · Übernahme aus v38 (auch schon geübt, auch mit Pause) · Bildwechsel
144/145 · alle Meldungen · 7 Siegel · Pause am Gipfel kostet nichts · Zeitumstellung · Reset · 360 px · keine JS-Fehler (33 Prüfungen, dazu 45 von v37).

### ✅ Fuji-Aufstieg, erste Fassung (31.12.2026, Zahlen überholt, Zeichnung und Technik gelten weiter)
Cache `kana-dojo-v38`. Backup = Git-Historie (Vorstand `3a10ab5`).
**Ansicht:** Tab 🗻 neben „Badges" (`#view-fuji`, `renderFuji`, SVG in `fujiSvg`, Mönch als Pixel-Raster `MOENCH`). Der Reset-Knopf ist dafür aus der Leiste
in den Fortschritt-Tab gewandert (ganz unten, `#reset-btn`, Ronnys Wunsch).
**Zustand:** `S.fuji {schritte, station, luecke, verlust, bis, geuebt, max}`. `bis` = letzter ausgewerteter Tag, `geuebt` = letzter Tag mit Schritt, `luecke` =
ausgelassene Tage in Folge. `fujiPruefen()` (in `checkMissions`) gibt den Schritt, `fujiNachholen()` zieht verpasste Tage ab (Start und Tageswechsel).
Ein gesenktes Ziel wirkt erst beim Schließen des Dialogs. ⚠️ Der Rückfall steht nur in der Ansicht, bewusst ohne Meldung.
**Zeichnung (Ronny, 31.12.: erste Fassung „erinnert noch nicht wirklich an den Mount Fuji"):** Erkennungsmerkmale sind flacher Kraterrand, breite,
nach außen flacher werdende Flanken (`FUJI_BREITE`), Schneerinnen und Lavagrate vom Gipfel aus, Baumgrenze etwa bei Station 5, Sonnenaufgang,
Pagode und Kirschzweig (Blick von Fujiyoshida). Alles SVG in `fujiLandschaft()`, einmal gebaut, Zufall fest (`fjZufall`), keine Bilddatei.
**Hochrechnung beim ersten Start (`fujiStart`):** Der Verlauf (höchstens 60 Übungstage) läuft samt Lücken durch die echten Regeln, jeder Tag mit einer
gewerteten Antwort gilt als geübt. Lerntage davor zählen je 1 Schritt, ihre Lücken sind nicht bekannt.
**Getestet (375×812, 360×640):** 1.500 Zufallstage gegen eine Gegenrechnung · Rückfall 1/3/6/10 · Stationen halten · Gipfel nach 2.557 und dauerhaft ·
Hochrechnung mit und ohne Lücken · Schritt im Profimodus mit eigenem Ziel · höchstens ein Schritt je Tag · 0 Uhr bei offener App · Pause über die
Zeitumstellung · Regler gestreift · Reset und Abbruch · keine JS-Fehler (27 Prüfungen, dazu die 45 von v37).

### Regeln und Höhen Fuji-Aufstieg, erste Fassung (Historie; Schrittzahlen überholt, Höhen und Quellenlage gelten)
**Idee (Ronny):** Als Mönch auf dem Weg zum Meister den Mount Fuji besteigen, Gipfel frühestens nach sieben Jahren (2.557 Schritte).
**Regeln:** Tag geübt = Ziel „Fragen" erreicht, egal ob richtig oder falsch → 1 Schritt hoch. **Unabhängig vom Modus (Ronny, 31.12.):**
maßgeblich ist immer das eigene Ziel `S.ziele.fragen`, nicht die Profi-Untergrenze. Ausgelassen → der Rückfall wächst: 1. Tag 1 Schritt,
2. Tag in Folge 2, 3. Tag 3 … (zusammen 1, 3, 6 …); nach einem Übungstag beginnt er wieder bei 1. **Jede erreichte Station ist gesichert**, tiefer fällt
man nicht (Ronny, 31.12.). Start-Schritte = hochgerechneter Ist-Stand (Ronny, 31.12.).
**Stationen (Yoshida-Route, recherchiert 31.12.2026):** Start Umagaeshi 1.450 m (Vorschlag Claude) · 1: 1.520 · 2: 1.700 · 3: 1.840 · 4: 2.010 ·
5: 2.305 · 6: 2.390 · 7: 2.700 · 8: 3.100 · 9: 3.580 · 10 = Gipfel 3.776 m. Umrechnung linear über die Höhe → erreicht nach 77, 275, 429, 616, 940,
1.033, 1.374, 1.814, 2.342, 2.557 Schritten (ca. 0,9 m je Schritt). Quellen weichen leicht ab, bei 7 und 8 ist der Beginn der Station genommen.
**Sicherung (umgesetzt mit v40):** Spielstand als Datei, vom Nutzer selbst in seiner Cloud abgelegt, mit Erinnerung alle 30 Tage (Vorschlag Claude). Laut
Play-Console-Hilfe ist ein vom Nutzer gewählter Upload in die eigene Cloud keine Datenerhebung, solange die App nie auf die Daten zugreift.

### ✅ Startbildschirm mit Marke (umgesetzt 29.12.2026, ersetzt Paket 6)
Cache `kana-dojo-v35`, Commit `58463f6`. Backup = Git-Historie (Vorstand `4efb21a`).
**Idee (Ronny):** Marke bei jedem Öffnen zeigen, ohne den Lernfluss zu stören. **Entscheidungen (29.12.2026):** kein vorgetäuschter
Ladebalken, sondern Pinsel-Animation 道; ~~3 s nur beim ersten Start am Tag, danach 1,2 s~~ (überholt, siehe Nachtrag); Tippen überspringt; **kein** Hinweis mehr alle
50 Fragen (Paket 6 damit erledigt); Rabattcodes nicht hier, sondern später als Belohnung (z. B. Puzzle-Bild komplett).
**Code:** `#start` steht ganz oben im `<body>` mit eigenem kleinen Skript, damit er vor der App sichtbar ist. Zeiten: `LANG_MS`, `KURZ_MS`,
`FADE_MS`. Merker „heute schon gestartet" in eigenem localStorage-Key `kana_dojo_start` (nicht im Spielstand). Bild wechselt täglich (`BILDER`).
Google-Fonts-Link lädt jetzt nicht blockierend (`media=print`/`onload`), sonst käme der Startbildschirm verspätet.
**Bilder:** Ordner `start/` (720×1152, WebP, zusammen ca. 730 KB, in `sw.js` zu `CORE`), Ausschnitte aus Ronnys Shinkai-Bibliothek:
pagode = 0027 BILD34_C, torii = 0027 BILD35_B, schrein = 0027 BILD47_B, burg = 0026 BILD59_C, garten = 0026 BILD69_A. Logo aus „Logos".
道 = Umriss aus der Schrift Yuji Syuku (SIL Open Font License), Strichfolge über 12 Masken-Pfade.
**Getestet (375×812, 360×800, 320×568, 1280×800):** 3,0 s / 1,2 s gemessen · Tippen überspringt und löst dahinter nichts aus ·
Spielstand unberührt · kein Querscrollen · keine JS-Fehler · 31 bestehende Prüfungen weiter grün.
**Live-Prüfung:** Deployment `success`, `sw.js` live mit v35. ⚠️ WebFetch liefert für bekannte Adressen eine alte gespeicherte Kopie, deshalb mit
`?v=35` abfragen. Der Startbildschirm erscheint nur beim Neustart der App, nicht beim Zurückholen aus dem Hintergrund.
**Nachtrag 30.12.2026 (Cache `kana-dojo-v36`, Vorstand `940c719`):** Ronny fand beide Fassungen zu kurz. Jetzt **jeder Start 4 s** mit
Pinsel-Animation (`DAUER_MS`, ersetzt `LANG_MS`/`KURZ_MS`; Klasse `los` statt `lang`; der Key `kana_dojo_start` wird nicht mehr benutzt).
Die Zeit läuft erst, wenn das Bild geladen und die Seite sichtbar ist (`los()`, spätestens nach `WARTEN_MS` = 1,5 s), vorher ging ein Teil
beim Laden verloren. Getestet: 1. und 2. Start 4,0 s, verspätetes und fehlendes Bild 4,0 s, Tippen überspringt.

### ✅ Fehlerliste und Missions-Kreise (umgesetzt 28.12.2026)
Cache `kana-dojo-v34`, Commit `dd26951`. Backup = Git-Historie (Vorstand `efc680e`).
**Fehlerliste (Ronnys Idee: falsche Begriffe nachlesen):** Ansicht `#view-fehler`. Umschalter „📖 n" (`#fehler-toggle`) in der Leiste
zwischen Fortschritts-Pille und „🔥 Profi" (Ronnys Wunsch), erneuter Tipp führt zurück ins Quiz; zusätzlich Zeile im Fortschritt-Tab.
Je Eintrag Zeichen, Bedeutung/Lesung und „n× falsch" (seit Beginn, `cStats.a - cStats.c`), neueste zuerst; Tipp öffnet die 💡-Karte.
**Nur die letzten 5 Kalendertage** inkl. heute (`FEHLER_TAGE`, Ronny: Liste sonst zu lang), Begriffe in Leitner-Box 5 entfallen.
Neu im Spielstand: `S.fehlerZeit[char]` (Zeitpunkt des letzten Fehlers). ⚠️ Fehler von vor dem Update haben keinen Zeitpunkt, die
Liste startet also leer. Übungsfragen zählen nicht. Die gerade offene Frage bleibt verdeckt (Regel wie bei der 💡-Karte).
„🔥 Profi" aus der Liste heraus wechselt zuerst ins Quiz, sonst liefe der Countdown ungesehen.
**Missions-Kreise:** `renderRinge(el)` für Quiz und Fortschritt-Tab, Reihenfolge 10 in Folge · 20 richtige · 30 Fragen (Feld `kurz` in
`DAILY_QUESTS`, IDs und Ziele unverändert). Ring lädt sich auf, erfüllt = grün gefüllt mit weißem Haken. Der Kombo-Kreis zeigt die
**beste Kombo des Tages** und fällt bei einem Fehler nicht zurück. ⚠️ Das Gerüst nicht bei jedem Aufruf neu bauen, sonst keine Animation.
**Nachtrag 30.12.2026 (Ronny: Kreise wirkten deplatziert, Grün zu grell):** feiner goldener Rahmen (`.ring-rahmen`, r 35) um jeden Kreis,
Ring etwas schmaler (r 28,5), erfüllt = dunkles Grün `#24523a` mit Rand `#3f7d5b` statt `#1f9d4d`.
**Mitbehoben:** „Weiter →" war auch bei offener Frage sichtbar (`display:block` hob das `hidden`-Attribut auf) und übersprang sie
beim Antippen; jetzt `#weiter-btn[hidden]{display:none;}`.
**Getestet (Browser, 375×812):** Altspielstand ohne `fehlerZeit` · Kreise über echte Klick-Antworten · Tageswechsel leert die Kreise ·
5-Tage-Grenze (Tag 5 drin, Tag 6 raus) · gemeisterter Begriff verschwindet · offene Frage verdeckt · Reset und Leerzustand · Button nur nach Fehler · kein horizontales
Scrollen · keine JS-Fehler.
**Live-Prüfung:** GitHub-Pages-Deployment erfolgreich, `sw.js` live mit v34. Byte-Vergleich nicht möglich: Die Cloud-Sitzung darf
`darkorgron.github.io` per `curl` nicht abrufen (Domain-Zulassungsliste); Ersatz: `gh api …/deployments` und WebFetch auf `sw.js`.

### ✅ 💡-Erklärungen im Fortschritt-Tab (umgesetzt 13.12.2026)
Cache `kana-dojo-v32`. **Anlass (Ronny):** Die Erklärtexte in „Missionen" und „Leitner-Boxen" störten die Ansicht.
**Umgesetzt:** Überschriften `.sec-h` mit runder 💡 rechts (`.info-lampe`, 30 px). Tipp → Overlay `#info-overlay` mit
Dreh-Effekt (`@keyframes infoDreh`, rotateY 90° → 0°, 0,45 s), Texte in `INFO_TEXTE` (`openInfo(id)`/`closeInfo()`).
Box deckend (`#15151f`, nicht `--surface` – das ist 4 % Weiß und scheint durch), Hintergrund 94 % abgedunkelt. Schließen per ✕ oder Tipp neben die Box; Tipp in die Box schließt nicht. Aus den Abschnitten entfernt: „(täglich neu)" und die
Regel-Zeilen unter den Leitner-Boxen. Die Zahlen (Gemeistert, Im Training, Freigeschaltet, Meisterschaft) bleiben sichtbar.
Nachtrag (Cache `kana-dojo-v33`): Klammern „(Box 5)" und „(Neu bis Box 4)" aus den Leitner-Zeilen entfernt, die Bedeutung steht im Overlay. Weitere Abschnitte bekommen bei Bedarf einfach einen Eintrag in `INFO_TEXTE` und eine Lampe in der Überschrift.
**Getestet (375×812):** Lampe rechts bündig in der Überschriftzeile · Overlay öffnet beide Texte, Animation läuft ·
Schließen per ✕ und per Tipp daneben · kein horizontales Scrollen · keine JS-Fehler.

### ✅ 80-%-Regel auf letzte 20 Antworten, Anzeigen „im Training" und „richtige je Figur" (umgesetzt 13.12.2026)
Cache `kana-dojo-v31`. Backup = Git-Historie (Vorstand `6d0d1fd`).
**Befund (Ronny, 7 Tage Test):** keine neuen Begriffe trotz zweiter Grenze; Leitner-Übersicht zeigte 7 Einträge in Neu–Box 4.
Ursache: Die Übersicht zählte **nur die 208 Kana**, die zweite Grenze zählt aber alle freigeschalteten Einträge (Wörter/Kanji
lagen darüber). Gleichzeitig blockierte die 80-%-Regel über die **Lebenszeit-Quote**. Zweiter Befund: 4. Geisha-Puzzle-Teil kam
bei „über 4.400" nicht – es zählen nur **richtige** Antworten **mit der jeweiligen Figur** (`S.charOk`, je Figur getrennt,
Wechsel setzt nichts zurück); die Zahl war nirgends sichtbar.
**Umgesetzt:** (1) `S.gRecent[gruppe]` = letzte 20 gewertete Antworten (0/1, `GRUPPE_FENSTER=20`), fortgeschrieben in
`handleAnswer` (Übungsfragen nicht). `gruppeBestanden(g)`: ≥ 10 Antworten im Fenster und ≥ 80 %; solange < 10 neue Antworten
vorliegen (Altspielstand), Rückfall auf die alte Lebenszeit-Quote → nie strenger als vorher. (2) `imTraining(u)` = freigeschaltet
und Box < 5 – eine Definition für zweite Grenze, Pille („im Training", vorher Box 1–4 über alles) und Fortschritt-Tab.
(3) Leitner-Übersicht zählt **alle freigeschalteten Einträge** (Kana, Wörter, Kanji) und zeigt „Im Training: n" und
„Freigeschaltet: x von 48 Gruppen" plus die Freischalt-Regel. (4) Charakterauswahl: Zeile „3.612 richtige" je Figur (`.cs-ok`).
(5) Puzzle-Tab: je Figur „richtige / nächstes Teil" (`#puzzle-chars`); alle Teile geschafft → „4.200 / 4.000", eigene Zahl grün (`.fertig`).
**Getestet (Browser, 375×812):** Lebenszeit 70 % + letzte 20 = 90 % → öffnet · letzte 20 = 75 % → zu · 9 neue Antworten →
Rückfall Lebenszeit (90 % offen, 70 % zu) · 9 im Training → nächste Gruppe öffnet · 6 echte Klick-Antworten füllen `gRecent` ·
Übersicht/Pille stimmen überein · Charakterauswahl weiterhin ohne Scrollen (812 px), kein horizontales Scrollen · keine JS-Fehler.

### ✅ Zweite Freischalt-Grenze (umgesetzt 05.12.2026)
Cache `kana-dojo-v30`. Backup = Git-Historie (Vorstand `0ea2ab0`).
**Befund (Ronny):** Er hing bei rund 9 Begriffen in Box 2–4 fest und bekam keine neuen Begriffe. Ursache: Die nächste
Gruppe öffnet nur, wenn die zuletzt freigeschaltete Gruppe ≥ 10 Antworten und ≥ 80 % richtig hat – und diese Quote ist
die **Lebenszeit-Quote** (`S.gStats`), frühe Fehler hängen lange nach. Liegt fast alles in Box 5, kreist die Abfrage nur
noch um die wenigen Rest-Einträge.
**Entscheidung:** Zusätzliche zweite Grenze. Sind weniger als `MIN_IN_LERNUNG = 10` freigeschaltete Einträge noch nicht in
Box 5 (also Box 0–4, auch nie gefragte), öffnet die nächste Gruppe der Kette **ohne** 80-%-Bedingung – so oft, bis wieder
≥ 10 Einträge im Training sind (bei kleinen Kana-Reihen ggf. mehrere Gruppen). **Kein Hinweis-Toast** (Ronnys Wunsch).
Die 80-%-Regel bleibt unverändert daneben bestehen. ⚠️ Seit 13.12.2026 misst sie die **letzten 20 Antworten** der Gruppe statt der Lebenszeit-Quote (Abschnitt „✅ 80-%-Regel auf letzte 20 Antworten").
**Code:** in `computeUnlocks()` nach der 80-%-Schleife (`inLernung()`), Konstante `MIN_IN_LERNUNG` direkt dahinter.
`computeUnlocks()` + `save()` laufen jetzt **auch beim Start** (INIT-Block), nicht nur nach jeder Antwort.
⚠️ Nicht im IIFE beim Laden aufrufen: `MIN_IN_LERNUNG` ist ein `const` hinter der Funktion (TDZ-Fehler).
**Nebenwirkung:** Neue Spieler starten mit あ行 **und** か行 (5 + 5 = 10), vorher nur あ行.
**Getestet (Browser, localhost):** 9 im Training, 3文字 70 % → 旅カナ öffnet (49 im Training) · 10 bzw. 15 im Training bei
70 % → nichts öffnet · 15 bei 85 % → 旅カナ über die alte Regel · Katakana komplett (カ組), 9 im Training → 2文字 ·
alles freigeschaltet, 0 im Training → keine Endlosschleife · Startpfad: Spielstand bis や行, alles Box 5 → beim Laden
ら行, わ行, が行 geöffnet (13 im Training) und gespeichert · echte Antworten per Klick · keine Konsolenfehler.

### ✅ Neue Schwellen Stufen und Puzzle (umgesetzt 24.10.2026)
Backup vorher `index_v27_2026-10-24_pre-schwellen.html`, Cache `kana-dojo-v29`, Commit `73a3b5a`.
**Anlass (Ronny):** Im Testlauf waren die alten Schwellen nicht motivierend genug (ganzes Bild erst
nach 40.000 richtigen Antworten, bei 2.500 und 10.000 fielen Stufe und Puzzle-Teil zusammen,
zwischen 5.000 und 10.000 passierte nichts). **Gilt ab jetzt, ersetzt alle älteren Angaben in
dieser Datei** (Pakete 1–5, Paket E, Paket F):
| richtige Antworten je Charakter (`S.charOk`) | Ereignis |
|---|---|
| 1 | Abzeichen „Weg des …" |
| 500 | Stufe 2 Kämpfer (unverändert) |
| 1.000 | 1. Puzzle-Teil |
| 1.250 | Stufe 3 Meister (vorher 2.500) |
| 2.000 | 2. Puzzle-Teil (vorher 2.500) |
| 2.500 | Stufe 4 Legende (vorher 10.000) |
| 3.000 | 3. Puzzle-Teil (vorher 5.000) |
| 4.000 | 4. Puzzle-Teil, Gesicht (vorher 10.000) |
Stufen und Puzzle-Teile fallen nie mehr zusammen; ganzes Bild = 4 × 4.000 = 16.000 richtige Antworten.
**Code:** `CHAR_LEVELS=[0,500,1250,2500]`, `PUZZLE_TIERS=[1000,2000,3000,4000]`, Hinweistext im Puzzle-Tab.
Abzeichen: Bedingungen und Beschreibungen neu, **IDs bewusst unverändert** (`ninja2500` = Meister,
`ninja10000` = Legende usw.), damit verdiente Abzeichen gültig bleiben. Generator `tools/badges_bauen.py`
führt dafür ein ID-Suffix je Stufe (`stufen = [(Schwelle, Titel, ID-Suffix)]`). Bestehende Spielstände:
Charaktere über den neuen Schwellen stehen beim nächsten Laden direkt auf der höheren Stufe (ohne
Aufstieg-Toast); neue Puzzle-Teile meldet die App bei der nächsten richtigen Antwort.
**Getestet (Browser):** alle Grenzen 0 bis 4.000 (499/500, 1.249/1.250, 1.999/2.000, 2.499/2.500,
3.999/4.000) für Stufe und Teile · alle vier auf 4.000 → 16 Teile · über den echten Antwortweg: 1.249 → 1.250
Abzeichen „Ninja-Meister" + Toast „Stufenaufstieg! Meister", 2.499 → 2.500 „Ninja-Legende" + Toast,
1.999 → 2.000 und 3.999 → 4.000 je „Neues Puzzle-Teil!" · 141 Abzeichen · keine Konsolenfehler · Live
byte-identisch mit `origin/main`.

### ✅ Weiter-Button nach Fehler (umgesetzt 16.10.2026)
Backup vorher `index_v26_2026-10-16_pre-weiter.html`, Cache `kana-dojo-v28`, Commit `3b4c31a`.
**Befund (Ronny):** Nach einer falschen Antwort – gerade bei Wörtern – kam die nächste Frage zu schnell,
um Lösung und Aussprache zu lesen. Gemessen: nach **jeder** Antwort nur 950 ms.
**Entscheidung:** richtig = automatisch weiter (950 ms, Spielfluss), falsch = **manuell** per Button.
Begründung: jede feste Zeit ist für irgendwen falsch (ka vs. かくえきていしゃ); der Fehler ist der
wertvollste Lernmoment. Ronny: „Das Ziel ist nicht, Zeit zu verplempern, sondern spielerisch
Japanisch zu lernen."
**Umgesetzt:** `#weiter-btn` unter `#answers` (volle Breite, 58 px hoch, Gold wie „Merken & los!").
`nachAntwortWeiter(isOk)` ersetzt beide `setTimeout(renderQuestion,950)` in `handleAnswer`
(gewertete Frage **und** Übungsfrage). Gilt für alle Fehler inkl. „⏰ Zeit abgelaufen".
`weiterNachFehler()` blendet aus und rendert die nächste Frage; `renderQuestion` blendet den Button
immer aus. Kleine Handys: Button per `scrollIntoView({block:'nearest'})` ins Bild (⚠️ `behavior:'smooth'`
griff in der Testumgebung nicht – bewusst sofortiges Scrollen), Position wird gemerkt
(`weiterScrollY`) und nach „Weiter" wiederhergestellt. `closeIntro` startet den Profi-Countdown nur
noch bei offener Frage (`!answering`) – 💡 in der Pause wirft keinen Countdown an. Ansichtswechsel
während der Pause behält die Pause (Rückkehr zeigt Fehler + Button).
**Getestet (375×812 und 375×667):** richtig → kein Button, nach ~1 s neue Frage · falsch → Button
sichtbar, nach 3 s unverändert in Pause · 💡 in der Pause zeigt Bedeutung, danach kein Countdown ·
Übungsfrage falsch und Zeitablauf → Button · klein: in der Pause 128 px gescrollt, Button im Bild,
nach „Weiter" wieder oben · 10 Runden abwechselnd falsch/richtig 15/15 Prüfpunkte · keine
Konsolenfehler · Live byte-identisch mit `origin/main`.

### ✅ 💡-Karte verrät keine Lösung (umgesetzt 24.09.2026)
Backup vorher `index_v25_2026-09-24_pre-infokarte.html`, Cache `kana-dojo-v27`.
**Befund (Ronny, Testreihe 2–3-Zeichen-Wörter):** Beim Nachschlagen per 💡 stand die Bedeutung – also
die gesuchte Antwort – direkt auf der Karte. Beim Prüfen zeigte sich: Das galt für **alle** Fragetypen,
auch Kana (Romaji = Lösung) und Kanji (je nach Modus Bedeutung oder Lesung) – bei Kana nur nie
aufgefallen. Die Karte ist doppelt belegt: Erstvorstellung (muss alles zeigen, Frage danach ungewertet)
und Nachschlagen während einer gewerteten Frage.
**Regel:** „Die 💡-Karte zeigt nie das, was gerade gefragt ist – aber alles andere." In `openIntro`:
`offen = review && !answering && currentQ.q.char===q.char`; `gefragt` = Kanji → `currentQ.modus`,
Wort → `bedeutung`, Kana → `lesung`. Verdeckte Zeile zeigt „🔒 Lesung/Bedeutung wird gerade
abgefragt" (CSS `.verdeckt`, gedämpft kursiv). Kana: Romaji weg, **Eselsbrücke bleibt** (bewusst –
sie ist ein Hinweis, der zur Lösung führt, ohne sie hinzuschreiben). Eigene Notizen immer sichtbar.
Nach der Antwort (`answering=true`) und bei der Erstvorstellung (`review=false`) zeigt die Karte alles.
| Fragetyp | zeigt | verbirgt |
|---|---|---|
| Kana → Lesung | Zeichen, Eselsbrücke | Romaji |
| Wort → Bedeutung | Wort, Lesung (Romaji) | Bedeutung |
| Kanji → Bedeutung | Wort, Lesung (Kana · Romaji) | Bedeutung |
| Kanji → Lesung | Wort, Bedeutung | Lesung |
**Getestet (Browser):** alle vier Fragetypen über den echten Weg (`openIntroForCurrent`) · nach der
Antwort alles sichtbar · Erstvorstellung („✨ Neues Wort!") zeigt Lesung + Bedeutung · direkt danach
💡 auf dieselbe Frage → Bedeutung verdeckt · keine Konsolenfehler · Live byte-identisch.

### ✅ Gesamt-Fortschrittsbalken (umgesetzt 20.09.2026)
Backup vorher `index_v23_2026-09-20_pre-balken.html`, Cache `kana-dojo-v25`.
**Anlass (Ronny):** Der Profi-Schalter stand nach dem Filter-Ausbau allein in der Zeile. Zwei Ideen:
(1) ein Balken über alle Einträge der App, (2) Stufen-Balken (Hiragana/Katakana/Kanji) übereinander,
nur Freigeschaltetes. **Entscheidung:** Idee 1 mit zwei Fülltönen, keine Stufen-Trennstriche, Zahl ja.
Begründung gegen (2): Nenner wächst beim Freischalten → Balken springt rückwärts; die 256 Wörter
passen in keine der drei Stufen.
**Umgesetzt:** `#gesamt-wrap` links (flex:1), Profi-Button rechts. Balken 6 px: kräftiges Gold
(`var(--gold)`) = **gemeistert** (Leitner-Box 5, gleiche Schwelle wie die Meister-Abzeichen), darunter
blasses Gold (`rgba(232,200,122,0.32)`) = **im Training** (Box 1–4). Nenner fest `ALL_KANA.length` = 617
(208 Kana · 256 Wörter · 153 Kanji) – springt beim Freischalten nie zurück. Darunter 11-px-Zeile
„n / 617 gemeistert". Tipp auf den Balken → Fortschritt-Tab. Aktualisierung in `renderQuestion`
(`renderGesamtBalken()`, Funktionen `gesamtFortschritt`/`renderGesamtBalken` vor dem Missions-Block).
**Getestet (Browser, 375 px):** Zeile weiterhin 49 px hoch (wie vorher) · Balken 245 px breit, Text ohne
Überlauf, Profi-Button 86 px (endet bei 359 px) · Simulation 120 gemeistert + 200 im Training →
„120 / 617", Gold 19,4 %, blass bis 51,9 % · Tipp öffnet Fortschritt · kein horizontales Scrollen ·
keine Konsolenfehler · Live byte-identisch mit `origin/main`.
**Nachtrag gleicher Tag – Flip-Pille (Cache `kana-dojo-v26`, Backup `index_v24_2026-09-20_pre-flip.html`):**
Ronnys Idee: Balken in einen runden Rahmen, als Button; Tipp dreht ihn um und zeigt die Zahlen –
„Mini-Touch-Element" für mehr Interaktion. Umgesetzt: `#gesamt-wrap` ist ein `<button>` im Stil der
`.script-btn` (35 px hoch, Radius 20 px, gleicher Rand/Hintergrund), vorne nur der Balken (die Zahl
darunter ist weg), hinten drei Spalten `gemeistert · im Training · insgesamt` (Zahl 13 px Gold, Label
9 px). Flip = dieselbe Squeeze-Animation wie die Abzeichen (`badgeFlip`), `flipGesamt()`; zurück per
erneutem Tipp oder automatisch nach 5 s (`gesamtTimer`), damit der Balken die Ruheansicht bleibt.
Der Sprung zum Fortschritt-Tab beim Tipp ist damit entfallen. Gemessen (375 px): Pille 245×35, Balken
215×6, Rückseite ohne Überlauf (Spalten 47/52/44 px), Zeile weiterhin 49 px.
⚠️ Test-Falle: Der lokale Server `kana-trainer` liefert unter `/` die **alte v3-App** – immer
`/kana-dojo-v4/index.html` aufrufen, sonst fehlen `istWort` & Co. („ReferenceError").

### ✅ Lernpfad linear – Filter entfernt (umgesetzt 18.09.2026)
Backup vorher `index_v22_2026-09-18_pre-lernpfad.html`, Cache `kana-dojo-v24`, Commit `66dfb88`.
**Anlass (Ronny):** Mit Kanji wirkt der Schalter „ひ Hiragana / カ Katakana / 両方 Beide" falsch – man
soll sich von Hiragana über Katakana zu Kanji durcharbeiten. Entscheidung: Filter komplett weg, Zeile
leer lassen (ruhiger), kein Lernpfad-Anzeiger.
**Umgesetzt:** (1) Die drei Filter-Buttons sind aus `#script-bar` entfernt, nur „🔥 Profi" bleibt.
(2) `pickQ` hat keinen Schriftfilter mehr – Pool = alles Freigeschaltete, Leitner gewichtet.
`S.script` bleibt im Spielstand, wird aber ignoriert (`setScript` und die Button-Initialisierung sind
gelöscht). (3) `defaultState().unlocked` = `['あ行']` statt `['あ行','ア行']` – **neue** Spieler starten
nur mit Hiragana; ア行 öffnet über die normale Kette, sobald 組合 (letzte Hiragana-Gruppe) 10 Antworten
mit 80 % hat. (4) Badge `kata` „Katakana freigeschaltet" prüft jetzt ア行 statt カ行 (Generator angepasst).
**Altspielstände:** unverändert – `computeUnlocks` fügt nur hinzu, nimmt nie weg. Wer ア行 schon offen
hatte, behält es (und hat das `kata`-Badge damit sofort).
**Getestet (Browser, 375 px):** Zeile zeigt nur „🔥 Profi" · `setScript` existiert nicht mehr · neuer
Spielstand: nur あ行; あ行 12/11 → か行 dazu, ア行 weiter zu; alle 16 Hiragana-Gruppen gut → ア行 offen,
カ行 zu (17 Gruppen) · gespeicherter Filterwert `hiragana` wird ignoriert (200 Fragen: 97 h / 103 k) ·
keine Konsolenfehler · Live byte-identisch mit `origin/main`.
Der Bugfix-Eintrag zum Schriftfilter vom 08.08.2026 weiter unten ist damit Historie.

### ✅ Paket H – Schilder-Kanji (umgesetzt 15.09.2026)
Backup vorher `index_v21_2026-09-15_pre-paketH.html`, Cache `kana-dojo-v23`, Commit `6998bdb`.
Wortliste: `WORTLISTE_Paket-H_Entwurf.md` – **komplett freigegeben** (Ronny: alle ❓-Kandidaten behalten;
Zahlen zuerst, „größter Nutzen"; Lesungs-Frage bei 四/七/九 mit Zähl-Lesung よん/なな/きゅう – meine
Entscheidung, weil pro Wort nur eine richtige Antwort möglich ist und man diese Lesungen an Kasse und
Gleis hört). **153 Wörter** (in der Liste stand 152 – Zählfehler, 時 hat 22).
**Daten:** `{char:'出口',reading:'でぐち',romaji:'deguchi',group:'駅',script:'j',kanji:true,de:'Ausgang'}`.
Gruppen/Reihenfolge (an `GROUP_ORDER` angehängt, Kette wie bisher): `数`19 · `駅`21 · `道`22 · `看板`24 ·
`食`24 · `宿`21 · `時`22. `KANJI_GROUPS` ist Teil von `WORD_GROUPS` → Intro-Karte, Bedeutungs-Abfrage,
10-s-Profimodus und Meisterschaft greifen automatisch. Kanji passieren den Hiragana/Katakana-Filter
(`if(k.kanji)return true` in `pickQ`). ~45 Kanji-Wörter sind bewusst Kana-Wörter aus Paket G im
Schriftbild (でぐち → 出口): eigener Leitner-Schlüssel, gewollter Aha-Moment.
**Zwei Fragetypen (50/50, in `pickQ` gewürfelt, `currentQ.modus`, globales `frageModus`):**
`bedeutung` = deutsche Buttons wie bei Kana-Wörtern (Distraktoren: eigene Gruppe → andere Kanji-Gruppen →
Kana-Wortgruppen). `lesung` = Kana-Buttons (`pickLesungDistractors`: Lesungen anderer Kanji-Wörter mit
**gleicher Silbenzahl** → Hiragana-Wörter gleicher Länge → Einzel-Kana (für に/ご/ゆ) → Kanji-Lesungen mit
ähnlichster Silbenzahl). Ersatz-Objekte tragen die Lesung im Feld `reading`; `antwortText` liest im
Lesungs-Modus `reading`. Nur 2 von 153 Wörtern (各駅停車, 営業中 – die einzigen 8-Silber) brauchen
den ±1-Rückfall. Karten-Untertitel sagt, was gefragt ist: „漢字 · 看板 · Wie liest man das?" /
„… Was bedeutet das?". Rückmeldung: „✓ Richtig! – きんし · verboten" / „✗ Ausgang (でぐち)".
Intro-Karte: Wort, „でぐち · deguchi", „漢字 · 駅", „📖 Bedeutung: Ausgang". `lang="ja"` auf
`#char-display`, `#intro-char` und Lesungs-Buttons. CSS `.ans-btn.lesung` 19 px, `.lesung.lang` 16 px
(wenn eine Antwort ≥ 7 Silben hat – alle vier Buttons der Frage gleich klein).
**Badges 141** (statt 127): je Kanji-Gruppe Freischaltung + Meisterschaft (`k_kazu_`, `k_eki_`, `k_michi_`,
`k_kanban_`, `k_shoku_`, `k_yado_`, `k_toki_`), Generator-Tabelle `KG`.
**Getestet (Browser, 375 px):** alle 153 Lesungs-Distraktoren-Sätze geprüft (4 verschiedene, Silbenzahl
gleich, max. Abweichung 1 bei den zwei 8-Silbern) · 400 Fragen im Hiragana-Filter mit nur 数 offen:
Kanji kommen dran, beide Modi, Buttons je Modus rein Kana bzw. rein Deutsch · Kette: みちあんない 18/20 →
nur 数 frei · Intro über echten Weg („✨ Neues Wort!", 卵 · たまご · tamago · 漢字 · 食 · Bedeutung Ei),
Übungsfrage ungewertet · je Modus eine gewertete richtige Antwort: `charOk` +2, `total` +2, Box 1 ·
längste Lesung かくえきていしゃ passt ohne Überlauf · Fortschritt zeigt Kanji-Gruppen · 141 Badge-Karten ·
kein horizontales Scrollen · keine Konsolenfehler · Live byte-identisch mit `origin/main`.

### Spezifikation Paket H (Referenz, wie geplant)
**Ziel:** Die Kanji-Wörter, denen man in Japan täglich begegnet – als **Wörter**, nicht als Zeichen.
**Umfang zum Start (Ronny): 120–150 Wörter**, thematisch gruppiert (~20 je Gruppe):
Bahnhof/Verkehr (駅, 出口, 入口, 改札, 新幹線), Orientierung (右, 左, 北, 東京, 大阪, 京都),
Geld/Zahlen (円, 一…十, 百, 千, 万), Zeit (月, 日, 曜日, 今日), Essen/Einkauf (食, 肉, 魚, 店, 無料),
Hinweise/Verbote (禁煙, 注意, 危険, 営業中, 準備中), Orte (神社, 寺, 温泉, 空港, 病院).
**Datenmodell:** `{char:'出口', reading:'でぐち', romaji:'deguchi', de:'Ausgang', group:'看板・駅', kanji:true}`.
**Zwei Fragetypen, zufällig 50/50:** (a) Wort → Bedeutung (deutsche Buttons), (b) Wort → **Lesung
in Kana** (Kana-Buttons, Distraktoren mit gleicher Silbenzahl) – Typ (b) übt Kanji **und** Kana
zugleich. Leitner-Box je Wort, unabhängig vom Fragetyp.
**Freischaltung:** Kanji-Gruppen werden an `GROUP_ORDER` angehängt und laufen über die bestehende
Freischaltkette – damit erscheinen sie erst, wenn die Wortgruppen durch sind (Ronnys Vorgabe:
Kana+Kanji-Kombinationen erst nach den Kana).
**Vorstellungs-Karte:** Wort groß, Lesung, Bedeutung, ggf. Merkhilfe.
**Inhalt:** Claude entwirft, Ronny prüft. Später Ausbau Richtung 500 Kanji / 500 Wörter in Tranchen –
Datenstruktur so bauen, dass Nachliefern nur Einträge ergänzt.
**Tests:** beide Fragetypen korrekt, Lesungs-Distraktoren gleiche Silbenzahl · Glyphen japanisch
(`lang="ja"`) · Gruppen erst nach Wortgruppen freischaltbar · Meisterschaft je Gruppe.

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

### Gott-Level (zurückgestellt bis nach Paket H)
Bedingung (mit Kanji): alle Gruppen freigeschaltet + **alle** Einträge (Kana, Wörter, Kanji) in Box 5 +
≥ 99 % richtige in den **letzten 500** Antworten (`recentAcc`, keine Lebenszeit-Quote).
Belohnung: alle vier Charaktere auf Stufe 4, alle 16 Puzzle-Teile, exklusives Abzeichen „Kana-Gott".
**Nicht** die Zeit-Abzeichen (Streak, Lerntage, perfekte Tage) – die bleiben zu verdienen.
Einmal erreicht, dauerhaft (Flag), auch wenn Boxen später wieder fallen.

### Reihenfolge und Aufwand
| Schritt | Paket | Aufwand |
|---|---|---|
| 1 | **F** Puzzle | klein–mittel |
| 2 | **G** Kana-Wörter mit Bedeutung (inkl. Umstellung der 128 Bestandswörter) | mittel |
| 3 | **H** Schilder-Kanji, erste Tranche 120–150 | mittel–groß (Inhalt) |
| 4 | **6** iBj-Eigenwerbung | klein |
| 5 | **Play Store** (TWA) | mittel |
| 6 | **Gott-Level** | klein |

## ✅ UMSETZUNGSPLAN Pakete A–C (freigegeben UND umgesetzt am 21.08.2026)
Grundlage: 5 Befunde aus Ronnys Testlauf (09.–16.08.2026). Alle Ursachen wurden am
21.08.2026 im Code verifiziert (Zeilennummern beziehen sich auf Commit `d2ac171`).

**Umsetzungsstand (alles deployed und live verifiziert):**
| Paket | Commit | Cache | Backup vorher |
|---|---|---|---|
| A – Bugfixes | `c6713e5` | `kana-dojo-v12` | `index_v13_2026-08-21_pre-paketA.html` |
| B – Fairness | `bbaa936` | `kana-dojo-v13` | `index_v14_2026-08-21_pre-paketB.html` |
| C – Badge-Info | `f90bb53` | `kana-dojo-v14` | `index_v15_2026-08-21_pre-paketC.html` |

Abweichungen von der Spezifikation (bewusst, beim Bauen entschieden):
- **C1:** Die Beschreibungen liegen in einer separaten Tabelle `BADGE_DESC` (plus Helfer
  `badgeDesc(id)`) statt als `desc`-Feld in jedem der 74 Badge-Einträge. Funktional gleich,
  aber ein Eingriff statt 74 – deutlich weniger Fehlerrisiko. Vollständigkeit ist geprüft:
  74 Badges, 74 Beschreibungen, keine verwaisten Einträge.
- **C2 Layout:** Der erste Entwurf ließ die Karte beim Umdrehen um 34 px wachsen und schob
  die Nachbarkarten (auf 375 px gemessen). Behoben durch kürzere Beschreibungen (max. 46
  Zeichen) **und** feste Mindesthöhe `.badge-card{min-height:88px}` → größte Abweichung jetzt
  **3 px**, Gesamtraster ±3 px. ⚠️ Wer Beschreibungen erweitert, muss diese Messung wiederholen.
- **B2 Migration:** `perfectEvalDate` wird beim ersten Laden auf *gestern* gesetzt, die Zählung
  beginnt also ab heute und **nicht rückwirkend**. Sonst würden Tage aus dem Altverlauf gegen
  das heutige Freischalt-Gate geprüft und könnten unverdient zählen.

**Nachweise (lokal im Browser gegen den echten Code gefahren):**
- A1: Bei 00:30 Ortszeit liefert `getToday()` den neuen Tag, der alte UTC-Weg lieferte den
  Vortag. Zeitumstellung 29.03. und 25.10.2026 je gestern/heute/morgen korrekt; für den
  kritischen Fall (00:30 am Umstellungstag) nachgewiesen, dass das alte Verfahren einen
  falschen Tag liefert, das neue nicht. 14-Tage-Reihe lückenlos, heutiger Tag rechts.
- A2: `charOk` 2499 → Stufe 2 und **kein** Badge; 2500 → Stufe 3 **und** Badge (gemeinsam).
  Gegenprobe 99.999 Antworten bei 100 richtigen → Stufe 1, kein Badge (genau Ronnys Befund).
- Migration: Altspielstand mit UTC-Datumsschlüsseln, ohne `charOk`/`box`/`recent`/Missions-
  und Profifelder lädt fehlerfrei, Fortschritt bleibt erhalten, fehlende Felder werden ergänzt.
  ⚠️ Bereits verdiente Badges werden nie aberkannt – ein altes „Meister"-Badge bleibt also
  bestehen, auch wenn es nach neuer Regel noch nicht zustünde (für Ronny irrelevant, er setzt zurück).
- B1: Antwort nach Vorstellungs-Karte lässt `total`, `correct`, `dailyTotal`, `combo`, `recent`,
  `gStats`, `history`, `charOk`, `rowRun` unverändert, erhöht aber die Leitner-Box; Meldung
  „(Übungsfrage – zählt nicht)". 💡 während einer normalen Frage setzt das Flag **nicht** –
  die Antwort zählt normal (Missbrauch ausgeschlossen). Im Profimodus: kein Countdown,
  kein Herzverlust, `proStats` unverändert, Box bei Fehler auf 1.
- B2: 50/0 Fehler → 1 perfekter Tag · 1 Fehler → 0 · 49 Antworten → 0 · Gate nicht erfüllt → 0 ·
  Lücke von 3 Tagen mit 2 perfekten Tagen → beide nachgezählt · zweite Auswertung desselben
  Tages → kein Doppelzählen · laufender Tag wird nie gezählt · Badge-Stufen bei 5 korrekt.
- C: 74/74 Beschreibungen vorhanden, Umdrehen funktioniert in beide Richtungen, gesperrte
  Badges zeigen die Anforderung, `cursor:pointer`, kein seitlicher Überlauf auf 375 px.
- Gesamttest frischer Spielstand: 10 Antworten = 7 Übungsfragen + 3 gewertete →
  `total` 3, Verlauf 3, Leitner-Boxen 7. Zähler und Verlauf konsistent.

### Offen / nächster Schritt
Ronny testet die drei Pakete auf dem Handy (Reset empfohlen, um den Anfängerpfad neu zu
erleben). Danach **Paket D** (32×32-Sprites, siehe eigenen Abschnitt), dann Paket 7, dann
Paket 6, dann Play Store.

---

## Spezifikation Pakete A–C (Referenz, wie umgesetzt)

### Verbindliche Arbeitsregeln (für JEDES Paket einzeln)
1. **Backup vorher:** `index_vN_2026-MM-TT_zweck.html` in den Projektordner (nicht ins Repo,
   ist per `.gitignore` ausgeschlossen).
2. **`CACHE`-Version in `sw.js` hochzählen** (aktuell `kana-dojo-v14`), sonst sieht Ronnys
   Handy die alte Version.
3. **Syntax-Check** des Script-Blocks vor dem Deploy (JS aus `index.html` extrahieren,
   `node --check`).
4. **Funktionstest im Browser** – inklusive **Migrationstest mit Altspielstand** (Spielstand
   ohne die neuen Felder laden: darf nicht abstürzen, Fortschritt muss erhalten bleiben).
5. **Nach dem Push byte-genau prüfen**, dass die live ausgelieferten Dateien dem Repo-Stand
   entsprechen (`curl` + `cmp` gegen `git show origin/main:…`) – nicht auf „erfolgreich"-
   Meldungen verlassen.
6. **STOPP nach jedem Paket** – Ronny testet auf dem Handy, erst danach das nächste Paket.
7. Neue Zustandsfelder **immer in `defaultState()`** ergänzen (dann deckt `resetAll()` sie
   automatisch mit ab) und **additiv** halten (bestehende Spielstände dürfen nicht brechen).
8. KI-Modelle, Schwellenwerte und Spiellogik **nicht eigenmächtig** ändern – nur was hier steht.

---

### Paket A – Bugfixes

#### A1: Tageswechsel auf Ortszeit umstellen (Befund 16.08.)
**Symptom (Ronny):** „Tageskombo wird nicht korrekt gezählt. Scheinbar greift hier ein
24-Stunden-Zeitraum und nicht wirklich ein tagesgenauer Abgleich."
**Verifizierte Ursache:** `getToday()` (Zeile 843) und `dateOffset()` (Zeile 844) bilden das
Datum über `toISOString()` – das ist **UTC**. In deutscher Sommerzeit wechselt der Tag dadurch
erst um **02:00 Uhr Ortszeit**. Alles zwischen 00:00 und 02:00 wird noch dem Vortag zugerechnet.
**Soll:** Tageswechsel um **00:00 Uhr nach Gerätezeit** (Ronnys Vorgabe).
**Umsetzung:** beide Funktionen auf lokale Datumsbestandteile umstellen:
```js
function pad2(n){return String(n).padStart(2,'0');}
function fmtLocal(d){return d.getFullYear()+'-'+pad2(d.getMonth()+1)+'-'+pad2(d.getDate());}
function getToday(){return fmtLocal(new Date());}
function dateOffset(o){const d=new Date();d.setDate(d.getDate()+o);return fmtLocal(d);}
```
⚠️ **Wichtig bei `dateOffset`:** Kalender-Arithmetik über `setDate()` verwenden, **nicht**
`Date.now()+o*86400000`. Die Millisekunden-Rechnung verschluckt bzw. dupliziert an den
Zeitumstellungstagen einen Tag – genau dort würden Streak und der 14-Tage-Verlauf falsch laufen.
**Wirkt sich aus auf (alle Aufrufstellen prüfen):** Zeile 821/823 (Streak-Prüfung beim Laden),
950 (`proResetIfNewDay` – Herzen), 1119/1128 (`handleAnswer` – Tageszähler, Streak, Lerntage),
1392 (`renderHistory` – 14-Tage-Diagramm), 1826 (`resetAll`).
**Migrationshinweis:** Bestehende Datumsschlüssel im Spielstand sind UTC-basiert. Nach der
Umstellung können `lastDate`, `dailyDate` und Schlüssel in `history` um einen Tag abweichen –
das kann einmalig zu einem Streak-Sprung führen. **Nicht nachträglich „reparieren"** (Ronny
setzt die App ohnehin zurück); die App muss den Fall nur fehlerfrei überstehen.

#### A2: Charakter-Badges auf richtige Antworten umstellen (Befund 16.08.)
**Symptom (Ronny):** „Samurai Meister als Badge erhalten, aber weiterhin nur ein Stern."
**Verifizierte Ursache:** Die 8 Charakter-Badges (Zeilen ~779–787) prüfen `s.charStats[...]`
= **alle** Antworten. Die Charakterstufe prüft seit 08.08. `S.charOk` = **nur richtige**.
Ronny hatte 500+ Antworten gesamt, aber unter 500 richtige.
**Soll (Ronnys Entscheidung):** Richtige Antworten zählen, und zwar deckungsgleich mit den Stufen.
| Badge-ID | alt | **neu** |
|---|---|---|
| `ninja1`, `samurai1`, `geisha1`, `sumo1` | `charStats >= 1` | `charOk >= 1` |
| `ninja500`, `samurai500`, `geisha500`, `sumo500` | `charStats >= 500` | **`charOk >= 2500`** |
Die „…-Meister"-Badges rücken damit auf **2.500 richtige** – identisch mit Stufe 3 „Meister"
(★★★). Badge-Beschriftungen bleiben unverändert. `charStats` bleibt im Spielstand erhalten
(wird nur nicht mehr für Badges ausgewertet).
Optional, **nur auf ausdrücklichen Wunsch Ronnys** (nicht Teil des Auftrags): eine vierte
Stufe „…-Legende" bei 10.000 richtigen ergänzen.

---

### Paket B – Fairness der Wertung

#### B1: Vorstellungs-Fragen nicht mitzählen (Befund 09.08.)
**Symptom (Ronny):** „Neue Karten sollten in die Zählung von Bewertungen nicht mit einfließen,
da bei diesen schließlich angezeigt wird, was die Karte bedeutet. Aufgefallen bei der Zählung
von 10 richtigen und auch bei Tageszielen."
**Sachlage:** Nach einer Vorstellungs-Karte (`maybeShowIntro`) folgt direkt die Abfrage genau
dieses Zeichens – die Lösung stand gerade groß auf der Karte. Diese Antwort zählt derzeit voll
für Kombo, Tagesquests, Serien-Missionen, Trefferquote und Freischaltung.
**Soll:** Diese eine Frage wird zur **ungewerteten Übungsfrage**.
- **Wird trotzdem gemacht:** Leitner-Box setzen (richtig → höher, falsch → Box 1) und das
  Zeichen als gesehen markieren (`S.seen`). Begründung: Das ist Lernstand, keine Bewertung.
- **Wird NICHT verändert:** `total`, `correct`, `dailyTotal`, `dailyCorrect`, `combo`,
  `bestCombo`, `dailyBestCombo`, `recent`, `gStats` (⚠️ steuert `computeUnlocks` – Reihen
  werden dadurch etwas später freigeschaltet, das ist gewollt), `rowRun`, `charStats`,
  `charOk`, `history`, `proStats`, Herzverlust, Badge- und Missionsprüfung.
- **Umsetzung:** Modul-Variable `practiceQ` in `renderQuestion` aus dem Rückgabewert von
  `maybeShowIntro(q)` setzen; `handleAnswer` verzweigt darauf **vor** dem Statistikblock.
- ⚠️ **Missbrauchsschutz:** Das Flag darf **nur** die automatische Erst-Vorstellung setzen,
  **nicht** der 💡-Button (`openIntroForCurrent`). Sonst könnte man jede Frage durch Antippen
  von 💡 zur Übungsfrage machen.
- **Profimodus:** Für Übungsfragen **keinen Countdown** starten und kein Herz abziehen
  (`startProTimer` überspringen) – eine ungewertete Frage darf nicht bestrafen.
- **Sichtbarkeit für den Nutzer:** In der Rückmeldezeile kennzeichnen, z. B.
  „Übungsfrage – zählt nicht mit". Sonst wirkt es wie ein Fehler, wenn Zähler stehen bleiben.
- **Folge für den 14-Tage-Verlauf:** `history` enthält künftig nur gewertete Antworten. Das
  Diagramm zeigt damit minimal weniger Balkenhöhe als bisher – **bewusst so**, weil „Perfekter
  Tag" (B2) aus `history` ausgewertet wird und beide Definitionen identisch sein müssen.

#### B2: „Perfekter Tag" neu als Sammelziel (Befund 08.08.)
**Symptom (Ronny):** „Abzeichen ‚perfekter Tag' ist zu einfach. Dadurch, dass beim Start immer
die Hinweistafeln kommen, hat man es faktisch schon am ersten Tag." Plus Wunsch: Sammelspiel
daraus machen, und „es sollte erst ab 50 Karten gelten".
**Alt:** `perfect30` (Zeile 781): `dailyTotal>=30 && dailyCorrect===dailyTotal` – sofort geprüft.
**Soll – ein Tag gilt als perfekt, wenn ALLE drei Bedingungen erfüllt sind:**
1. **≥ 50 gewertete Antworten** an diesem Tag (Ronnys Vorgabe; Übungsfragen zählen nach B1 nicht),
2. **kein einziger Fehler** an diesem Tag,
3. **Freischalt-Gate:** mindestens **8 von 16** Hiragana-Reihen **ODER** mindestens 8 von 16
   Katakana-Reihen freigeschaltet (= Ronnys „50 % der Hiragana oder Katakana"). Zur Einordnung:
   `GROUP_ORDER` enthält 16 Hiragana-Reihen (`あ行`…`組合`), 16 Katakana-Reihen (`ア行`…`カ組`)
   und 5 Wortgruppen (insgesamt 37).
**Auswertung am Tagesende (Ronnys Entscheidung):** Nicht sofort prüfen, sondern **rückblickend**,
damit ein Fehler um 23:50 den Tag noch entwerten kann.
- Neue Felder: `perfectDays` (Zähler) und `perfectEvalDate` (bis wann ausgewertet wurde).
- Beim App-Start und beim ersten Tageswechsel während der Laufzeit: alle Tage aus `S.history`
  durchgehen, die **nach `perfectEvalDate` und vor heute** liegen, jeden gegen die drei
  Bedingungen prüfen, `perfectDays` erhöhen, danach `perfectEvalDate = gestern` setzen.
  Die Schleife über alle offenen Tage ist wichtig, damit auch Tage zählen, an denen Ronny die
  App am Folgetag nicht geöffnet hat (`history` hält 60 Tage, das reicht).
- Bedingung 3 wird zum **Auswertungszeitpunkt** anhand des aktuellen Freischaltstands geprüft
  (Näherung – der historische Stand wird nicht gespeichert; bewusst akzeptiert, weil
  Freischaltungen nur zunehmen).
**Badges:** `perfect30` entfällt und wird durch eine Sammelreihe ersetzt:
| Neue ID | Bedingung | Vorschlag Beschriftung |
|---|---|---|
| `perfectDay1` | `perfectDays >= 1` | Perfekter Tag 💯 |
| `perfectDay5` | `perfectDays >= 5` | 5 perfekte Tage 🌟 |
| `perfectDay10` | `perfectDays >= 10` | 10 perfekte Tage 🏅 |
| `perfectDay25` | `perfectDays >= 25` | 25 perfekte Tage 👑 |
Badge-Gesamtzahl damit **71 → 74**. Eine eventuell im Altspielstand vorhandene ID `perfect30`
wird verwaist – unschädlich, `renderBadges` läuft über `BADGES`, nicht über `S.badges`.
**Anzeige:** neue Kachel im Fortschritt-Tab, z. B. „💯 Perfekte Tage".

---

### Paket C – Badge-Erklärung durch Antippen (Befund 16.08.)
**Symptom (Ronny):** „Bei manchen Badges weiß man nicht, warum man diese erhalten hat. Gut wäre,
wenn man drauf klickt, dass sich das Badge umdreht und man nachlesen kann, wofür man es bekommen hat."
**Umsetzung:**
- **C1:** Jedem Badge-Eintrag ein Feld `desc` mit der Anforderung in Klartext ergänzen – für
  **alle 74** Badges, deutsch, kurz, mit echten Umlauten. Beispiele: „Beantworte 25 Fragen
  richtig, ohne einen Fehler" · „Übe an 7 verschiedenen Tagen" · „Erreiche 2.500 richtige
  Antworten mit dem Samurai".
  ⚠️ Die Texte müssen zur **tatsächlichen** Bedingung passen – nach Paket A2/B2 haben mehrere
  Badges neue Schwellen. Beschreibungen aus der `cond`-Funktion ableiten, nicht aus dem Label raten.
- **C2:** Antippen einer Badge-Karte zeigt die Anforderung statt der Beschriftung, erneutes
  Antippen dreht zurück. **Empfohlen:** einfache Umschaltung des Inhalts mit kurzer Übergangs-
  Animation (robust auf allen Handys). Ein echter 3D-Umdreh-Effekt ist optional – nur wenn er
  im 2-spaltigen Raster (`.badge-grid`, Zeile 141) auf 375 px Breite nicht zu Layout-Sprüngen
  führt, weil beide Kartenseiten unterschiedlich hoch sind.
- **Gesperrte Badges (Ronnys Entscheidung):** zeigen auf der Rückseite ebenfalls die
  Anforderung – als Motivation, was man dafür tun muss. Die Vorderseite bleibt wie bisher
  verdeckt (`❓` / `???`).
- Karten müssen als antippbar erkennbar sein (Zeigefinger-Cursor, ausreichend große Trefffläche).

---

### Testfälle, die vor dem Push nachgewiesen werden müssen
| # | Paket | Test | Erwartung |
|---|---|---|---|
| 1 | A1 | Gerätezeit auf 23:59 → 00:01 stellen | Tageszähler und Tagesquests springen um **00:00 Ortszeit**, nicht um 02:00 |
| 2 | A1 | Altspielstand mit UTC-Datumsschlüsseln laden | kein Fehler, Fortschritt erhalten |
| 3 | A1 | 14-Tage-Diagramm | zeigt weiterhin 14 zusammenhängende Tage, heutiger Tag rechts |
| 4 | A2 | `charOk.samurai` = 2499 → 2500 setzen | Badge „Samurai-Meister" **und** Stufe ★★★ erscheinen gemeinsam |
| 5 | B1 | Frage direkt nach einer Vorstellungs-Karte beantworten | Kombo, Tagesquest, Serie, Trefferquote **unverändert**; Leitner-Box **steigt** |
| 6 | B1 | Während einer normalen Frage 💡 antippen, dann antworten | Antwort zählt **normal** (kein Missbrauch möglich) |
| 7 | B1 | Übungsfrage im Profimodus | kein Countdown, kein Herzverlust |
| 8 | B2 | Tag mit 50 gewerteten Antworten, 0 Fehler, Gate erfüllt → Folgetag öffnen | `perfectDays` +1, Badge `perfectDay1` |
| 9 | B2 | Tag mit 50 richtigen und 1 Fehler | **kein** perfekter Tag |
| 10 | B2 | Tag mit 49 gewerteten Antworten, 0 Fehler | **kein** perfekter Tag (Grenze 50) |
| 11 | B2 | Gate nicht erfüllt (nur 3 Reihen frei), sonst alles perfekt | **kein** perfekter Tag |
| 12 | B2 | App 3 Tage nicht öffnen, davor 2 perfekte Tage | beide werden beim nächsten Start nachgezählt |
| 13 | B2 | Zweimal am selben Tag starten | kein doppeltes Zählen (`perfectEvalDate` greift) |
| 14 | C2 | Badge antippen, erneut antippen | Anforderung erscheint, dann zurück; kein Layout-Sprung auf 375 px |
| 15 | alle | Kompletter Reset über „Alles zurücksetzen" | alle neuen Felder auf Startwert, App läuft normal weiter |

### Nicht Teil dieser Pakete
- **Charakter-Optik** (Befund 12.08.: „Aktuell wirken diese zu blass") → **Paket D**, eigener
  Lauf, siehe unten. Bewusst getrennt, weil es Grafik-Zulieferung braucht.
- Tastatur-Eingabe bei Wörtern → Paket 7.

## ✅ Paket D: Charakter-Sprites (umgesetzt 21.08.2026)
Commit `d08768d`, Cache `kana-dojo-v16`, Backup vorher `index_v16_2026-08-21_pre-paketD.html`.

**Quelle:** vier Mockup-Sheets von Ronny in `sprites-quelle\mockup-{ninja,samurai,geisha,sumo}.png`
(je 1536×1024, 4 Level × 2 Posen in einem Bild, Magenta-Hintergrund, mit Beschriftungen,
Trennlinien und mitgezeichnetem Shuriken). Plus das frühere Einzel-Testbild `ninja_l2.png`.

**Ergebnis in der App:**
- Sprite-Fenster je Charakter unterschiedlich breit (Ninja 71, Samurai 108, Geisha 84,
  Sumo 69 Kunstpixel), Höhe einheitlich **56** – Leerzeilen werden oben ergänzt, damit die
  Füße aller Figuren auf derselben Zeile stehen und die Auswahl-Karten gleich hoch sind.
- **Je Level ein eigenes Raster UND eine eigene 16-Farb-Palette** (`SPRITES[ch].levels[1..4]`).
  `LEVEL_STYLES` (Farbüberschreibung auf einem Basis-Sprite) ist damit entfallen.
- Anzeige: Skalierung **2** im Quiz (Figur ca. 110 px statt vorher 80 px), Skalierung **2** in
  der Charakterauswahl mit schmalem Körperausschnitt (`bodyRows`, ±21 Spalten) – bei
  Skalierung 3 passte das 2×2-Raster nicht mehr ohne Scrollen auf ein 375×812-Handy.
- **Waffe/Arm darf über die Kana-Karte reichen** (Ronnys Entscheidung, „Vorschlag 1"):
  `#hero-wrap` ist 92 px breit mit `z-index:2`, die Leinwand ist absolut positioniert und
  wird von `positioniereHeld()` so verschoben, dass die Körpermitte immer bei 44 px sitzt.
  Gemessene Überlappung mit der Karte: Ninja 10 px, Geisha 30 px, Samurai 80 px, Sumo 0 px.
  Unkritisch, weil die Angriffspose erst NACH der Antwort erscheint (420 ms).
- Aura (Stufe 4) wird auf die **Körpermitte** zentriert, nicht auf die Leinwandmitte –
  sonst läge der Glow bei ausgestreckter Waffe weit neben der Figur (`drawSprite`, 6. Parameter).
- Erhalten: `charLevel`, `charPalette`, `charAura`, `levelStars`, `drawSprite`, `S.charOk`,
  Schwellen `[0,500,2500,10000]`. Neu: `charStufe`, `charRows`, `bodyRows`, `positioniereHeld`,
  `HERO_SCALE`, `HERO_BODY_X`, `AURA`.

**Konverter (im Repo, wiederverwendbar):** `tools/sprites_bauen.py` erzeugt aus den Sheets die
Raster + Paletten als JS; `tools/vorschau_buehne.py` baut die Quiz-Ansicht als Bild nach
(Browser-Screenshots waren in der Umgebung nicht möglich). Kernschritte und die Gründe dafür:
1. **Zellen finden** über Zeilenprofile; je Zelle die **größte zusammenhängende Fläche** = Figur.
   Dadurch fallen Shuriken, Bewegungslinien, Beschriftungen und Trennlinien automatisch weg.
2. **Anker = Median der x-Werte** aller Figurenpixel. ⚠️ Wichtige Lehre: Der erste Ansatz nahm
   die Mitte der obersten 25 % („Kopf") – beim Samurai liegt die **Katana-Spitze genauso hoch
   wie der Helm**, dadurch kippte der Anker um 30 Kunstpixel nach rechts. Der Median ist
   robust, weil eine dünne Klinge wenige Pixel hat.
3. **Blockmittelwert** über die inneren Anteile jedes Blocks, gebrochene Rastergrenzen erlaubt
   (die Sheets liefern nur ~4,2 Bildpunkte pro Kunstpixel und sind nicht rastertreu skaliert).
4. **Farbreduktion pro Level** (nicht global über alle 4 Level) – global wurden die Farben
   sichtbar trüb, weil 16 Farben für grau + dunkelblau + schwarz/rot + gold reichen müssen.
5. **Magenta-Blend-Farben verwerfen**: Der Bodenschatten aus den Sheets landet nach der
   Quantisierung als eigene lila Farbe (z. B. `#63006b`). Regel eng gefasst
   (`g<35 && r>60 && b>60 && |r-b|<50`), damit der **echte lila Mawashi** des Sumo
   (`#57078f`, Grünanteil deutlich über 0) nicht mitgelöscht wird – geprüft.
6. Anschließend Zeilen/Spalten beschneiden, die in **allen** 8 Posen leer sind.

**Getestet (lokal im Browser gegen den echten Code):** keine Konsolenfehler; Körpermitte aller
vier Charaktere exakt bei 44 px; Fußlinie aller vier identisch (448 px); Sprite-Höhe einheitlich
56; Angriffspose + Shuriken-Effekt startet am ausgestreckten Arm (147 px) und kehrt zu Idle
zurück; Stufe 4 zeigt Aura und „Legende ★★★★"; Charakterauswahl passt auf 375×812 **ohne
Scrollen** (Inhalt 812 px), kein seitlicher Überlauf; Bühnenbreite 343 px.

**Nachbesserung am selben Tag (Ronnys Befund):** Name und Stufe lagen über der Figur.
Gemessene Ursache: Der einzeilige Text „Ninja · Schüler ★☆☆☆" brach in der 92 px schmalen
Spalte auf **drei Zeilen** um (45 px hoch) und wuchs von `bottom:0` aus **25 px nach oben in
die Figur** hinein – die Sperrschrift von 2 px lässt nur ca. 12 Zeichen pro Zeile zu.
Behoben (Commit `c6bb2df`, Cache `kana-dojo-v17`):
- Leinwand oben verankert (`top:0` statt `bottom:20px`) → Figur sitzt 16 px höher,
- Spaltenhöhe 132 → **148 px**, davon Figur 0–112 und Text 124–148 (12 px Abstand),
- Name und Stufe als **zwei eigene Zeilen** (`.hn-name` 10 px gesperrt, `.hn-lvl` 9 px mit
  `white-space:nowrap`) statt einer umbrechenden Zeile.
Verifiziert über alle 4 Charaktere × 4 Stufen inkl. Angriffspose: Überlappung **0 px**,
maximal 2 Textzeilen, längster Text „Legende ★★★★" = 81 px in einer 92 px breiten Spalte,
kein seitlicher Überlauf – auf Handy- und Desktop-Breite.
⚠️ Messfalle dabei: `getBoundingClientRect()` eines `display:block`-Elements liefert die
Breite des ELTERNBLOCKS (92 px), nicht die Textbreite. Erst die Messung mit einem
`nowrap`-Hilfselement zeigte die echten 81 px. Ein daraufhin geplantes Verkleinern der
Schrift war also unnötig und wurde nicht umgesetzt.

**Offen:** Die Effekt-Sprites `SHURIKEN` und `FAN` sind noch die alten 7×7-Raster und passen
stilistisch nicht ganz zu den neuen Figuren. `effekte.png` kann nachgeliefert werden.

## Paket D – Vorarbeit und Messungen (Historie, 21.08.2026)
Ronnys Befund vom 12.08.2026: „Optik der Charaktere verbessern, aktuell wirken diese zu blass."
Ziel: die heutigen 16×16-Sprites durch hochwertige 32×32-Pixel-Art ersetzen, 4 Charaktere ×
4 Level × 2 Posen = **32 Zustände**, plus Shuriken und Fächer.

**Messergebnis vom 21.08.2026 (wichtig, verhindert einen Fehlweg):** Die von einer Bild-KI
gelieferten Mockups (`E:\Downloads\{ninja,samurai,geisha,sumo}_mockup_alle_level_8x_nearest.png`)
sind **keine Pixel-Art**, sondern weichgezeichnete Illustrationen im Pixel-Look:
- kein Pixelraster (Blockgröße 2 zeigt bereits 63 % Abweichung – jeder Punkt hat eine eigene Farbe)
- **35.919 Farben** (Ninja) bzw. **61.646** (Sumo) – echte Pixel-Art hat 8–40
- native Größe 1536×196 pro Streifen, ca. 150 px pro Figur (nicht 32×32)
Sie sind daher **nur als Stil-, Posen- und Level-Referenz** verwendbar, **nicht** als technische
Sprite-Quelle. Ein Auslesen/Umrechnen dieser Dateien führt zu matschigem Ergebnis.

**Beschlossener Weg (Arbeitsteilung):**
1. **Bild-KI liefert echte Pixel-PNGs** mit harten Vorgaben: Leinwand **exakt 32×32** (nicht
   größer und danach verkleinert), **max. 16 Farben**, **kein Anti-Aliasing**, transparenter
   Hintergrund, eine Datei pro Zustand. Prüftest: hineinzoomen – es müssen harte Blöcke sein.
2. **Konverter-Skript** (PNG → Zeichenraster + Palette) und Integration in `index.html`.
3. **Rückfallebene**, falls Schritt 1 nicht liefert: Sprites von Hand als Raster zeichnen,
   Mockups als Stilvorlage, Kontrolle über Browser-Screenshots. Realistische Erwartung:
   klar besser als heute, aber nicht auf Mockup-Niveau.
Alternative mit dem besten Ergebnis: lizenziertes Pixel-Art-Asset-Pack (itch.io, OpenGameArt,
teils CC0) oder beauftragter Pixel-Artist – Konverter bleibt identisch.

**Technische Randbedingungen (am 21.08.2026 im Code geprüft):**
- Rastergröße und Anzeigegröße sind **entkoppelt** (`drawSprite` rechnet Raster × Skalierung).
  32×32 braucht **keine** Layout-Änderung: `#hero-wrap` ist 100 px breit, 32×32 bei Skalierung
  **3** ergibt 96 px – rund 20 % größer als heute (16×16 bei Skalierung 5 = 80 px).
- Skalierung muss eine **ganze Zahl** bleiben, sonst landen die Farbfelder auf halben
  Bildpunkten und die Kanten werden weich.
- In der Charakterauswahl ist mehr Platz (2-Spalten-Raster, ca. 140 px nutzbar): dort 32×32 bei
  Skalierung 4 = 128 px möglich, also deutlich größer als heute (96 px).
- `imageSmoothingEnabled=false` ist **nicht nötig** – `drawSprite` malt echte Rechtecke, es wird
  kein Bild skaliert. `image-rendering:pixelated` steht zusätzlich bereits im CSS (Zeile 161, 191).
- Aura bleibt **getrennt** vom Pixelraster (5. Parameter von `drawSprite`), wie bisher.
- Erhalten bleiben müssen: `charLevel`, `charPalette`, `charAura`, `levelStars`, `drawSprite`,
  `S.charOk` und die Schwellen `[0,500,2500,10000]`.
- Pro Level eigene Sprite-Varianten sind erwünscht (nicht nur Farbtausch), aber Kopf- und
  Körperposition müssen über alle 4 Level identisch bleiben, sonst „springt" die Figur beim
  Aufstieg. Idle und Attack unterscheiden sich möglichst nur in Arm/Waffe/Haltung.

**Rechtliches (von Ronny am 21.08.2026 geklärt):** Nutzungsrechte an den KI-Grafiken liegen vor
(Pro-Account). Ein EU-AI-Act-Hinweis ist nach Ronnys Einordnung nicht erforderlich, da es sich
um klar fiktive Spielfiguren ohne Verwechslungsgefahr mit realen Aufnahmen handelt.

**Briefing-Dateien (Ronnys Vorarbeit, im Download-Ordner):**
`KI-Anweisung zur Überarbeitung der Kana-App-Charaktere.md` und
`Übergabeanweisung für die andere KI zur Erstellung echter Pixel-Sprites aus den Kana-Charakter-Mockups.md`.
⚠️ Beide Dokumente verlangen von *einer* KI zugleich das Zeichnen **und** die Ausgabe als
Code-Raster. Diese Kombination ist der Grund, warum beim ersten Versuch eine 150-px-Illustration
statt Pixel-Art entstand: Bild-KIs zeichnen gut, geben aber keine sauberen Raster aus;
Text-KIs geben Raster aus, zeichnen dabei aber blind. Deshalb die Arbeitsteilung oben.

## ~~Paket 7 (geplant): Tastatur-Eingabe bei Wörtern~~ – GESTRICHEN 15.09.2026
**Ronnys Entscheidung:** bleibt bei der 4-Button-Auswahl (Touch), auch für Wörter und Kanji.
Das Ratequoten-Problem wird stattdessen über Bedeutungs-Abfrage und Kanji-Lesungen adressiert
(siehe Ausbauplan Herbst 2026). Der folgende Text bleibt nur als Historie stehen.

<details><summary>Ursprüngliche Planung</summary>

Ronnys Test-Befund: Wörter sind mit 4 Antwort-Buttons zu leicht zu erraten (Ratequote 25 %,
plus Ausschluss über einzelne erkannte Zeichen). Buttons testen nur Wiedererkennen,
Tippen testet aktives Lesen-Können.
**Konzept:** Sobald Wortgruppen (2文字 …) dran sind, wird die Antwort per Tastatur (Romaji,
deutsche Tastatur reicht – nur a–z nötig) eingegeben statt per Button gewählt.
Einzelzeichen bleiben bei Buttons.
Bei der Umsetzung beachten (Feedback-Notizen vom 08.08.2026):
- Eingabefeld: `autocomplete/autocorrect/autocapitalize` aus, `Enter` = absenden,
  bei Fehler die richtige Lösung anzeigen (wie bisher).
- **Schreibweisen-Toleranz:** Hepburn ist Anzeige-Standard, aber gängige Kunrei-Varianten
  als richtig akzeptieren (shi/si, tsu/tu, fu/hu, chi/ti, ji/zi …). Groß-/Kleinschreibung
  und Leerzeichen egal.
- **Profimodus:** Countdown für Wörter von 10 s auf ~15 s erhöhen (Tippzeit).
- Mobile-Layout testen (aufklappende Tastatur verkleinert den Viewport).
- Optionale Kür (NICHT Teil des Pakets): freiwilliger Tastatur-Modus auch für Einzelzeichen.

</details>

## Ausbauplan 2026-08 (mit Ronny abgestimmt, 08.08.2026)
Sechs Pakete, nach jedem Paket Push + Test durch Ronny auf dem Handy:
1. ✅ **Leitner-System** (deployed 08.08.2026, siehe unten)
2. ✅ **Anfänger-Lernpfad** (deployed 08.08.2026, siehe unten)
3. ✅ **Missionen** (deployed 08.08.2026, siehe unten)
4. ✅ **Profimodus** (deployed 08.08.2026, siehe unten)
5. ✅ **Charakter-Level** (deployed 08.08.2026, siehe unten)
6. iBj-Eigenwerbung: Splash beim Start + dezent alle 50 Fragen, hart kodiert, kein Werbenetzwerk.
   **Bewusst zurückgestellt (Ronny, 08.08.2026):** erst nachdem die App ein paar Tage getestet wurde.
Danach (separat, erst nach Ronnys Test): Play-Store-Veröffentlichung als TWA.

**Fortschreibung 21.08.2026:** Der Testlauf ist gelaufen. Die daraus entstandenen Pakete A–C
haben jetzt Vorrang vor Paket 6 – die aktuelle Reihenfolge steht im Abschnitt
„⏭️ WO WEITERMACHEN" ganz oben und die Spezifikation im Abschnitt „🔧 UMSETZUNGSPLAN Pakete A–C".

## Paket 5: Charakter-Level (08.08.2026)
- **4 Stufen je Charakter**: Schüler → Kämpfer → Meister → Legende (`LEVEL_NAMES`).
- **Nachschärfung am selben Tag (Ronnys Entscheidung):** Stufen zählen nur noch
  **richtige** Antworten – Status muss man sich verdienen. Neuer Zähler `S.charOk`
  (startet bei 0, bewusst ohne Migration – Ronny setzt die App eh zurück),
  `CHAR_LEVELS`=[0,500,2500,10000]. `S.charStats` (alle Antworten) bleibt unverändert
  die Basis der „Weg des …"-Badges – nur die STUFE hängt an `charOk`.
  ⚠️ **Überholt seit 21.08.2026:** Genau diese Trennung war Ronnys Befund vom 16.08.
  (Badge „Samurai-Meister" erhalten, aber weiterhin nur ★). **Paket A2** stellt die 8
  Charakter-Badges ebenfalls auf `charOk` um und hebt die Meister-Schwelle auf 2.500 an.
  Maßgeblich ist der Abschnitt „🔧 UMSETZUNGSPLAN Pakete A–C", nicht dieser Absatz.
- **Optik je Stufe** als Paletten-Überschreibung (`LEVEL_STYLES`, Stufe 2 = bisheriger Look,
  niemand wird optisch „zurückgestuft" – Bestandszähler unter 100 sehen Stufe 1):
  Ninja: grau → Standard → schwarz/rotes Band → goldenes Band · Samurai: Leder → Standard →
  Prunk/Gold → glühende Klinge · Geisha: schlicht → Standard → prächtig → leuchtend ·
  Sumo: Mawashi weiß → blau → lila → schwarz (echte Rang-Anmutung).
- **Stufe 4 = goldene/rosa Aura**: radialer Glow hinter dem Sprite, gezeichnet in
  `drawSprite` (neuer 5. Parameter `aura`); `_aura`-Schlüssel im Style-Objekt.
- **Anzeige:** unterm Quiz-Helden „Ninja · Kämpfer ★★☆☆" (`levelStars`), in der
  Charakterauswahl je Karte eine `.cs-level`-Zeile (bei jedem Öffnen aktualisiert).
- **Stufenaufstieg:** in `handleAnswer` erkannt (Level vor/nach Zähler-Inkrement),
  sofortiges Neuzeichnen + Toast „Stufenaufstieg!" über die gemeinsame Toast-Leiste.
- Getestet (lokal): Schwellen (499→1, 500→2, 2499→2, 2500→3, 9999→3, 10000→4),
  alter Zähler beeinflusst Stufe nicht mehr, falsche Antwort erhöht nur charStats,
  richtige erhöht beide, Live-Aufstieg mit Toast bei der 500. richtigen Antwort,
  Sumo-Mawashi-/Stirnband-Pixelfarben je Stufe, Aura nur Stufe 4 (Pixel-Alpha-Messung),
  Auswahl-Karten zeigen Stufen, Reload sauber.
- Backups: `index_v11_2026-08-08_pre-charakterlevel.html` (vor Level-Einbau),
  `index_v12_2026-08-08_pre-level-nur-richtige.html` (vor Umstellung auf richtige Antworten)

## Paket 4: Profimodus (08.08.2026)
- **Aktivierung:** Button „🔥 Profi" in der Schalter-Leiste (`#pro-toggle`, `toggleProMode()`).
  Nicht persistiert – nach App-Neustart startet immer der Normalmodus.
- **Mechanik:** 3 Herzen pro Tag (`S.proHearts`, `S.proDate`), Countdown pro Frage
  (7 s Einzel-Kana, 10 s Wörter) als schrumpfender Farbbalken (`#pro-timer`, grün→gold→rot).
  Fehler ODER Zeitablauf = 1 Herz weg (`loseHeart()`). Timeout läuft über `handleAnswer(null,null)`
  und zählt überall als falsche Antwort (Leitner Box 1, Kombo-Reset, Serien-Reset, recent 0).
- **Sperre:** Bei 0 Herzen schaltet der Modus selbst ab (💔-Toast); erneutes Einschalten am
  selben Tag zeigt nur die Sperr-Meldung. **Bewusste Design-Entscheidung mit Ronny:** Die Sperre
  gilt NUR für den Profimodus – freies Üben (und damit das Leitner-Lernen) geht immer weiter.
  Neuer Tag → `proResetIfNewDay()` (beim Laden + bei jedem Toggle/Herzverlust) → 3 Herzen.
- **Belohnung:** 3 exklusive Badges (71 gesamt): Profi-Novize 🔥 (25 richtige im Profimodus),
  Profi-Krieger ⚡ (100), Profi-Legende 👑 (500). Zähler: `S.proStats {a,c}`.
- **Details:** Countdown startet erst nach Schließen einer Vorstellungs-Karte; 💡-Spick-Blick
  während einer Frage pausiert den Timer NICHT (Nachschauen kostet Zeit, bewusst).
  Die Schriftsystem-Button-Logik lässt `#pro-toggle` in Ruhe (id-Ausnahme an beiden Stellen).
- Getestet (lokal): Timer läuft/färbt, richtige Antwort kostet kein Herz, Fehler kostet eins,
  Timeout kostet eins (feuerte im Test real), 0 Herzen → Auto-Aus + Sperr-Meldung,
  Tages-Reset gibt 3 Herzen, Normalmodus unberührt (kein Timer, keine Herzen), Reload sauber.
- Backup vor Umbau: `index_v10_2026-08-08_pre-profimodus.html` (lokal, nicht im Repo)

## Paket 3: Missionen (08.08.2026)
- **Drei Missions-Arten:**
  - **Tagesquests** (`DAILY_QUESTS`, täglich neu): 30 Fragen, 20 richtige, eine 8er-Kombo.
    Erfüllung wird in `S.dailyClaimed` vermerkt (Reset mit den Tages-Zählern, an beiden
    Reset-Stellen). Neu dafür: `S.dailyBestCombo` (beste Kombo des Tages).
  - **Reihen-Missionen** (`ROW_TIERS` = 10/25/50 richtige **in Folge** pro Gruppe, einmalig):
    Serien-Zähler `S.rowRun[gruppe]`, Fehler in der Gruppe setzt auf 0. Erfüllte IDs
    (`row_<gruppe>_<stufe>`) in `S.missionsDone`.
  - **Schriftrollen-Stücke:** Reihe komplett gemeistert (alle Zeichen Box 4+, `scrollPieceDone`)
    → `scroll_<gruppe>` in `S.missionsDone`. Anzeige als „Hiragana-/Katakana-Rolle X/16".
- **UI:** `#mission-strip` unterm Quiz zeigt die erste offene Tagesquest + die Reihen-Mission
  der aktuellen Gruppe (Mini-Fortschrittsbalken, live nach jeder Antwort). Im Fortschritt-Tab
  neue Sektion „Missionen" (`renderMissions`): alle Tagesquests, beide Schriftrollen,
  Gesamtzähler Serien-Missionen (X von 111).
- **Toasts:** Badge- und Missions-Meldungen laufen über denselben Toast (`showBadgeToast`,
  jetzt mit variabler Überschrift `head`), Missionen mit 🎯/🏹/📜 + Partikeln.
- **Bugfix Schriftsystem-Filter (vorbestehend, beim Testen entdeckt):** Die Umschalt-Buttons
  speichern `'hiragana'`/`'katakana'`, `pickQ` prüfte aber auf `'h'`/`'k'` – der Filter hat
  **nie** gegriffen (es kamen immer beide Schriftsysteme). Gefixt durch Normalisierung in
  `pickQ`; Initial-Highlight der Buttons zusätzlich null-sicher gemacht.
- Getestet (lokal): Serie 10/25-Anbahnung + Toast bei Stufe 10, Fehler-Reset der Serie,
  kombinierter Badge+Missions-Toast, Tagesquest-Autovervollständigung (8er-Kombo),
  Schriftrollen-Stück, Fortschritt-Panel, Persistenz nach Reload, Katakana-/Hiragana-Filter
  greift jetzt wirklich, Streifen passt auf 375px.
- Backup vor Umbau: `index_v9_2026-08-08_pre-missionen.html` (lokal, nicht im Repo)

## Paket 2: Anfänger-Lernpfad (08.08.2026)
- **Vorstellungs-Karte:** Overlay `#intro-card` erscheint, bevor ein neues Einzel-Kana zum
  ersten Mal abgefragt wird (Zeichen groß, Romaji, Schriftsystem, 💡-Eselsbrücke). Für Wörter
  (WORD_GROUPS) keine Karte – sie bestehen aus bekannten Zeichen.
- **Eselsbrücken:** `MNEMO` = 92 deutsche Merkhilfen für alle Basis-Kana (Form-Assoziationen,
  inkl. Verwechsler-Hinweise シ/ツ und ソ/ン). Dakuten/Handakuten/Kombis werden in
  `getDefaultMnemo()` automatisch abgeleitet (Unicode: Dakuten = Basiszeichen+1, Handakuten +2;
  Kombis über kleines ゃゅょ erkannt).
- **Eigene Merkhilfen:** Textfeld auf der Karte → `S.myMnemo[zeichen]` (nur lokal auf dem Gerät,
  überschreibt nichts – Standard-Eselsbrücke bleibt sichtbar).
- **💡-Button** oben rechts auf der Quiz-Karte öffnet die Karte fürs aktuelle Zeichen erneut
  („Zeichen-Info", auch zum Nachtragen eigener Merkhilfen). Bewusste Entscheidung: Damit kann
  man während einer Frage „spicken" – für eine Lern-App gewollt (besser nachschauen als raten).
- **Neue Spielstand-Felder (additiv):** `S.seen` (Zeichen → vorgestellt), `S.myMnemo`.
  Migration: Bestandsnutzer bekommen alle bereits geübten Zeichen (cStats-Keys) als `seen`
  markiert → keine Karten-Flut nach dem Update.
- Getestet (lokal): Bestandsnutzer-Migration, Karte bei neuem Zeichen, eigene Merkhilfe
  speichern/vorbefüllen, 💡-Reopen, Dakuten-/Kombi-Ableitung, Neu-Nutzer-Ablauf
  (Charakterwahl → erste Karte), Overlay passt auf 375px-Viewport, keine Konsolenfehler.
- Backup vor Umbau: `index_v8_2026-08-08_pre-lernpfad.html` (lokal, nicht im Repo)

## Paket 1: Leitner-System (08.08.2026)
- **Neue Spielstand-Felder (additiv, kein Reset):** `S.box` (Zeichen → Box 1–5),
  `S.recent` (letzte 500 Ergebnisse als 0/1, rollend).
- Richtig → Box +1 (max. 5), falsch → zurück in Box 1. Ungesehen = „Neu" (Box 0).
- **Abfrage-Gewichtung** in `pickQ` jetzt nach Box: Neu=6, Box1=8, Box2=5, Box3=3, Box4=2, Box5=1
  (ersetzt die alte Quoten-Gewichtung über cStats).
- **Fortschritt-Tab:** neue Sektion „Leitner-Boxen" – „Gemeistert: X von 208 Zeichen (ab Box 4)" ⚠️ überholt: seit Paket E Box 5, seit 13.12.2026 alle freigeschalteten Einträge (Kana, Wörter, Kanji)
  + Balken je Box (`renderLeitner`). 208 = alle Einzel-Kana inkl. Dakuten/Kombis; Wörter laufen
  intern mit, werden aber nicht angezeigt.
- **Genauigkeits-Badges (acc70–acc99) umgestellt:** zählen erst, wenn alle Kana-Reihen
  freigeschaltet sind (`組合` + `カ組`), und messen die Quote über die letzten 500 Antworten
  (`recentAcc`) statt über die Lebenszeit. Bereits verdiente Badges bleiben erhalten.
  Grund: alte Version war zu früh zu leicht UND später mathematisch unerreichbar.
- Getestet (lokal, Browser): Box-Auf-/Abstieg, Persistenz nach Reload, Migration alter
  Spielstände ohne die neuen Felder, keine Konsolenfehler.
- Backup vor Umbau: `index_v7_2026-08-08_pre-leitner.html` (lokal, nicht im Repo)

## Erweiterung v5 (07.07.2026)
- **4 Charaktere:** Geisha 🎎 (Fächer-Wirbel) und Sumo 🍙 (Stampf-Schockwelle) ergänzen Ninja und Samurai – alle 4 aus dem ursprünglichen Konzept damit umgesetzt. 4 neue Badges (Weg/Meister je Charakter) → 68 gesamt.
- **Soundeffekte:** per Web Audio API im Code erzeugt (keine Audiodateien). Töne bei richtig/falsch, Badge-Freischaltung und Kombo-Meilenstein. 🔊/🔇-Schalter im Header, Einstellung wird gespeichert.
- **Lern-Verlauf:** Balkendiagramm der letzten 14 Tage im Fortschritt-Tab (Balkenhöhe = Antworten, Farbe = Trefferquote grün/gold/rot). Daten in `S.history` pro Tag, maximal 60 Tage aufbewahrt.
- Backup vor Erweiterung: `index_v5_2026-07-07_pre-erweiterung.html` (lokal, nicht im Repo)

## Fixes nach v5 (07.07.2026)
- **Charakterauswahl-Layout:** mit 4 Charakteren wurden auf Smartphones die oberste/unterste Figur abgeschnitten (Overlay zentrierte starr, kein Scrollen). Behoben: `.cs-cards` ist jetzt ein festes CSS-Grid mit 2 Spalten (2×2), `#char-select` ist bei Bedarf scrollbar (`overflow-y:auto`) und zentriert per `margin:auto` an erstem/letztem Kind.
- **Update-Strategie (wichtig):** Service Worker von Cache-First auf **Network-First für Seitenaufrufe** umgestellt. Neue Versionen erscheinen jetzt sofort beim nächsten Öffnen, Offline-Betrieb bleibt über Cache-Fallback erhalten. Damit entfällt das frühere „2× öffnen" nach Updates (galt nur noch einmalig beim Umstieg auf diesen Service Worker).
- Service-Worker-Cache auf `kana-dojo-v5` erhöht.
- Backup vor Scroll-Fix: `index_v6_2026-07-07_pre-scrollfix.html` (lokal, nicht im Repo)

## Neu gegenüber v3 (07.07.2026)
- **Charakterauswahl beim ersten Start:** Ninja 🥷 oder Samurai ⚔️ als animierte
  Pixel-Art-Sprites (per Canvas Pixel für Pixel gezeichnet, keine Bilddateien).
  Wechsel jederzeit über den Button im Header.
- **Kampf-Animationen:** Charakter steht links neben der Kana-Karte.
  Richtige Antwort → Angriff (Ninja: Shuriken-Wurf, Samurai: Katana-Slash),
  falsche Antwort → Zusammenzucken (Shake + Grau-Effekt).
- **Lerntage gesamt 📅:** zählt jeden Tag mit mindestens einer Antwort
  (unabhängig vom Streak), sichtbar im Header und im Fortschritt-Tab.
- **20 neue Badges → 62 gesamt:** Lerntage (1–365), Gesamt-Antworten (100–10.000),
  Perfekter Tag, Weg des Ninja/Samurai, Ninja-/Samurai-Meister (500 Antworten),
  Hiragana/Katakana komplett.
- **Schwierigere Antwortauswahl (Clustering):**
  - Einzel-Kana: falsche Antworten aus derselben Reihe (あ → a/i/u/e/o) und
    derselben Vokal-Spalte (a → ka/ma/ta/ra), gemischt
  - Wörter: immer gleiche Silbenzahl (2er zu 2er, 3er zu 3er usw.)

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
- **Arbeitsweise in der Cloud:** Änderungen in einem frischen Klon von `DarkOrgRon/kana-dojo` bauen und im Browser testen
  (375 px, Konsolenfehler), Screenshot zeigen, nach Ronnys Freigabe im Chat pushen. Danach Cache in `sw.js` hochzählen
  (im selben Commit) und hier einen eigenen Abschnitt nachziehen.
- **Arbeitsweise seit 13.12.2026:** Änderungen können auch aus einer Arbeitskopie des Repos (Cloud-Sitzung) kommen.
  Dann gibt es **keine** lokalen `index_vN_*.html`-Backups – Backup ist die Git-Historie (Vorstand im Abschnitt
  vermerkt). Der lokale Ordner `H:\Meine Ablage\Projekte\kana-trainer\kana-dojo-v4` ist danach **nicht** automatisch
  aktuell: vor lokaler Arbeit immer erst `git pull`. Maßgeblich ist `origin/main`.
- Backups mit Versionsnummer im Dateinamen in diesem Ordner ablegen
  (z.B. `index_v4_2026-07-07.html`), bevor größere Änderungen gemacht werden.
- Spielstand-Key bei inkompatiblen Änderungen an der Datenstruktur hochzählen.
