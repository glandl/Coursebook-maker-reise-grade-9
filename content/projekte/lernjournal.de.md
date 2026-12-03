+++
title = "Lernjournal"
weight = 5
+++

Das Lernjournal begleitet dich durch das ganze Jahr. Es ist dein Gedächtnis, dein Nachweis und später das Material für dein Web-Portfolio in P5. Es lebt als **Markdown-Dateien in deinem eigenen GitHub-Repository**. Jeder Eintrag ist ein Commit, deine Lehrkraft sieht den Fortschritt laufend, nicht erst am Projektende.

## Aufbau des Repositorys

```
lernjournal/
├── README.md              ← Name, Klasse, Links zu deinen Einträgen
├── p1/
│   ├── woche-20260914.md  ← ein Eintrag pro Doppelstunde, benannt nach ihrem Datum
│   ├── woche-20260921.md
│   ├── erweiterung-gehaeuse.md ← Themendatei, wächst über mehrere Stunden
│   └── …
├── p2/ … p5/
├── selbstlernen/
│   └── datenstrukturen.md ← Journalaufträge aus den Lernpfaden
└── images/                ← Screenshots und Fotos
```

Wie du das Repository anlegst und Dateien im Browser bearbeitest, steht unter [Git & GitHub]({{% relref "werkzeuge/git-github" %}}). Die Schreibweise erklärt der [Markdown-Spickzettel]({{% relref "werkzeuge/markdown" %}}).

## Dateinamen

Ein Eintrag heißt nach dem **Datum der Doppelstunde**, nicht nach einer Wochennummer. Das Datum steht an der Tafel, niemand muss Wochen zählen, und die Dateien sortieren sich von selbst richtig.

| Was | Name | Beispiel |
|-----|------|----------|
| Eintrag zu einer Doppelstunde | `p<Projekt>/woche-JJJJMMTT.md` | `p2/woche-20270119.md` |
| Themendatei (Lernpfad, Erweiterung) | Name des Themas | `selbstlernen/datenstrukturen.md`, `p1/erweiterung-gehaeuse.md` |
| Bild | `images/p<Projekt>-JJJJMMTT-<was>.<endung>` | `images/p2-20270119-ampel.jpg` |
| Commit-Nachricht | `P<Projekt> JJJJ-MM-TT: <was>` | `P2 2027-01-19: Eintrag und Foto` |

- Es gilt **immer das Datum der Doppelstunde**, auch wenn du den Eintrag erst zu Hause fertig schreibst. Was du in derselben Woche nachträgst, kommt in **dieselbe Datei**.
- Die **erste Zeile** eines Eintrags nennt Projekt, Datum und das Thema der Buchseite, die **zweite Zeile** verlinkt die Buchseite. So sieht man sofort, zu welcher Woche im Buch der Eintrag gehört:

```markdown
# P2 · 2027-01-19 · Löten
Buchseite: [Woche 3 · Löten](https://…)
```

{{% notice style="note" title="Ältere Einträge" %}}
Hast du in P1 schon Dateien wie `p1/woche-01.md`? Die bleiben, wie sie sind. Neue Einträge bekommen das Datum.
{{% /notice %}}

## Was hinein kommt

- **Ein Eintrag pro Woche** (Pflicht): Was habe ich gemacht, was hat funktioniert, wo bin ich hängen geblieben, was nehme ich mir vor?
- **Journalaufträge** aus den Projektwochen und den [Selbstlern-Lernpfaden]({{% relref "selbstlernen" %}}), jeweils mit Nummer und Titel als Überschrift.
- **Belege:** Screenshots, Fotos vom Aufbau, Code-Ausschnitte, Skizzen, Zustandsdiagramme.
- **Quellen:** Links, die dir geholfen haben, mit einem Satz, was du daraus mitgenommen hast.

## Vorlage für einen Wocheneintrag

Datei `p1/woche-20260921.md` (Doppelstunde am 21. September 2026):

```markdown
# P1 · 2026-09-21 · Team, Anforderungen, Kanban
Buchseite: [Woche 2 · Team, Anforderungen, Kanban]({{% ref "projekte/p1-code-gadget/woche-02-anforderungen" %}})

## Gemacht
- …

## Geklappt
- …

## Hängen geblieben
- …

## Nächster Schritt
- …

## Belege
![Screenshot schalter.py](../images/p1-20260921-schalter.png)

## Quellen
- [Thonny-Anleitung](…) – hat mir beim Stopp-Button geholfen
```

## Wenn du nicht da warst

Auch für eine Doppelstunde, in der du **gefehlt** hast, legst du einen Eintrag an, mit Datum und Buchseite wie immer. Mehr als dieser Satz muss nicht hinein:

```markdown
# P2 · 2027-01-19 · Löten
Buchseite: [Woche 3 · Löten](https://…)

Nicht anwesend.
```

- **Keinen Grund angeben.** Warum du gefehlt hast, geht niemanden im Journal etwas an. Die Entschuldigung läuft wie immer über die Schule.
- Commit-Nachricht `P2 2027-01-19: nicht anwesend`, bis zum Ende der Woche, wie jeder andere Eintrag.
- Den Journalauftrag dieser Stunde musst du **nicht** nachholen. Wenn du trotzdem etwas dazu schreibst, kommt es in dieselbe Datei.
- Fällt die Stunde **für die ganze Klasse** aus (Schulveranstaltung, Ferien, Supplierung ohne Unterricht), gibt es **keinen** Eintrag: Pro Doppelstunde, die stattgefunden hat, gibt es genau einen.

## Regeln

1. **Commit spätestens am Ende jeder Unterrichtswoche.** Die Commit-Nachricht sagt, was du geändert hast, z. B. `P1 2026-09-21: Eintrag und Screenshot`.
2. **Lieber kurz und ehrlich als lang und schön.** Drei Sätze pro Abschnitt reichen.
3. **Belege im Ordner `images/`** ablegen, nicht verlinkt von fremden Diensten.
4. **Keine fremden Daten:** keine Fotos von Mitschüler:innen ohne Zustimmung, keine Passwörter, keine privaten Adressen. Das Repository ist privat, aber trotzdem.

## Wann wird es angeschaut?

- **Laufend** über die Commit-Historie. Deine Lehrkraft sieht, wann du was geschrieben hast.
- Kurz bei jedem **Sprint-Review** (Zwischenpräsentation) im Team.
- Vollständig bei der **Journal-Abgabe** am Ende jedes Projekts. Abgabe heißt: der letzte Commit ist drin, es wird nichts eingesammelt.
- Die Journalaufträge aus den Selbstlern-Lernpfaden zählen als Nachweis, dass du den Lernpfad bearbeitet hast.

{{% notice style="tip" title="Warum das nicht lästig, sondern nützlich ist" %}}
Wer das Journal ehrlich führt, findet die Lösung vom letzten Mal in 30 Sekunden wieder, kann in der Retrospektive konkret sagen, was sich ändern soll, und hat für das Web-Portfolio in P5 den ganzen Inhalt schon fertig. Und die Commit-Historie zeigt dir selbst, wie viel du in einem Jahr geschafft hast.
{{% /notice %}}
