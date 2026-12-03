+++
title = "Onshape (3D-Konstruktion)"
weight = 8
+++

[**Onshape**](https://www.onshape.com/de/education) ist ein CAD-Programm im Browser: Du konstruierst 3D-Teile, die wir anschließend auf dem 3D-Drucker der Schule ausdrucken. Es läuft auf Schul-PCs und eigenen Geräten, ohne Installation.

Onshape ist **parametrisch**: Du zeichnest nicht einfach eine Form, sondern beschreibst sie mit **Maßen**. Änderst du ein Maß, passt sich das ganze Modell an. Das ist dieselbe Idee wie eine **Variable** in Python: einmal festlegen, überall verwenden.

## Teil 1 · Konto und Team-Dokument

1. Auf [onshape.com/de/education](https://www.onshape.com/de/education) ein kostenloses **Education-Konto als Schüler:in** anlegen. Verwende die **E-Mail-Adresse, die deine Lehrkraft vorgibt**.
2. Eine Person im Team legt ein neues **Document** an, Name: euer Team-Kürzel + `gehaeuse`, z. B. `265a-team-03-gehaeuse`.
3. Über **Share** die anderen Teammitglieder und die Lehrkraft mit **Can edit** einladen. Ihr könnt gleichzeitig im selben Dokument arbeiten, wie in einem geteilten Online-Dokument.

{{% notice style="info" title="Englische Begriffe" %}}
Diese Anleitung nennt die Werkzeuge mit ihren **englischen Namen**, weil auch die meisten Lernvideos englisch sind. Stell die Oberfläche daher auf Englisch, oder such die Werkzeuge über ihr Symbol.
{{% /notice %}}

## Teil 2 · Die Oberfläche

| Bereich | Was du dort findest |
|---------|--------------------|
| **Part Studio** (Tab unten) | hier konstruierst du die Teile |
| **Feature list** (links) | die Schritte deines Modells der Reihe nach: Sketch 1, Extrude 1, … Ein Doppelklick ändert einen Schritt. |
| **Parts** (links unten) | die fertigen Körper, z. B. Unterteil und Deckel |
| **Würfel** (rechts oben) | Ansicht drehen: Top, Front, Right … |

Maus: **rechte Taste ziehen** = drehen, **Mausrad** = zoomen, **Mausrad gedrückt ziehen** = verschieben.

## Teil 3 · Die erste Box

1. **Sketch** wählen, dann die Ebene **Top** anklicken.
2. **Center point rectangle**: im **Ursprung** (dem Punkt in der Mitte) beginnen und ein Rechteck aufziehen.
3. **Dimension** (Taste `D`): eine Kante anklicken, Maß eintippen, z. B. `60 mm`. Dasselbe für die andere Kante.
4. Werden alle Linien **schwarz**, ist die Skizze **vollständig bestimmt**. Blaue Linien kann man noch verschieben, da fehlt ein Maß.
5. Mit dem grünen Haken die Skizze schließen.
6. **Extrude**: die Rechteckfläche anklicken, Tiefe eingeben, z. B. `30 mm`. Haken. Du hast einen Quader.

## Teil 4 · Variablen statt fester Zahlen

Ein Gehäuse hängt an wenigen Maßen: innen Länge, Breite, Höhe, die Wandstärke und das Spiel. Lege sie **einmal** als Variablen an:

1. Werkzeug **Variable** (Symbol `(x)`) in der Werkzeugleiste. Name `innen_l`, Wert `72 mm`. Haken.
2. Genauso `innen_b`, `innen_h`, `wand` (`2 mm`) und `spiel` (`0.4 mm`).
3. In jedem Maßfeld kannst du jetzt statt einer Zahl **`#innen_l`** tippen, auch mit Rechnung: `#innen_l + 2 * #wand`.

Änderst du später eine Variable, wird das ganze Modell neu berechnet. Darum zuerst messen, dann Variablen anlegen, dann zeichnen.

## Teil 5 · Hohlkörper und Deckel

- **Shell**: die Oberseite des Quaders anklicken (sie wird entfernt), Dicke `#wand`. Aus dem Quader wird eine offene Schale.
- **Deckel**: neue Skizze auf der Oberkante, Rechteck in Außenmaßen, **Extrude** mit der Option **New** (nicht **Add**), damit ein **zweites Teil** entsteht.
- **Rand am Deckel**, damit er nicht verrutscht: ein schmaler Steg nach unten, der innen in die Schale passt, mit `#spiel` Abstand zur Wand.

## Teil 6 · Öffnungen und Befestigung

- **Öffnung**: Skizze auf die Seitenfläche, Kreis oder Rechteck zeichnen und bemaßen, **vom Rand aus** gemessen. Dann **Extrude** mit **Remove** und **Through all**.
- **Schraubdome** für die Platine: Zylinder vom Boden nach oben (**Extrude**, **Add**), Außendurchmesser etwa `6 mm`, Loch **0,5 mm kleiner** als die Schraube, damit sie sich ins Plastik schneidet.
- **Fillet** rundet Kanten ab. Hübscher, aber erst zum Schluss.

## Teil 7 · Regeln für den 3D-Druck

| Regel | Warum |
|-------|-------|
| Wände mindestens **1,6–2 mm** | dünnere Wände werden löchrig oder brechen |
| **0,3–0,5 mm Spiel** zwischen Teilen, die ineinander passen | der Drucker ist nicht auf den Zehntelmillimeter genau |
| **Überhänge** flacher als 45° vermeiden | in der Luft kann der Drucker nichts auflegen |
| Die **größte flache Seite nach unten** | sie liegt auf dem Druckbett und hält das Teil |
| Löcher eher **etwas kleiner** konstruieren | aufbohren geht, zuschmieren nicht |
| Schrift mindestens **0,6 mm** tief oder hoch | sonst verschwindet sie |

## Teil 8 · Export für den Drucker

1. Links unter **Parts** mit der rechten Maustaste auf ein Teil klicken, dann **Export**.
2. Format **STL**, Einheit **Millimeter**. Jedes Teil einzeln exportieren.
3. Die Dateien ins Team-Repository legen, Ordner `gehaeuse/`, z. B. `gehaeuse/unterteil.stl` und `gehaeuse/deckel.stl`, und committen.

Die Lehrkraft bereitet die Dateien für den Drucker vor und druckt sie aus.

## Teile von anderen weiterverwenden

Auf [Printables](https://www.printables.com/) gibt es fertige Modelle, z. B. Tastenkappen oder Scharniere. Das darfst du nur, wenn die **Lizenz** es erlaubt. Bei **Creative Commons** steht im Kürzel, was gilt:

| Kürzel | heißt |
|--------|-------|
| **BY** | Namen der Urheberin oder des Urhebers nennen |
| **SA** | dein Remix bekommt dieselbe Lizenz |
| **NC** | nicht kommerziell |
| **ND** | nicht verändern, also nicht remixen |

Schreib in `gehaeuse/README.md`, **was** du übernommen hast, **von wem**, mit **Link** und **Lizenz**. Und gib deinem eigenen Modell auch eine Lizenz, z. B. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de).

## Zum Weiterlernen

- [Onshape Learning Center](https://learn.onshape.com/): kostenlose Kurse und Videos, Englisch, z. B. zu Sketches und Part Studios
- [Video-Tutorial-Reihe auf YouTube](https://www.youtube.com/watch?v=gloEpUt8_RM&list=PLw48L7HmCgMLBuNFmJOGZYsJtjEEr83jm) (Englisch)
