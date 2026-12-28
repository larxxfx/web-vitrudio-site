# 01 · Designprozess – 7 Schritte

Angelehnt an den Ablauf „Grill → Brief → IA → Tokens → Tasks → Design → Review“ (J. Oczkowski), übertragen auf Print und Editorial.

Kein Schritt wird übersprungen, nur **verkürzt**, wenn Informationen schon vorliegen – dann wird genannt, woher sie stammen. Kann Claude Dateien anlegen, entsteht je Schritt eine kurze Datei im Projektordner (`_prozess/1-grill.md` … `_prozess/7-review.md`); sonst steht das Ergebnis im Gespräch.

| # | Schritt | Ergebnis |
|---|---|---|
| 1 | Grill | geklärte Anforderungen, vom Nutzer bestätigt |
| 2 | Briefing | Ziel, Leseart, Ton, Richtung, Muss/Kann/Nicht |
| 3 | Inhaltsarchitektur | Seiten-/Panelplan, Hierarchie, Textmengen, Bildplan |
| 4 | Design-System | Kundensystem oder neue Tokens (siehe `07`) |
| 5 | Bauplan | Reihenfolge der Arbeiten mit Status |
| 6 | Gestaltung | Entwurf im Werkzeug, Vorschau |
| 7 | Review | Meister-Kritik, Regelprüfung, Preflight, Korrekturen |

---

## 1 · Grill – Anforderungen stressen

Frage für Frage, als Entscheidungsbaum statt Fragebogen. Pflichtpunkte:

- **Zweck:** Was soll nach dem Lesen passieren? Eine konkrete Handlung (anrufen, buchen, Termin merken, unterschreiben).
- **Zielgruppe und Situation:** Wer hält es wo in der Hand (Messe, Praxis, Briefkasten, Wand im Flur)? Wie lange? Aus welcher Entfernung?
- **Produkt und Technik:** Format, Falz oder Bindung, Seitenzahl, Papier (gestrichen/ungestrichen, Grammatur), Auflage, Veredelung, Druckerei **mit Datenblatt**, Termin.
- **Medium:** nur Print · nur Screen · beides → entscheidet über CMYK oder RGB (`04`).
- **Inhalt:** Welche Texte, Bilder, Logos liegen vor? Wer liefert was bis wann? Welche Pflichtangaben?
- **Grenzfälle:** Was, wenn der Text zu lang ist? Mehrsprachigkeit? Varianten für andere Formate oder Zielgruppen?

Ende: Zusammenfassung zurückspiegeln und bestätigen lassen.

## 2 · Briefing

- Kommunikationsziel in **einem Satz**, Kernbotschaft in **sieben Wörtern**.
- **Leseart** festlegen (Tabelle in `02`, Abschnitt A). Bei gemischten Produkten je Bereich (Titel inszenierend, Innenteil informierend, Preisliste konsultierend).
- Tonalität als **Gegensatzpaare**, z. B. „seriös ≠ steril“, „warm ≠ verspielt“ – aus dem Kundensystem übernehmen, wenn vorhanden.
- **Richtung:** 2–3 Linsen aus `03`, z. B. „Müller-Brockmann-Raster, Fleckhaus-Bildführung, Hara-Weißraum“.
- **Muss / Kann / Nicht:** harte Vorgaben, Wünsche, Tabus.
- **Gestaltungsspielraum** 1–10 und **Informationsdichte** 1–10.

## 3 · Inhaltsarchitektur

- Seiten- bzw. Panelplan mit **Lesereihenfolge** (Falzflyer: Titel → erste Innenansicht beim Aufklappen → Innenseiten → Rückseite).
- Je Seite **eine** Hauptaussage, Hierarchie in höchstens drei Stufen plus Fußnote.
- **Textmengen rechnen:** Zeilen × Zeichen je Zeile im Raster gegen die gelieferte Zeichenzahl. Überhang sofort melden: kürzen oder Seite ergänzen, **nie Schrift verkleinern**.
- **Bildplan:** welches Bild wohin, Format (1:√2, 3:2, 4:5, 1:1), Rolle (Einstieg, Beleg, Atmosphäre).

## 4 · Design-System

- Kundensystem vorhanden → **übernehmen**, nur Lücken ergänzen (z. B. CMYK-Werte, Printraster) und die Ergänzungen kennzeichnen.
- Sonst neu anlegen nach `07`: Grundlinie und Raster, Gradskala (bis 8 Grade, je Seite 3), Farbpalette mit **CMYK-Werten**, Radien, Linienstärken, Bildformate.
- Farben immer auch maschinenlesbar festhalten (`farben.json`, Schema in `07`).

## 5 · Bauplan

Reihenfolge: Dokument und Raster → Musterseiten → Farbfelder und Formate → Bilder platzieren → Text setzen → Feinsatz (Umbrüche, Trennungen) → Review → Preflight → Export. Jede Aufgabe mit Status (offen / läuft / fertig) und wer liefert.

## 6 · Gestaltung

- Werkzeug nach `06` wählen bzw. das Werkzeug des Nutzers verwenden.
- Immer mit echten Absatz-, Zeichen- und Objektformaten, benannten CMYK-Farbfeldern, Ebenen und Grundlinienraster arbeiten – auch im Entwurf.
- Vor der Freigabe eine **Vorschau** zeigen (PNG/JPG oder PDF), nie nur beschreiben.
- Bei mehreren Richtungen höchstens drei Varianten, jede mit einem Satz Begründung aus dem Briefing.

## 7 · Review

Drei Durchgänge:

1. **Meister-Kritik:** alle ★-Linsen aus `03` plus 1–3 zum Produkt passende. Je Linse: Befund → Muss/Soll → Maßnahme.
2. **Regelprüfung:** `02`–`05` und Projekt-System Punkt für Punkt; jeder Verstoß mit Seite und Element.
3. **Technik:** Preflight-Liste aus `04`, Vorschau neben Entwurf bzw. Referenz.

Protokollform:

```
Linse · Befund · Muss/Soll · Maßnahme · erledigt
Müller-Brockmann · Preiskarte 1,2 mm neben Modulkante · Muss · auf Spalte 2 setzen · ✓
Rams · Rahmen um Kontaktblock ohne Funktion · Soll · Rahmen entfernen, Weißraum · ✓
```

Erst wenn alle Muss-Befunde behoben sind: Nutzer informieren. Druck-PDF erst nach Freigabe.
