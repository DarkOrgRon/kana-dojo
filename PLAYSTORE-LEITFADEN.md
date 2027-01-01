# Leitfaden: Web-App für den Play Store vorbereiten

Gelernt an Kana Dojo (Stand 01.01.2027), als Vorlage für weitere Apps. Kontoanmeldung und interne Details: Odoo-Karte 817 „Kana App".
Wird nach jedem Schritt ergänzt. Offen: Umzug, App-Hülle, Play Console, Test, Einreichen.

## Vorab entscheiden (spart später Umbau)
1. **Welche Firma ist Anbieter?** Play-Konto, GitHub-Organisation, Impressum und Datenschutz müssen auf dieselbe Firma laufen.
2. **Endgültige Adresse** von Anfang an nutzen. Spielstände und Offline-Daten hängen an der Adresse.
3. **Repo gleich in der Organisation der Firma** anlegen, nicht im persönlichen Konto.
4. **Datensparsam bauen:** kein Konto, kein Tracking, keine fremden Schriften oder Skripte. Hält Datenschutztext und Google-Formular kurz.
5. **Paketname** ist nach der Veröffentlichung fest.

## So liegt die App im Netz
- **Hülle** (kleine Android-Datei) liegt bei Google, **Inhalt** beim Hoster. Neue Inhalte gehen ohne Google-Prüfung live, nur Änderungen an der Hülle brauchen ein Update.
- Das erste Öffnen braucht Internet, danach läuft alles offline (Kana Dojo: 1,8 MB). Gehört in den Store-Text.
- Inhalt und Spielstand liegen im Speicher des Browsers. Wer dort Websitedaten löscht, verliert beides, deshalb Sicherung als Datei anbieten.
- Shopify eignet sich nicht als Ablage: nimmt keine HTML-Dateien an, Offline-Technik ist dort nicht möglich.

## Technik
- **Schriften mitliefern:** auf benutzte Zeichen verkleinern (20 MB → 340 KB), Lizenztext beilegen. Erst verkleinern, dann Strichstärken begrenzen (`tools/schriften_bauen.py`).
- **Start bei schlechtem Netz:** nach 2,5 s die gespeicherte Seite zeigen. Nur vollständige, fehlerfreie Seiten speichern, Weiterleitungen durchlassen.
- **Mit echter Schrift testen.** Blockierte Schriften verdeckten eine zu breite Menüleiste bei 360 px.
- **Netzstörungen nachstellen:** langsam, hängend, Serverfehler, kein Netz (`tools/tests/test_start.py`).
- **Meldungen** dürfen keine Tipps abfangen (`pointer-events:none`).
- **Android-Symbol** getrennt anlegen: kein Rahmen am Rand, Wichtiges im mittleren Kreis mit Radius 40 % (`tools/symbol_bauen.py`). Play Store: 512 × 512, volles Quadrat, Google rundet selbst ab.

## Datenschutz und Impressum (keine Rechtsberatung)
- Google verlangt den Datenschutz-Link in der Play Console **und** in der App, auch wenn die App nichts erhebt.
- **Eigener Text je App**, nicht die Erklärung des Shops. Hinein gehören: lokale Speicherung, Hoster samt IP-Adresse, Play Store samt Bewertungen, E-Mail-Dienst, Links,
  Speicherdauer, Rechte, Aufsichtsbehörde, Übermittlung in die USA mit Fundstelle der Vertragsklauseln.
- Das vorhandene Impressum derselben Firma reicht nach Einschätzung der befragten KIs, wenn es aus der App leicht erreichbar ist.
- Text gegenprüfen lassen: ChatGPT und Gemini fanden je verschiedene Lücken. Danach fachlich prüfen lassen.
- **Vertrag mit dem Hoster:** GitHub bietet ihn ab Tarif „Team". Das BayLDA hält ihn bei rein statischen Seiten ohne Tracking für unnötig (FAQ 19.07.2018), die sächsische
  Behörde sieht ihn bei Hostern in der Regel als Pflicht. Deshalb „Team".

## GitHub
- Ein Login reicht für mehrere Organisationen. Claude muss in jeder Organisation einmal freigeschaltet werden.
- Im Gratis-Tarif nimmt GitHub die Seite vom Netz, sobald das Repo privat wird. Erst Tarif wechseln, dann umstellen.
- Die Domain-Bestätigung bei GitHub gilt je Konto oder Organisation. Die Bestätigung bei Google bleibt beim Umzug gültig.

## Zeitplan
- Google nennt für die Prüfung bis zu sieben Tage, in Ausnahmefällen länger. Für die erste App ein bis zwei Wochen einplanen, währenddessen nichts am Eintrag ändern.
- Neue Fassungen der Hülle zuerst über den internen Test verteilen (bis 100 Personen).
- Inhalte künftig erst auf einer getrennten Test-Adresse zeigen, dann live stellen.
