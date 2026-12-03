+++
title = "Rubrik-Vorlagen"
weight = 3
+++

Diese Vorlagen zeigen, **worauf** du bei Produkt, Prozess, Präsentation und Lernjournal schaust — für alle fünf Projekte gleich. Sie geben **keine** Punkte oder Noten vor: Das konkrete Beurteilungsschema (Punkte, Notenschlüssel, Gewichtung) legst du selbst fest ({{% relref "kompetenzmatrix" %}}#status-legende zeigt, welche Kompetenz welches Projekt abdeckt; die Note bleibt deine Entscheidung).

Jede Vorlage hat vier Stufen. Trag pro Kriterium ein, wo ein Team oder eine Person steht, mit einem Satz als Beleg — das reicht als Gedächtnisstütze für Notenbesprechungen und Elterngespräche.

{{% notice style="tip" title="Wie du sie einsetzt" %}}
- **Produkt** und **Prozess** beurteilst du pro **Team** (ihr gemeinsames Gadget/Messknoten/Projekt).
- **Präsentation** kann pro Team oder pro Person laufen, je nachdem, wie ihr die Vorführung aufteilt.
- **Lernjournal** ist immer **pro Person**: Es ist der einzige individuelle Beleg in einem Teamprojekt.
- Zeitpunkt: Produkt und Prozess am Ende des Projekts (Review-Woche), Präsentation direkt danach, Lernjournal bei der Abgabe (siehe [Lernjournal]({{% relref "projekte/lernjournal" %}})).
{{% /notice %}}

## Produkt

Was wurde gebaut, und hält es, was die `ANFORDERUNGEN.md` versprochen hat?

| Kriterium | Nicht erfüllt | Ansatzweise | Erfüllt | Hervorragend |
|-----------|---------------|-------------|---------|--------------|
| **Akzeptanzkriterien** | Die meisten Muss-Stories fehlen oder funktionieren nicht vorführbar. | Alle Muss-Stories sind angefangen, einzelne Akzeptanzkriterien fehlen oder funktionieren nur manchmal. | Alle Muss-Stories erfüllen ihre Akzeptanzkriterien nachweisbar (Testprotokoll, Vorführung). | Wie „Erfüllt", zusätzlich mehrere Soll- oder Kann-Stories umgesetzt. |
| **Zuverlässigkeit** | Stürzt bei normaler Bedienung ab oder reagiert falsch. | Funktioniert, aber mit Aussetzern oder nur unter Laborbedingungen. | Funktioniert durchgehend bei der Vorführung und im Testprotokoll. | Hält auch ungewöhnlichen Eingaben stand (schnelles Drücken, Randwerte), das Team hat das selbst geprüft. |
| **Modellierung** | Kein Zustandsdiagramm/Ablaufplan, oder er passt nicht zum Code. | Diagramm vorhanden, deckt aber nicht alle Zustände/Übergänge des Codes ab. | Diagramm und Code stimmen überein, jeder Pfeil ist im Code wiederzufinden. | Diagramm ist präzise genug, dass eine fremde Person den Code danach nachbauen könnte. |
| **Codequalität** | Code ist unübersichtlich, keine Trennung Hardware/Logik, keine Tests. | Trennung vorhanden, aber inkonsistent genutzt; `test_logik.py` fehlt oder deckt kaum Fälle ab. | Saubere `hardware.py`/`logik.py`/`main.py`-Trennung, aussagekräftige Namen, Tests zu jedem Übergang. | Wie „Erfüllt", zusätzlich: keine magischen Zahlen, hilfreiche Kommentare zum Warum, aus dem Code-Review umgesetzte Verbesserungen sichtbar. |
| **Dokumentation** | `README.md` fehlt oder ist unvollständig (kein Zustandsdiagramm, keine Hardware-Tabelle). | `README.md` vorhanden, aber lückenhaft oder veraltet. | `README.md` folgt der Vorlage vollständig, Quellen und Lizenzen fremden Materials sind genannt. | Wie „Erfüllt", zusätzlich: README ist so gut, dass es direkt als Grundlage fürs Web-Portfolio (P5) taugt. |

## Prozess

Wie hat das Team gearbeitet, nicht nur, was kam heraus?

| Kriterium | Nicht erfüllt | Ansatzweise | Erfüllt | Hervorragend |
|-----------|---------------|-------------|---------|--------------|
| **Kanban-Board** | Kein Board oder nie aktualisiert. | Board existiert, ist aber über weite Strecken veraltet. | Board ist zu jedem Stand-up aktuell, WIP-Limit wird eingehalten. | Wie „Erfüllt", zusätzlich: Karten sind durchgehend klein und konkret genug für eine Stunde. |
| **Verteilung über die Zeit** | Fast alle Commits am letzten Tag vor der Abgabe. | Deutliche Lücken, Arbeit konzentriert sich auf wenige Stunden. | Commits verteilen sich über die ganze Projektlaufzeit, erkennbar an der Commit-Historie. | Wie „Erfüllt", zusätzlich: erkennbare Reaktion auf Feedback aus dem Sprint-Review (neue Commits danach). |
| **Zusammenarbeit im Team** | Eine Person macht fast alles, oder das Team arbeitet komplett getrennt ohne Abstimmung. | Aufgaben sind verteilt, aber ungleich oder ohne erkennbare Absprache. | Aufgaben sind erkennbar fair verteilt (Commits, Kanban-Karten), Stand-ups finden statt. | Wie „Erfüllt", zusätzlich: Team zeigt im Code-Review oder in der Retro, dass es sich gegenseitig geholfen hat. |
| **Umgang mit Feedback** | Feedback aus Review/Code-Review wird ignoriert. | Feedback wird zur Kenntnis genommen, aber kaum umgesetzt. | Mindestens ein konkreter Punkt aus Feedback ist nachweislich umgesetzt. | Team sucht sich aktiv Feedback und dokumentiert, was es deswegen geändert hat. |
| **Retrospektive** | Keine Retro oder nur Floskeln („war gut"). | Retro fand statt, Vorsätze sind vage. | Start/Stop/Continue vollständig, 1–2 konkrete, handlungsfähige Vorsätze fürs nächste Projekt. | Vorsätze aus der **vorherigen** Retro sind erkennbar umgesetzt. |

## Präsentation

Die Vorführung beim Review (P1–P5 je nach Format: Sprint-Review, Review, Abschlusspräsentation).

| Kriterium | Nicht erfüllt | Ansatzweise | Erfüllt | Hervorragend |
|-----------|---------------|-------------|---------|--------------|
| **Zeitrahmen** | Deutlich über der Zeit oder Vorführung bricht ab. | Zeit grob eingehalten, aber unausgewogen (z. B. nur Einleitung, keine Demo). | Zeitrahmen eingehalten, alle Teile wie geplant. | Wie „Erfüllt", zusätzlich: wirkt frei vorgetragen, nicht abgelesen. |
| **Demo** | Keine funktionierende Demo, kein Plan-B-Video vorbereitet. | Demo funktioniert teilweise oder nur mit Nachhilfe der Lehrkraft. | Demo läuft, zeigt eine echte User Story, Plan-B-Video als Rückfallebene vorhanden. | Demo ist so aufgebaut, dass auch ein Fehlschlag live erklärt und aufgefangen wird. |
| **Fachliche Erklärung** | Zustandsdiagramm/Modell fehlt oder wird nicht erklärt. | Diagramm wird gezeigt, aber nicht in eigenen Worten erklärt. | Diagramm und ein Code-Ausschnitt werden verständlich erklärt. | Erklärung geht auf eine konkrete Rückfrage aus dem Publikum sinnvoll ein. |
| **Ehrlichkeit** | Schwierigkeiten werden verschwiegen oder schöngeredet. | Schwierigkeiten werden erwähnt, aber nicht konkret. | Ein echter Stolperstein wird benannt, inklusive Lösung oder offenem Punkt. | Reflexion geht über das eigene Team hinaus (z. B. Vergleich mit anderen Lösungen). |
| **Feedback geben** | Gibt bei zugelosten Teams kein oder nur wertendes Feedback. | Feedback ist oberflächlich („gut gemacht"). | Feedback folgt der Form *Mir gefällt / Ich frage mich / Wie wäre es, wenn* und bezieht sich auf eine konkrete User Story. | Feedback verweist auf eine überprüfbare Beobachtung aus der Demo. |

## Lernjournal

Pro Person, am Ende jedes Projekts (siehe [Lernjournal]({{% relref "projekte/lernjournal" %}})).

| Kriterium | Nicht erfüllt | Ansatzweise | Erfüllt | Hervorragend |
|-----------|---------------|-------------|---------|--------------|
| **Vollständigkeit** | Zu mehreren Doppelstunden fehlt ein Eintrag (auch kein „Nicht anwesend."). | Einzelne Einträge fehlen oder sind nachträglich in einem Rutsch geschrieben (erkennbar an den Zeitstempeln). | Zu jeder Doppelstunde gibt es einen Eintrag mit dem passenden Dateinamen, fortlaufend über das Projekt committet. | Einträge entstehen erkennbar während/direkt nach der Stunde (Commit-Zeitpunkt passt zur Unterrichtszeit). |
| **Inhalt der Journalaufträge** | Überschriften aus der Vorlage fehlen oder werden nicht beantwortet. | Beantwortet, aber sehr knapp (ein halber Satz) oder an der Frage vorbei. | Alle Fragen der Vorlage werden in eigenen Worten und mit Bezug zur eigenen Arbeit beantwortet. | Antworten zeigen eigenständiges Nachdenken, nicht nur Wiedergabe der Buchseite. |
| **Belege** | Keine Screenshots, Links oder Commit-Verweise. | Belege vorhanden, aber nicht passend oder nicht sichtbar (defekter Bildpfad). | Jede Selbsteinschätzungs-Zeile hat einen funktionierenden, passenden Beleg-Link. | Belege sind so gewählt, dass sie den Fortschritt über die Zeit zeigen (z. B. ein früher und ein später Commit zum selben Thema). |
| **Selbsteinschätzung** | Fehlt oder ist nicht ausgefüllt. | Ausgefüllt, aber ohne erkennbaren Bezug zum Beleg. | Stufe und Beleg passen zueinander, auch ehrliche „1" oder „2" sind akzeptiert. | Selbsteinschätzung wird über mehrere Projekte hinweg konsistenter und differenzierter. |
| **Absenz-Einträge** | Fehlende Stunden haben gar keinen Eintrag. | Eintrag vorhanden, enthält aber mehr als „Nicht anwesend." (z. B. eine Begründung). | Eintrag besteht korrekt nur aus „Nicht anwesend.", ohne Grund. | — *(diese Stufe gibt es hier nicht: mehr wird nicht verlangt, siehe Datenschutz-Hinweis im Lernjournal)* |

{{% notice style="note" title="Warum keine Punkte?" %}}
Das Beurteilungsschema (Punkte je Stufe, Gewichtung Produkt/Prozess/Präsentation/Journal, Notenschlüssel) ist bewusst **nicht** Teil des Kursbuchs (siehe PLAN.md §5) — das bleibt deine pädagogische Entscheidung, die sich auch zwischen Klassen und Projekten unterscheiden darf. Diese Vorlagen sorgen nur dafür, dass du bei jedem Projekt auf dieselben Kriterien schaust.
{{% /notice %}}
