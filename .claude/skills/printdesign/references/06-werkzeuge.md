# 06 · Werkzeuge – die Regeln im jeweiligen Programm umsetzen

Die Regeln aus `02`–`05` gelten überall. Diese Datei sagt, wo man sie im Werkzeug einstellt und wo ein Werkzeug an Grenzen stößt. Menüpfade ändern sich zwischen Versionen – im Zweifel die Hilfe des Programms prüfen und dem Nutzer den tatsächlichen Weg nennen.

## Welches Werkzeug wofür

| Werkzeug | Stärke | Grenze |
|---|---|---|
| **Adobe InDesign** | Mehrseitiges, Editorial, Formate, Grundlinienraster, Preflight, PDF/X-4 | kostenpflichtig |
| **Affinity** (Layout bzw. Publisher) | Mehrseitiges, CMYK, Grundlinienraster, PDF/X-4 | weniger Automatisierung, kleineres Ökosystem |
| **Adobe Illustrator** | Einzelseiten: Plakat, Visitenkarte, Logo, Infografik | kein echtes Grundlinienraster, nicht für Mehrseitiges |
| **Scribus** | kostenlos, Open Source, CMYK mit Farbmanagement, PDF/X | Bedienung sperriger, Satzqualität unter InDesign |
| **HTML/CSS → PDF** | schnelle, präzise Entwürfe in Endgröße; automatisierbar | Browser-PDFs sind RGB – Druckdaten brauchen einen weiteren Schritt |
| **Claude Design, Canva, Figma** | Ideen, Varianten, Freigabe-Entwürfe | bildschirmorientiert (RGB), kein Grundlinienraster; finale Druckdaten meist woanders |

Arbeitet der Nutzer bereits in einem Programm, wird **dieses** verwendet. Empfehlung nur, wenn er fragt oder das Werkzeug das Ziel nicht erreichen kann.

---

## Adobe InDesign

- **Dokument:** Endformat, Ränder, Spalten und Spaltenabstand (= 1 B) beim Anlegen; Beschnitt nach Datenblatt.
- **Grundlinienraster:** Voreinstellungen → Raster: Einteilung = B, Anfang = oberer Satzspiegelrand, relativ zum oberen Rand. Fließtext-Absatzformat: „An Grundlinienraster ausrichten“.
- **Formate:** Absatz-, Zeichen-, Objekt- und Tabellenformate für alles; Musterseiten für Pagina und Kolumnentitel.
- **Farbe:** Bearbeiten → Farbeinstellungen bzw. Profile zuweisen (CMYK-Profil nach `04`); Farbfelder als benannte CMYK-Prozessfarben; Transparenzfüllraum CMYK.
- **Mikrotypografie:** Sprache im Absatzformat auf Deutsch (2006 Rechtschreibreform) stellen; Silbentrennung im Format einstellen; „Keine Umbrüche“ statt harter Umbrüche.
- **Prüfen:** Fenster → Ausgabe → Separationsvorschau (Farbauftrag), Preflight-Bedienfeld, Verknüpfungen (ppi effektiv).
- **Export:** Adobe PDF (Druck) mit Vorgabe PDF/X-4; Ausgabe → Ziel = Dokumentprofil.
- **Automatisierung:** Ist eine InDesign-Schnittstelle als Werkzeug verfügbar (z. B. ein MCP-Server mit Funktionen wie `get_document_info`, `list_styles`, `modify_paragraph_style`, `preflight_document`, `export_pdf`), zuerst lesen, dann über vorhandene Formate ändern statt neue Doppelformate anzulegen. Größere Umbauten auf einer Kopie (`_v02`).
- **Skript-Fallstricke (ExtendScript):** Mit Maßeinheit mm im Dokument Schriftgröße, Zeilenabstand und Linienstärke als String mit Einheit setzen (`"8.5pt"`); in `contents` steht `\r` für einen Absatz und `\n` für einen harten Zeilenumbruch; neue Rahmen ohne Kontur anlegen (`strokeColor = None`); installierte Profile über das Dokument abfragen, nicht über die Anwendung; generierte Skripte nur in ASCII; Skripte laufen nicht weiter, solange ein Dialog offen ist.

## Affinity (Layout-Studio bzw. Publisher)

- **Dokument:** beim Anlegen Farbformat **CMYK/8** und das Profil nach `04` wählen; Ränder, Spalten und Beschnitt im Dokument-Setup.
- **Grundlinienraster:** über den Grundlinienraster-Manager (Abstand = B, Start am oberen Rand); Fließtext-Absatzstil an Grundlinie ausrichten.
- **Formate:** Absatz- und Zeichenstile, Musterseiten (Master).
- **Prüfen:** Preflight-Bedienfeld; Farbauftrag über die Separationsansicht bzw. den Export-Preflight.
- **Export:** PDF mit Vorgabe **PDF/X-4**, Beschnitt einschließen, Profil = Dokumentprofil.
- **Automatisierung:** Steht eine Skript-Schnittstelle als Werkzeug bereit, zuerst die Dokumentstruktur lesen und vorhandene Stile ändern, statt Einzelobjekte lokal zu formatieren.

