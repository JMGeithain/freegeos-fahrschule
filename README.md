# Fahrschule für FreeGEOS

Übungsprogramm für die theoretische Führerscheinprüfung (Klasse B) mit
171 Fragen in 10 Themen, Erklärungen, gezeichneten Verkehrszeichen und
Kreuzungen, Quiz und Prüfungssimulation.

**Die Fragen sind eigene, neu geschriebene Übungsfragen – nicht der amtliche
Fragenkatalog.** Der ist urheberrechtlich geschützt. Zur Prüfungsvorbereitung
gehört deshalb zusätzlich ein lizenziertes Lernmittel. Rechtsstand der Fragen:
Deutschland, Dezember 2026, ohne Gewähr.

![Übersicht](bilder/uebersicht.png)
![Quiz](bilder/quiz.png)
![Vorfahrt](bilder/vorfahrt.png)

## Installation

`fertig/fahrsc.geo` in den Ordner `WORLD` kopieren und **Fahrschule** öffnen.
`fahrscec.geo` ist die Fehlerprüf-Version.

## Betriebsarten

| | |
|---|---|
| **Lernen** | ein Thema oder alle gemischt, nach jeder Antwort die Erklärung. Zuletzt falsche und neue Fragen kommen zuerst. |
| **Fehler üben** | nur Fragen, die zuletzt falsch waren |
| **Quiz** | 15 Fragen, 45 Sekunden je Frage, 3 Leben, 3 Joker, Serienbonus, Rang und Bestenliste |
| **Prüfung** | 30 Fragen (110 Punkte) in 45 Minuten; bestanden mit höchstens 10 Fehlerpunkten und nicht zwei falschen 5-Punkte-Fragen. Danach jede Frage mit Lösung ansehen. |

Balken in der Übersicht: grün = sicher (zweimal richtig), hellgrün = einmal
richtig, rot = zuletzt falsch, weiß = neu.

Tasten: **1–4** ankreuzen, **Enter** prüfen/weiter, **← →** blättern,
**M** merken, **J** Joker, **F1** Hilfe, Strg+L/F/Q/P Betriebsarten.

## Eigene Fragen

`fertig/FRAGEN.TXT` (Beispiel) in den Ordner `DOCUMENT` kopieren, ergänzen und
*Datei → Eigene Fragen neu einlesen* wählen. DOS-Text (Codeseite 850/437), bis
60 000 Bytes und 200 Fragen. Der Lernstand eigener Fragen wird nicht gesichert.

```
? 3 T80 Wie schnell dürfen Sie hier höchstens fahren?
+ 80 km/h
- 100 km/h
! Das Schild gilt, bis es aufgehoben wird.
```

`? Punkte Bild Frage`, dann 2 bis 4 Antworten (`+` richtig, `-` falsch) und
`!` Erklärung. Bild-Kürzel: `-` keines, `Z1`… Verkehrszeichen (Nummern in
`fbild.goh`, `DrawSign`), `T50` Tempolimit, `A1`–`A4` Ampel, `W1`–`W3`
Kontrolllampen, `Kabcdn` Kreuzung: ich/von rechts/entgegen/von links mit
`g` `l` `r` `-`, dann 0 kein Schild, 1 Vorfahrt gewähren, 2 Vorfahrt, 3 Stopp.

## Quelltext

| Datei | Inhalt |
|---|---|
| `fahrsc.goc` | Klassen, Menüs, Dialoge, Zustand, Nachrichten – hier anfangen |
| `ffrage.goh` | Frage laden und zerlegen, eigene Fragen lesen |
| `fbild.goh` | Schilder, Ampel, Lampen, Kreuzungen mit GEOS-Grafik |
| `fanzeig.goh` | Bildschirmseiten |
| `flogik.goh` | Ablauf, Bewertung, Maus und Tastatur, Einstellungen |
| `ffragen.goh` | erzeugt aus `fragen/fragen.txt` von `tools/gen_fragen.py` |

Neue eingebaute Fragen: `fragen/fragen.txt` ändern (UTF-8), dann
`python3 tools/gen_fragen.py`. Kennung `FAHR`, Hersteller-ID 16506.

## Bauen

```
copy Fahrschule %LOCAL_ROOT%\Appl\Fahrschule
cd %LOCAL_ROOT%\Appl\Fahrschule
mkmf
pmake depend
pmake fahrscec.geo
pmake fahrsc.geo
```

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
