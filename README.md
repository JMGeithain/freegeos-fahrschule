# Fahrschule 1.0.4 für FreeGEOS

**Version 1.0.4 (29. Dezember 2026):** Ursache der Schraffur beim wiederholten Info-Öffnen behoben: Der GString des Info-Logos fehlte die Endemarke `GSEndString()` (die Programmsymbole hatten sie schon). Minimal-App unter ISUI 1280×1024: ohne Endemarke 8/8 Varianten mit Artefakten ab dem 2. Öffnen, mit Endemarke zweimal 5× pixelgleich sauber, Logo sichtbar und transparent. Nur diese eine Zeile im Logo plus Versionsnummer geändert, sonst unverändert. Von Johannes auf seinem System bestätigt („alles geht, alles läuft, alles bestens“) und hochgeladen.

Version 1.0.3 (28. Dezember 2026): Das JME-Logo im Info-Fenster ist jetzt durchsichtig (transparent) statt auf einem grauen Quadrat zu stehen – `Fahrschule/flogo.goh` hat dafür eine Masken-Ebene (`BMT_MASK`) bekommen, übernommen vom GeoWeihnacht-Logo, dessen Farb-Ebene byte-identisch zum bisherigen Fahrschule-Logo ist; kein Logo-Pixel wurde geändert, ohne Maske malte GEOS den grauen Bildhintergrund (Farbindex 7) als Quadrat mit. Sonst unverändert.

Version 1.0.2 (28. Dezember 2026): Im Info-Fenster steht jetzt „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“; sonst unverändert.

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

`fertig/fahrsc.geo` (78.860 Byte) in den Ordner `WORLD` kopieren und
**Fahrschule** öffnen. `fahrscec.geo` (86.084 Byte) ist die
Fehlerprüf-Version – nur eine der beiden Fassungen nach `WORLD`.
Dazu `fertig/FAHRH.000` („Fahrschule Hilfe“, 16.440 Byte) nach
`USERDATA\HELP` kopieren, sonst bleiben F1 und Fragezeichen ohne Hilfe.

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

## F1-Hilfe (1.0.1, 25. Dezember 2026)

Aus `hilfe/fahrschule.txt` wurde die compilierte Hilfedatei
`fertig/FAHRH.000` („Fahrschule Hilfe“, 16.440 Byte) erzeugt
(mit `tools/hilfe.py`; Inhaltsverzeichnis mit blauen Pfeilen). Sie gehört nach
`USERDATA\HELP`; nur eine Sprachfassung mit demselben Langnamen
darf dort liegen.

In 1.0 löste F1 die Hilfe noch selbst per
`HelpSendHelpNotification()` mit den String-Literalen `"TOC"` und
`HELP_FILE` aus dem beweglichen, verwerfbaren LogicCode-Segment
aus. Diese Routine alloziert zuerst ihren Benachrichtigungs-Block
– bewegliche Ressourcen können dabei wandern – und kopiert die
Texte erst danach über die alten Zeiger. So stürzte F1 bei
GeoWeihnacht 1.3 mit KR-09 ab, sobald die Hilfedatei installiert
war; bei Fahrschule 1.0 war F1 einmal mit KR-09 abgestürzt, sonst
wirkungslos. 1.0.1 übergibt keine Textzeiger mehr: `HandleKey`
meldet F1 als unbehandelt, `MSG_META_KBD_CHAR` reicht die Taste
per `MSG_META_FUP_KBD_CHAR` an die Oberfläche weiter, und die
öffnet die Hilfe über `ATTR_GEN_HELP_FILE` (Programmobjekt) und
`ATTR_GEN_HELP_CONTEXT "TOC"` (Hauptfenster) – derselbe Weg wie
der Fragezeichen-Knopf, kein Doppel-Öffnen.

Geprüft in FreeGEOS unter Basebox (800 × 600, Hilfe in
`USERDATA\HELP`, normale und EC-Fassung, beide Builds 0 Warnungen/
0 Fehler): F1 in der Übersicht und mitten in einer Frage öffnet
die Hilfe (TOC), Contents zeigt dieselbe Seite (ein Thema),
schließen, „?“ öffnet dieselbe Hilfe; danach Lernen-Frage
beantwortet und geprüft („Richtig!“ mit Erklärung), Info
„Version 1.0.1“ mit ESC geschlossen (`bilder/hilfe-f1.png`,
farbkorrigiert). Noch nicht hochgeladen, Retest auf dem
Zielsystem steht aus; Testschritte in `TESTEN.TXT`.
