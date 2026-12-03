+++
title = "Woche 4 · Onshape, Gehäuse-Design, Testdruck"
weight = 4
+++

**Heute:** Anders als in P1 ist das Gehäuse in P2 für **alle** Teams **Pflicht**. Die ganze Klasse konstruiert heute gemeinsam in **Onshape**, mit Unterstützung von Teams, die die P1-Erweiterung "Gehäuse" schon gemacht haben.

{{% notice style="info" title="Was du am Ende der Stunde hast" %}}
- Eure Platine (Ampel + SCD41 + Pico) ist mit dem Messschieber vermessen.
- Ein Onshape-Dokument mit einem Unterteil, aufgebaut aus **Variablen**.
- Öffnungen für die Ampel, den Sensor und das USB-Kabel, sowie Löcher für die Wandmontage.
- Ein Testdruck der kritischsten Stelle ist exportiert und der Lehrkraft übergeben.
{{% /notice %}}

## 1. Gruppenpuzzle: Expert:innen aus P1 (10 min)

Wer in P1 die Erweiterung "Gehäuse" gemacht hat, setzt sich zu einem Team, das noch keine Onshape-Erfahrung hat (eine Expertin oder ein Experte pro Team, wo möglich). Expert:innen helfen heute vor allem bei Variablen, Shell und Öffnungen — sie konstruieren **nicht** für das andere Team, sondern zeigen, wie es geht.

## 2. Drei feste Gehäuse-Stories (10 min)

Anders als in P1 sind die Gehäuse-Stories für den Messknoten **nicht frei wählbar** (ihr habt sie schon in Woche 1 in `ANFORDERUNGEN.md` eingetragen, M1–M3). Eine Ergänzung kommt heute dazu, weil ihr jetzt wisst, wie der Sensor funktioniert:

```markdown
### M4 · Luft erreicht den Sensor, Wärme bleibt draußen (Muss)
Als Messknoten möchte ich Raumluft messen, nicht die Abwärme der eigenen Elektronik,
damit die Werte stimmen.
- [ ] Der SCD41 hat eigene Lüftungsschlitze, getrennt von der Pico.
- [ ] Zwischen SCD41 und Pico liegt mindestens 1 cm Abstand oder ein Steg.
```

Pico und WLAN-Chip werden im Betrieb spürbar warm. Sitzt der SCD41 zu nahe daran, misst er die **Elektronik**, nicht den Raum — ein klassischer Fehler bei selbstgebauten Messgeräten.

## 3. Vermessen (15 min)

