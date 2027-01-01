---
name: skool-check
description: Skool-Check – liest aus Monis Skool-Screenshots die Zahlen ab (Mitglieder, About-Besuche, Beitritte, Austritte, Posts mit Kommentaren und Likes) und macht daraus einen Code fürs Auswertungs-Tool. Nutzen bei „/skool-check“, „Skool-Check“, „werte meine Community aus“ oder wenn Moni Screenshots aus Pfotenfreunde, Anpfiff oder Campingliebe schickt.
---

# Skool-Check

Moni schickt Screenshots → du liest ab → Moni fügt den Code ins Tool ein. Das Tool rechnet, du nicht.

- Tool: `pottpic-team/skool-check/index.html`, für Moni als private Seite „Skool-Check“ auf claude.ai (https://claude.ai/artifact/GKW8RV9uWbirZxDhVCZnjw). Nach Änderungen an der Datei dieselbe Seite neu veröffentlichen, keine zweite anlegen: sonst sind Monis gespeicherte Zahlen dort nicht da.

## Diese Screenshots helfen
1. Die Zahlen-Übersicht der Community, soweit Skool sie Moni als Admin anzeigt (Mitglieder, About-Besuche, Beitritte, Austritte oder Quote)
2. Der Community-Feed mit den letzten Posts, sodass Titel, Datum, Likes und Kommentare zu sehen sind

Einmal pro Woche reicht. Wo genau was bei Skool steht, kann sich ändern: nicht behaupten, sondern mit Moni schauen.

## Ablauf
1. Community erkennen: `pfotenfreunde`, `anpfiff` oder `campingliebe`. Unklar? Per Auswahl nachfragen.
2. Zahlen ablesen. **Nur was wirklich zu sehen ist.** Fehlt was, Feld weglassen, nie schätzen, nie 0 eintragen. Unscharf? Nachfragen.
3. Gekürzte Zahlen („1.2k“) sind nicht genau: nach der genauen Zahl fragen.
4. Datum: Skool zeigt oft „3d“ oder „2w“. Vom Tag des Screenshots zurückrechnen. Bei Tagen ist das genau genug, bei Wochen und Monaten `"ca": true` setzen. Ist der Tag des Screenshots unklar, nachfragen.
5. Angepinnte Posts sind oft alt, das Datum extra prüfen.
6. Post-Art selbst zuordnen, nur diese: Frage, Umfrage, Foto-Aufruf, Challenge, Geschichte, Willkommen, Brücken-Post, Info, Sonstiges. Thema: ein Wort, immer gleich geschrieben (z. B. Gassi, Alltag, Camping, Fußball).
7. Abgelesene Zahlen kurz als Tabelle zeigen, damit Moni drübergucken kann, dann den Code in einem Codeblock.

## Code
```json
{"skool":1,"stand":"2027-01-01","communities":{"pfotenfreunde":{
"zahlen":[{"datum":"2027-01-01","mitglieder":50,"tage":30,"besuche":80,"neu":9,"weg":1}],
"posts":[{"titel":"Zeig mal deinen Hund","datum":"2026-12-28","art":"Foto-Aufruf","thema":"Alltag","kommentare":12,"likes":15}]}}}
```
- `stand`: Tag des Screenshots. `datum`: JJJJ-MM-TT, nie in der Zukunft.
- `tage`: Zeitraum, für den besuche/neu/weg gelten, wie Skool ihn anzeigt (ohne Angabe 30).
- `quote` (Prozent): nur wenn Skool eine anzeigt und `neu` fehlt.
- Pro Post mindestens `kommentare` oder `likes`.
- Mehrere Communities in einem Code gehen. Derselbe Post noch mal aktualisiert den alten Eintrag, Titel deshalb immer gleich abschreiben.

## Regeln
- Echte Zahlen, Screenshots und Codes **nie ins Repo** (öffentlich), auch nicht in Commit, PR oder Team-Notizen.
- Keine Mitgliedernamen in den Code. Steht einer im Post-Titel, rauslassen.
- Will Moni danach Ideen: `community` (Rudelruferin) schreibt passende Posts. Posten tut Moni.
