+++
title = "Woche 5 · Enddruck, Einbau, Messknoten aufhängen"
weight = 5
+++

**Heute:** Der Deckel entsteht, das Gehäuse wird gedruckt, der Messknoten eingebaut — und am Ende hängt er **an der Wand** und sendet von dort.

{{% notice style="info" title="Was du am Ende der Stunde hast" %}}
- Euer Gehäuse hat ein Unterteil **und** einen Deckel, beide gedruckt.
- Ampel, SCD41 und Pico sind im Gehäuse eingebaut, das Testprotokoll ist **mit geschlossenem Gehäuse** wiederholt.
- Der Messknoten hängt an der Wand und sendet von dort aus Messwerte.
{{% /notice %}}

## 1. Stand-up (5 min)

Was fehlt noch bis zum Aufhängen: Deckel, Enddruck, Testprotokoll, Montagematerial?

## 2. Deckel konstruieren (20 min)

Im selben Onshape-Dokument wie letzte Woche:

1. Neue Skizze auf der Oberkante des Unterteils, Rechteck in **Außenmaßen**.
2. **Extrude** mit der Option **New** (nicht **Add**), damit ein zweites, eigenständiges Teil entsteht.
3. Ein schmaler **Rand** am Deckel, der mit `#spiel` Abstand ins Unterteil passt, damit er nicht verrutscht.
4. Passt der Testdruck aus Woche 4 nicht (zu eng, zu locker)? Jetzt die Variable anpassen, **bevor** der Enddruck startet.

## 3. Enddruck (10 min)

1. `gehaeuse/unterteil.stl` und `gehaeuse/deckel.stl` exportieren, committen.
2. Der Lehrkraft Bescheid geben — **ein Enddruck pro Team**. Braucht ihr einen weiteren, schreibt zuerst in `gehaeuse/README.md` unter **Änderungen**, was und warum.

Während der Druck läuft (dauert oft länger als die Stunde), macht ihr mit Teil 4 weiter.

## 4. Einbau und Testprotokoll (35 min)

1. Gelötete Platine (Ampel), SCD41 und Pico ins Gehäuse einsetzen. SCD41 so platzieren, dass die Lüftungsschlitze frei bleiben und nichts die Luftzirkulation blockiert.
2. Deckel schließen (Druck sollte abgeschlossen sein, sonst provisorisch mit dem Testdruck aus Woche 4 simulieren).
3. **Testprotokoll aus `TESTS.md` komplett wiederholen, diesmal mit geschlossenem Gehäuse:**

```markdown
| # | Ausgangszustand | Aktion | Erwartet | Beobachtet | ok? |
|---|-----------------|--------|----------|------------|-----|
| 1 | Gehäuse geschlossen, Raumluft | 1 Minute warten | Ampel zeigt Grün | | |
| 2 | wie 1 | in Richtung Lüftungsschlitz atmen | Ampel wechselt auf Gelb/Rot innerhalb 2 Min | | |
| 3 | Gehäuse geschlossen | USB-Kabel einstecken | lässt sich ohne Deckel abzunehmen einstecken | | |
| 4 | Gehäuse geschlossen, von der letzten Reihe aus | Ampel ansehen | alle drei Farben einzeln erkennbar | | |
```

Jedes ❌ wird eine Karte auf dem Kanban-Board — manche lassen sich noch heute beheben (z. B. Schlitz nachbohren), andere erst beim nächsten Druck.

## 5. Aufhängen (20 min)

Mit der Lehrkraft (und ggf. dem Hausmeister/der Hausmeisterin, je nach Schulregel):

1. **Wandmontage** mit Dübel/Schraube oder Klebestreifen laut Vorgabe der Lehrkraft, an der Stelle, die vorher mit der Schule abgestimmt wurde.
2. **USB-Netzteil** einstecken, Kabel so verlegen, dass niemand darüber stolpert.
3. Einmal beobachten: Zeigt die Ampel nach ein paar Minuten einen plausiblen Wert für diesen Raum?

