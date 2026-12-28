# 07 · Vorlage Projekt-Design-System

Das Projekt-Design-System hält fest, was für **einen Kunden bzw. ein Projekt** gilt – innerhalb der Grundregeln. Es darf sie verschärfen, nicht aufweichen. Abweichungen, die der Nutzer bewusst entschieden hat, stehen unter „Entscheidungen“.

Ablage: im Projektordner des Nutzers (z. B. `design-system.md` und `farben.json`), nicht im Skill.

---

```markdown
# Design-System <Kunde / Projekt>

Stand: <Datum> · Quelle: <Kunden-Styleguide, Entwurf, eigene Ableitung>

## Marke
- Kernbotschaft (7 Wörter):
- Ton als Gegensatzpaare: <seriös ≠ steril>, <…>
- Leitende Meister-Linsen: <z. B. Aicher-System, Hara-Weißraum>
- Tabus:

## Schrift
- Familie(n): <Name, Lizenz, Bezugsquelle>
- Schnitte: <Regular, Italic, SemiBold>
- Gradskala (pt, Faktor ≈ 1,5): <6,5 · 8,5 · 13 · 20 · 30 · 45 …>
- Grundschrift / Zeilenabstand: <8,5/11 pt>
- Ziffern: <proportional / Tabelle / Mediäval>
- Sprache und Konventionen: <Deutsch, „…“, Genderzeichen ja/nein>

## Raster
- Grundlinie B: <11 pt>
- Formate mit Rändern und Spalten: <A5: 10/10/12/17,5 mm, 6 × 6>

## Farbe
- Akzentfarbe: <Name>, Rolle: <Handlungsfläche>
- Profil / Druckbedingung: <PSO Uncoated v3>
- Vollständige Werte in `farben.json`

## Formen, Linien, Bild
- Radien: <0 / 1,5 / 3 mm>
- Linien: <0,25 / 0,5 / 1 pt>
- Bildsprache: <dokumentarisch, natürliches Licht, keine Stockklischees>
- Bildformate: <1:√2, 3:2, 4:5, 1:1>

## Druckerei
- Name, Datenblatt (Link/Datei), Beschnitt, Einklappseite, Farbauftrag

## Entscheidungen
| Datum | Konflikt | Entscheidung | gilt dauerhaft? |
|---|---|---|---|
```

---

## `farben.json` – Schema

```json
{
  "profil": "PSO Uncoated v3 (FOGRA52)",
  "farben": [
    {
      "name": "Akzent",
      "rolle": "Handlungsfläche, Auszeichnung",
      "cmyk": [90, 55, 10, 30],
      "hex": "#1F4E79",
      "quelle": "Kunde freigegeben | umgerechnet am <Datum>",
      "hinweis": "nicht für Text unter 12 pt"
    },
    {
      "name": "Text",
      "rolle": "Fließtext",
      "cmyk": [0, 0, 0, 100],
      "hex": "#1D1D1B",
      "quelle": "Grundregel 04"
    }
  ]
}
```

- `cmyk` in ganzen Prozent, Hauchtöne unter 5 % vermeiden.
- `quelle` sagt, ob der Kunde den Wert freigegeben hat oder ob er umgerechnet wurde – umgerechnete Werte vor dem Druck freigeben lassen.
- Ein Farbfeld je Rolle; keine Farbe ohne Rolle.
