# 04 · Farbe & Druckvorstufe (gilt immer, wenn gedruckt wird)

Programmspezifische Einstellungen (wo man was einstellt) stehen in `06`. Hier steht, **was** richtig ist.

## 1 · Farbmodus – harte Regel

| Produkt | Modus |
|---|---|
| wird gedruckt **oder könnte gedruckt werden** | **CMYK** – Dokumentprofil, Farbfelder, Verläufe, Transparenzfüllraum |
| ausschließlich digital (Screen-PDF, Social Media, Präsentation am Bildschirm) | RGB (sRGB IEC 61966-2.1) |

Im Zweifel **CMYK**. Ein Screen-PDF lässt sich später aus dem CMYK-Dokument erzeugen – umgekehrt nicht verlustfrei.

## 2 · Farbprofile (ECI / ISO 12647-2) – Europa

| Druckbedingung | Profil | Charakterisierung |
|---|---|---|
| Bogenoffset, gestrichen (Bilderdruck, Premium) | **PSO Coated v3** | FOGRA51 |
| Bogenoffset, ungestrichen / Natur / Recycling | **PSO Uncoated v3 (FOGRA52)** | FOGRA52 |
| Druckbedingung noch unbekannt, Austausch zwischen Dienstleistern | **eciCMYK v2** | FOGRA59 |
| RGB-Arbeitsfarbraum für Bilddaten | **eciRGB v2** (oder sRGB für reine Screen-Produkte) | – |

- Welches Profil gilt, entscheidet das **Datenblatt der Druckerei**. Ohne Datenblatt nach Papier: gestrichen → PSO Coated v3, ungestrichen → PSO Uncoated v3.
- Profile kostenlos bei der European Color Initiative (eci.org → Downloads); vor jedem größeren Projekt prüfen, ob es neuere Stände gibt.
- Außerhalb Europas: Profil der Druckerei bzw. regionalen Standard verwenden (USA meist GRACoL/SWOP, Japan Japan Color).
- **Einbetten:** Das Dokumentprofil wird im Dokument zugewiesen und beim Export als **PDF/X-4-Ausgabeintention** eingebettet. Bildprofile bleiben erhalten.

## 3 · RGB → CMYK (Muss)

- Jede Farbe aus einem Entwurf (HEX/RGB/RGBA) wird als **benanntes CMYK-Prozessfarbfeld** angelegt.
- **Quelle der CMYK-Werte**, in dieser Reihenfolge:
  1. CMYK-Wert aus dem **Projekt-Design-System** (`farben.json`, siehe `07`) – vom Kunden freigegeben.
  2. Sonst **Umrechnung mit dem Dokumentprofil** (farbmetrisch relativ, Tiefenkompensierung), Werte auf ganze Prozent runden.
  3. Umgerechnete Werte dem Nutzer nennen und ins Projekt-System übernehmen.
- **RGBA (Transparenz):** Farbe als CMYK-Farbfeld plus Deckkraft im Objekt – nie als „hellere Mischfarbe“ vorrechnen.
- **Text-Schwarz und dunkle Grautöne** für Text unter 12 pt: **nur K** (Text 0/0/0/100, Grau z. B. 0/0/0/70) – nie aus vier Farben gemischt (Passerprobleme).
- **Tiefschwarz** für große Flächen: 40/30/30/100. Nie für Text.
- **Papierweiß wird nicht gedruckt:** Hintergrundflächen, die im Entwurf nur die Papierfarbe simulieren, entfallen; Weiß im Druck = Farbfeld „Papier“ bzw. keine Farbe.
- **Hauchtöne unter 5 %** je Kanal vermeiden (reißen im Druck ab) – auf 0 oder ≥ 5 % setzen.
- Bilder: RGB-Bilder dürfen verknüpft bleiben, wenn das Programm beim PDF/X-4-Export ins Zielprofil konvertiert. Bei kritischen Bildern (Hauttöne, Markenfarben im Bild) Softproof prüfen.

## 4 · Farbauftrag & Linien

- Gesamtfarbauftrag max. **300 %** (PSO Coated v3), **260–280 %** ungestrichen – Datenblatt gewinnt.
- Weiß nie überdruckend; 100 % Schwarz in Text überdruckend.
- Haarlinien ≥ 0,25 pt nur einfarbig; negativ oder mehrfarbig ≥ 0,5 pt.
- Sonderfarben (Pantone, HKS) nur, wenn wirklich als Sonderfarbe gedruckt wird; sonst in CMYK umwandeln.

## 5 · Dokument-Setup Druck

- Beschnitt laut Datenblatt (ohne Angabe 3 mm), Sicherheitsabstand zum Endformat 4 mm (Falzprodukte: je Panel).
- Transparenzfüllraum CMYK, Dokumentprofil nach Abschnitt 2, eingebettete Profile beibehalten.
- Ebenen: Hintergrund · Inhalt · Text · Info (nicht druckend) · ggf. Stanze / Lack (als Sonderfarbe, überdruckend).

## 6 · Preflight (vor jeder Freigabe)

- [ ] Kein Übersatz; alle Schriften vorhanden und eingebettet, keine Ersatzschrift
- [ ] Bilder verknüpft, aktuell, ≥ 300 ppi effektiv
- [ ] **Keine RGB- oder LAB-Farbfelder** im Druckdokument; Verläufe aus CMYK-Feldern
- [ ] Text unter 12 pt einfarbig (K oder Vollton), keine Passermarken-Farbe
- [ ] Farbauftrag ≤ Grenzwert (Separationsvorschau bzw. Farbauftragsanzeige)
- [ ] Randabfallende Elemente bis zur Beschnittkante; nichts Wichtiges außerhalb des Sicherheitsabstands
- [ ] Falz- und Bindungsmaße laut Datenblatt; nichts über Falz oder Bund
- [ ] Kein Text ohne Absatzformat, keine lokalen Abweichungen
- [ ] Rechtschreibung, Pflichtangaben, Preise und Termine gegengelesen (vier Augen)
- [ ] Ausdruck in 100 % Originalgröße (bei Falzprodukten gefaltet) geprüft

## 7 · Export

| Zweck | Einstellung |
|---|---|
| **Druck** | **PDF/X-4**, Ausgabeintention = Dokumentprofil (eingebettet), Beschnitt aus dem Dokument, Schnittmarken nur auf Wunsch der Druckerei, Schriften eingebettet, Transparenz live |
| Druck (ältere Workflows) | PDF/X-1a nur auf ausdrücklichen Wunsch der Druckerei |
| **Screen** | PDF in sRGB, ≈ 150 ppi, ohne Beschnitt und Marken |
| Weitergabe | Paket mit Dokument, verknüpften Bildern und Schriften (Lizenz beachten) |

Dateinamen: `Kunde_Projekt_druck_v01.pdf` · `Kunde_Projekt_screen_v01.pdf`.