{{% notice style="warning" title="Sicherheit beim Aufhängen" %}}
Bohren und Dübel setzen macht die Lehrkraft oder eine befugte Person, nicht die Schüler:innen eigenständig. Kabel nicht über Türrahmen oder Fluchtwege verlegen.
{{% /notice %}}

## 6. Server-Check (5 min)

Gemeinsam mit der Lehrkraft in Datasette: Kommen eure Messwerte seit dem Aufhängen **lückenlos** an? Steht der richtige Raumcode dabei?

## 7. Journalauftrag 5 (10 min)

{{% notice style="primary" title="Journalauftrag 5 · Der Messknoten hängt" icon="book" %}}
```markdown
# P2 · <Datum> · Montage
Buchseite: [Woche 5 · Enddruck, Einbau, Messknoten aufhängen]({{% ref "projekte/p2-raumklima/woche-05-montage" %}})

## Vom Steckbrett zum Gerät
Foto vorher (gelötete Platine offen) und nachher (geschlossenes Gehäuse an der Wand).

## Testprotokoll mit geschlossenem Gehäuse
Was ist anders als mit offenem Gehäuse? Welche ❌ musstet ihr beheben?

## Aufgehängt
Wo genau hängt euer Messknoten (Raumcode), und zeigt die Ampel einen plausiblen Wert?
```
{{% /notice %}}

Commit-Nachricht: `P2 <Datum>: Montage, Messknoten hängt`.

## Quiz

{{< quiz title="Quiz · Woche 5 (P2)" >}}
{{< question correct="2" >}}
Warum braucht der Deckel in Onshape **Extrude, New** statt **Extrude, Add**?
---
New ist schneller zu berechnen.
Add würde den Deckel mit dem Unterteil zu einem einzigen, untrennbaren Körper verschmelzen.
New erlaubt mehr Variablen.
Es gibt keinen Unterschied, beide Optionen tun dasselbe.
---
Deckel und Unterteil müssen zwei **eigenständige** Teile bleiben, sonst lässt sich das Gehäuse nie wieder öffnen.
{{< /question >}}
{{< question correct="3" >}}
Warum wird das Testprotokoll aus `TESTS.md` diesmal **mit geschlossenem Gehäuse** wiederholt?
---
Weil das Testprotokoll mit offenem Gehäuse ungültig wird.
Weil die Lehrkraft das vorschreibt, ohne fachlichen Grund.
Weil das Gehäuse Dinge verändern kann, die am offenen Steckbrett nicht auffallen (Luftzirkulation, Tastendruck, Ampel-Sichtbarkeit).
Weil der Code sich beim Einbau ins Gehäuse ändert.
---
Genau wie in der P1-Erweiterung: Der Code bleibt gleich, aber das Gehäuse selbst kann neue Probleme verursachen.
{{< /question >}}
{{< question correct="1" >}}
Wer bohrt Löcher für die Wandmontage des Messknotens?
---
Die Lehrkraft oder eine befugte Person, nicht die Schüler:innen eigenständig.
Jedes Team selbstständig, sobald das Gehäuse fertig ist.
Der Hausmeister allein, ohne Absprache mit der Lehrkraft.
Niemand, der Messknoten wird nur angelehnt.
---
Bohren ist Sache der Lehrkraft oder einer befugten Person — eine Sicherheitsregel, keine technische Einschränkung.
{{< /question >}}
{{< /quiz >}}

## Bis nächste Woche

- Journalauftrag 5 committen, README.md um einen Abschnitt **Gehäuse** ergänzen (wie in P1).
- Messknoten bleibt eingesteckt und sendet weiter — nächste Woche wertet ihr genau diese Daten aus.
- Noch kein fertiges Gehäuse? Der Messknoten hängt laut Projektbrief trotzdem schon ohne, das Gehäuse folgt nach.