Mit dem **Messschieber** vermesst ihr eure gelötete Platine (aus Woche 3), den SCD41 und die Pico, und tragt es in `gehaeuse/MASSE.md` ein (gleiche Vorlage wie in der [P1-Erweiterung]({{% relref "projekte/p1-code-gadget/erweiterung-gehaeuse" %}}#stufe-2--messen)):

```markdown
| Teil | Länge | Breite | Höhe | Notiz |
|------|-------|--------|------|-------|
| Lochrasterplatine mit Ampel-LEDs | | | | höchstes Bauteil? |
| SCD41-Breakout | | | | braucht Lüftungsschlitze |
| Pico 2 W | 51 | 21 | | Befestigungslöcher ⌀ 2,1 mm |
| Platz für Jumperkabel Pico↔SCD41 | | | | 4 Kabel, mehr Platz als gedacht |

| Öffnung | Seite | Abstand vom linken Rand | Abstand vom Boden | Größe |
|---------|-------|-------------------------|-------------------|-------|
| Ampel (3 LEDs sichtbar) | vorne | | | |
| Lüftungsschlitze SCD41 | oben/seitlich | | | mehrere kleine, kein großes Loch |
| USB | unten | | | |
| Wandmontage (2 Löcher) | hinten | | | für Schraube/Dübel |
```

## 4. Konstruieren (45 min)

Arbeitet, wer es noch nicht kennt, kurz die [Onshape-Anleitung]({{% relref "werkzeuge/onshape" %}}) Teile 1–6 mit der Expertin oder dem Experten durch, dann:

1. **Dokument anlegen:** `<Team-Kürzel>-gehaeuse` (z. B. `265a-team-03-gehaeuse`), Lehrkraft einladen.
2. **Variablen** aus eurer Maßtabelle: `innen_l`, `innen_b`, `innen_h`, `wand`, `spiel`.
3. **Box, Shell**, dann die drei Öffnungen aus Teil 3: Ampel-Sichtfenster, Lüftungsschlitze (mehrere kleine Löcher statt eines großen — das hält das Gehäuse steifer), USB-Durchführung.
4. **Zwei Löcher für die Wandmontage** auf der Rückseite, Abstand passend zu Dübel oder Schraube.
5. Einen **Steg oder Abstandshalter** zwischen Pico und SCD41-Bereich (M4).

**Prüfstein wie in P1:** Ändert testweise `innen_l` um 10 mm. Wandert alles mit? Hängt noch eine feste Zahl irgendwo, findet ihr sie so.

Einen **Deckel** baut ihr erst nächste Woche — heute reicht das Unterteil mit allen Öffnungen, das ist die kritischere Hälfte.

## 5. Testdruck (10 min)

Druckt wie in P1 nur die **kritischste Stelle** — bei den meisten Teams ist das die Ecke mit Lüftungsschlitzen **und** USB-Öffnung, weil sich dort am meisten Geometrie drängt.

1. Part Studio duplizieren, mit **Extrude, Remove** alles bis auf die kritische Ecke wegschneiden.
2. Als `gehaeuse/test-<stelle>.stl` exportieren, committen, der Lehrkraft Bescheid geben.

## 6. Journalauftrag 4 (5 min, Rest zu Hause)

{{% notice style="primary" title="Journalauftrag 4 · Vom Maß zum Modell" icon="book" %}}
```markdown
# P2 · <Datum> · Onshape, Gehäuse-Design
Buchseite: [Woche 4 · Onshape, Gehäuse-Design, Testdruck]({{% ref "projekte/p2-raumklima/woche-04-gehaeuse-design" %}})

## Variable statt Zahl
Eine Variable aus eurem Modell und wofür sie steht.

## M4: Luft und Wärme
Wie habt ihr Lüftungsschlitze und Abstand zur Pico gelöst?

## Expert:in oder Anfänger:in
Was hast du heute von/an die andere Rolle im Gruppenpuzzle gelernt oder weitergegeben?
```
{{% /notice %}}

Commit-Nachricht: `P2 <Datum>: Gehäuse-Unterteil, Testdruck`.

## Quiz

{{< quiz title="Quiz · Woche 4 (P2)" >}}
{{< question correct="3" >}}
Warum ist das Gehäuse in P2 für alle Teams Pflicht, in P1 aber nur eine optionale Erweiterung?
---
Weil Onshape in P1 noch nicht verfügbar war.
Weil in P1 kein Platz für ein Gehäuse war.
Weil jeder Messknoten an der Wand hängt und Sensor sowie Ampel schützen und zeigen muss, nicht nur ein Extra für schnelle Teams ist.
Weil die Lehrkraft das Gehäuse in P1 einfach vergessen hat.
---
Im Gadget aus P1 bleibt alles auf dem Tisch. Der Messknoten hängt dauerhaft im Klassenzimmer, dafür braucht er einen festen, sicheren Platz.
{{< /question >}}
{{< question correct="1" >}}
Warum braucht der SCD41 im Gehäuse Abstand zur Pico (Story M4)?
---
Die Pico wird im Betrieb warm, und der Sensor würde sonst die Elektronik statt die Raumluft messen.
Die Pico stört das WLAN-Signal des Sensors.
Ohne Abstand passt die Lochrasterplatine nicht ins Gehäuse.
Der SCD41 braucht Platz für ein Display.
---
Wärme in unmittelbarer Nähe verfälscht die Temperatur- und damit auch die CO₂-Messung.
{{< /question >}}
{{< question correct="4" >}}
Wozu dient der Testdruck nur der kritischsten Ecke, statt gleich das ganze Gehäuse zu drucken?
---
Ein ganzer Druck ist technisch nicht möglich.
Die Lehrkraft erlaubt nur kleine Drucke.
Kleinere Drucke brauchen weniger Lizenzgebühren.
Ein ganzer Druck dauert über eine Stunde — passt die kritischste Stelle nicht, war die Zeit sonst umsonst.
---
Dasselbe Prinzip wie in der P1-Erweiterung: zuerst die riskanteste Geometrie testen, dann erst den vollen Druck starten.
{{< /question >}}
{{< /quiz >}}

## Bis nächste Woche

- Journalauftrag 4 committen, `MASSE.md` und das Onshape-Dokument aufräumen.
- Testdruck abholen, prüfen, bei Bedarf Variable anpassen (nicht neu zeichnen).
- Nächste Woche: Deckel konstruieren, Enddruck, Einbau, Messknoten aufhängen.
