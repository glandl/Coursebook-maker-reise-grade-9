+++
title = "Learning Journal"
weight = 5
+++

The learning journal accompanies you through the whole year. It is your memory, your evidence and later the material for your web portfolio in P5. It lives as **Markdown files in your own GitHub repository**. Every entry is a commit, so your teacher sees progress continuously, not only at the end of a project.

## Repository structure

```
lernjournal/
├── README.md              ← name, class, links to your entries
├── p1/
│   ├── woche-20260914.md  ← one entry per double lesson, named after its date
│   ├── woche-20260921.md
│   ├── erweiterung-gehaeuse.md ← topic file, grows over several lessons
│   └── …
├── p2/ … p5/
├── selbstlernen/
│   └── datenstrukturen.md ← journal tasks from the learning paths
└── images/                ← screenshots and photos
```

How to create the repository and edit files in the browser is explained under [Git & GitHub]({{% relref "werkzeuge/git-github" %}}). The syntax is on the [Markdown cheat sheet]({{% relref "werkzeuge/markdown" %}}).

## File names

An entry is named after the **date of the double lesson**, not after a week number. The date is on the board, nobody has to count weeks, and the files sort themselves correctly.

| What | Name | Example |
|------|------|---------|
| Entry for a double lesson | `p<project>/woche-YYYYMMDD.md` | `p2/woche-20270119.md` |
| Topic file (learning path, extension) | name of the topic | `selbstlernen/datenstrukturen.md`, `p1/erweiterung-gehaeuse.md` |
| Image | `images/p<project>-YYYYMMDD-<what>.<ext>` | `images/p2-20270119-ampel.jpg` |
| Commit message | `P<project> YYYY-MM-DD: <what>` | `P2 2027-01-19: entry and photo` |

- It is **always the date of the double lesson**, even if you finish the entry at home. Anything you add in the same week goes into **the same file**.
- The **first line** of an entry gives the project, the date and the topic of the book page; the **second line** links the book page. That way it's clear at once which week of the book the entry belongs to:

```markdown
# P2 · 2027-01-19 · Soldering
Book page: [Week 3 · Soldering](https://…)
```

{{% notice style="note" title="Older entries" %}}
Do you already have files like `p1/woche-01.md` from P1? They stay as they are. New entries get the date.
{{% /notice %}}

## What goes in

- **One entry per week** (mandatory): what did I do, what worked, where did I get stuck, what do I plan next?
- **Journal tasks** from the project weeks and the [self-study learning paths]({{% relref "selbstlernen" %}}), each headed with number and title.
- **Evidence:** screenshots, photos of your setup, code snippets, sketches, state diagrams.
- **Sources:** links that helped you, with one sentence on what you took from them.

## Template for a weekly entry

File `p1/woche-20260921.md` (double lesson on 21 September 2026):

```markdown
# P1 · 2026-09-21 · Team, Requirements, Kanban
Book page: [Week 2 · Team, Requirements, Kanban]({{% ref "projekte/p1-code-gadget/woche-02-anforderungen" %}})

## Done
- …

## Worked
- …

## Stuck on
- …

## Next step
- …

## Evidence
![Screenshot switch.py](../images/p1-20260921-switch.png)

## Sources
- [Thonny guide](…) – helped me find the stop button
```

## If you were absent

You also create an entry for a double lesson you **missed**, with the date and book page as always. It doesn't need more than this sentence:

```markdown
# P2 · 2027-01-19 · Soldering
Book page: [Week 3 · Soldering](https://…)

Nicht anwesend.
```

- **Don't give a reason.** Why you were absent is nobody's business in the journal. The excuse goes through the school as usual.
- Commit message `P2 2027-01-19: nicht anwesend`, by the end of the week, like any other entry.
- You **don't** have to catch up on that lesson's journal task. If you write something about it anyway, it goes into the same file.
- If the lesson is cancelled **for the whole class** (school event, holidays, no lesson), there is **no** entry: there is exactly one entry for each double lesson that took place.

## Rules

1. **Commit by the end of every school week at the latest.** The commit message says what you changed, e.g. `P1 2026-09-21: entry and screenshot`.
2. **Short and honest beats long and pretty.** Three sentences per section are enough.
3. **Evidence goes into the `images/` folder**, not linked from external services.
4. **No other people's data:** no photos of classmates without consent, no passwords, no private addresses. The repository is private, but still.

## When is it looked at?

- **Continuously** via the commit history. Your teacher sees when you wrote what.
- Briefly at every **sprint review** (interim presentation) in the team.
- Completely at the **journal submission** at the end of each project. Submission means: the last commit is in, nothing is collected.
- The journal tasks from the self-study learning paths count as evidence that you have worked through the path.

{{% notice style="tip" title="Why this is useful, not annoying" %}}
If you keep the journal honestly, you find last time's solution in 30 seconds, you can say concretely in the retrospective what should change, and you already have all the content for the web portfolio in P5. And the commit history shows you yourself how much you got done in a year.
{{% /notice %}}