## Adobe Illustrator

- Nur für Einzelseiten. Dokumentfarbmodus **CMYK**, Profil nach `04`, Beschnitt beim Anlegen.
- Kein Grundlinienraster: Raster aus Hilfslinien bauen (Spalten, Module, Grundlinien-Hilfslinien im Abstand B).
- Absatz- und Zeichenformate trotzdem verwenden.
- Export: PDF mit Vorgabe PDF/X-4. Texte für den Druck nicht in Pfade umwandeln, wenn die Schrift eingebettet werden darf.

## Scribus (kostenlos)

- Farbmanagement in den Einstellungen aktivieren, CMYK-Profil nach `04` als Drucker- bzw. Ausgabeprofil.
- Grundlinienraster in den Dokumenteinstellungen (Hilfsmittel); Absatzstil „an Grundlinienraster ausrichten“.
- Absatz- und Zeichenstile, Musterseiten.
- Vor dem Export die eingebaute Preflight-Prüfung laufen lassen; Export als PDF/X (PDF/X-4, wenn die Version es anbietet, sonst X-3 oder X-1a nach Absprache mit der Druckerei).
- Automatisierung über die Python-Skriptschnittstelle.

## HTML/CSS → PDF

Sehr gut für **Entwürfe in exakter Endgröße** und für automatisierte Serien. Für **Druckdaten** einen der Wege unten wählen.

- **Aufbau:** je Seite bzw. Panel ein Element in Endgröße (`@page { size: 210mm 297mm; }`), Maße in mm und pt, Raster aus dem Design-System als CSS-Variablen, Schriften lokal einbinden (Lizenz prüfen).
- **Beschnitt und Marken:** mit Paged.js oder Prince über `@page { bleed: 3mm; marks: crop; }`; im reinen Browser das Format um den Beschnitt vergrößern.
- **Grundlinie:** Zeilenhöhe = B, alle vertikalen Abstände als Vielfache von B; Headlines so setzen, dass Block plus Abstand ganze Grundlinien ergibt.
- **Chromium/Puppeteer:** mit `--font-render-hinting=none` rendern, sonst läuft der Satz messbar schmaler als im DTP-Programm.
- **Farbe – die eigentliche Grenze:** Browser und die meisten HTML-zu-PDF-Werkzeuge erzeugen **RGB-PDFs**. Für Druckdaten:
  1. Werkzeug mit CMYK-Unterstützung nutzen (z. B. Prince mit `device-cmyk()`-Farben und PDF/X-Profil), **oder**
  2. das RGB-PDF mit dem Zielprofil nach CMYK konvertieren (z. B. Ghostscript mit Ausgabeprofil) und das Ergebnis im Preflight prüfen, **oder**
  3. den Entwurf als Vorlage in ein DTP-Programm übernehmen (InDesign, Affinity, Scribus) und dort final setzen.
  Dem Nutzer ehrlich sagen, welcher Weg genommen wurde und was ungeprüft ist.

## Claude Design, Canva, Figma

- Gut für Richtung, Varianten und Freigabe-Entwürfe. Trotzdem nach `02` gestalten: Raster als Hilfslinien bzw. Layout-Grids, Gradskala, eine Akzentfarbe.
- Farben von Anfang an mit ihren **CMYK-Werten** aus dem Projekt-System denken; RGB-Werte nur als Bildschirmentsprechung.
- Für Druckdaten in ein DTP-Programm übernehmen oder – falls das Werkzeug einen CMYK-PDF-Export anbietet – dessen Ergebnis wie jede fremde Datei mit dem Preflight aus `04` prüfen.
- Abweichungen des Entwurfs von den Grundregeln (z. B. 4+ Grade, zwei Handlungsflächen, dekorative Verläufe) im Review auflisten und Korrektur anbieten.

## Prüfen ohne Layoutprogramm

Für Reviews fremder PDFs (Modus C) reichen Kommandozeilenwerkzeuge, falls verfügbar:

- `pdfinfo` – Seitenformat, Seitenzahl, PDF-Version
- `pdffonts` – sind alle Schriften eingebettet?
- `pdfimages -list` – Bildauflösung (Spalten x-ppi / y-ppi) und Farbraum je Bild
- `pdftoppm -r 150` – Seiten als Bild rendern, um Raster, Weißraum und Hierarchie zu beurteilen
- Ghostscript mit Gerät `inkcov` – durchschnittliche Farbdeckung je Kanal und Seite (kein Ersatz für die Prüfung des maximalen Farbauftrags)

Echte PDF/X-Validierung leisten Acrobat Pro (Preflight) oder spezialisierte Preflight-Werkzeuge; das Ergebnis der Kommandozeile entsprechend als „Vorprüfung“ bezeichnen.
