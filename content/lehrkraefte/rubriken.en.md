+++
title = "Rubric Templates"
weight = 3
+++

These templates show **what to look at** for product, process, presentation and learning journal — the same for all five projects. They do **not** prescribe points or grades: the concrete assessment scheme (points, grading key, weighting) is yours to set ({{% relref "kompetenzmatrix" %}} shows which competency which project covers; the grade stays your decision).

Each template has four levels. Note per criterion where a team or person stands, with one sentence as evidence — that's enough as a memory aid for grading discussions and parent conferences.

{{% notice style="tip" title="How to use them" %}}
- **Product** and **process** you assess per **team** (their shared gadget/sensor node/project).
- **Presentation** can run per team or per person, depending on how you split the demo.
- **Learning journal** is always **per person**: it's the only individual evidence in a team project.
- Timing: product and process at the end of the project (review week), presentation right after, learning journal at submission (see [Learning Journal]({{% relref "projekte/lernjournal" %}})).
{{% /notice %}}

## Product

What was built, and does it keep the promises made in `REQUIREMENTS.md`?

| Criterion | Not met | Emerging | Met | Outstanding |
|-----------|---------|----------|-----|-------------|
| **Acceptance criteria** | Most must-have stories are missing or don't work when demoed. | All must-have stories are started, but some acceptance criteria are missing or only work sometimes. | All must-have stories demonstrably meet their acceptance criteria (test report, demo). | Like "Met", plus several should-have or could-have stories implemented. |
| **Reliability** | Crashes under normal use, or reacts incorrectly. | Works, but with dropouts or only under lab conditions. | Works consistently at the demo and in the test report. | Holds up to unusual input (rapid presses, edge values), the team verified this itself. |
| **Modelling** | No state diagram/flowchart, or it doesn't match the code. | Diagram exists but doesn't cover all states/transitions in the code. | Diagram and code match, every arrow can be found in the code. | Diagram is precise enough that an outsider could rebuild the code from it. |
| **Code quality** | Code is messy, no hardware/logic separation, no tests. | Separation exists but is used inconsistently; `test_logic.py` is missing or covers few cases. | Clean `hardware.py`/`logic.py`/`main.py` split, meaningful names, a test for every transition. | Like "Met", plus: no magic numbers, helpful why-comments, visible improvements from the code review. |
| **Documentation** | `README.md` is missing or incomplete (no state diagram, no hardware table). | `README.md` exists but has gaps or is outdated. | `README.md` fully follows the template, sources and licenses of third-party material are named. | Like "Met", plus: README is good enough to serve directly as the basis for the web portfolio (P5). |

## Process

How did the team work, not just what came out?

| Criterion | Not met | Emerging | Met | Outstanding |
|-----------|---------|----------|-----|-------------|
| **Kanban board** | No board, or never updated. | Board exists but is outdated for long stretches. | Board is current at every stand-up, the WIP limit is respected. | Like "Met", plus: cards stay small and concrete enough for one lesson throughout. |
| **Spread over time** | Almost all commits on the last day before submission. | Clear gaps, work concentrated into a few lessons. | Commits spread across the whole project, visible in the commit history. | Like "Met", plus: visible reaction to sprint-review feedback (new commits afterwards). |
| **Teamwork** | One person does almost everything, or the team works completely separately without coordination. | Tasks are split but unevenly, or without visible coordination. | Tasks are visibly fairly split (commits, Kanban cards), stand-ups happen. | Like "Met", plus: team shows in the code review or retro that members helped each other. |
| **Handling feedback** | Feedback from review/code review is ignored. | Feedback is acknowledged but barely acted on. | At least one concrete point from feedback is demonstrably implemented. | Team actively seeks feedback and documents what it changed because of it. |
| **Retrospective** | No retro, or only empty phrases ("it was good"). | Retro happened, resolutions are vague. | Start/Stop/Continue complete, 1–2 concrete, actionable resolutions for the next project. | Resolutions from the **previous** retro are visibly carried out. |

## Presentation

The demo at the review (P1–P5, format depends on the project: sprint review, review, final presentation).

| Criterion | Not met | Emerging | Met | Outstanding |
|-----------|---------|----------|-----|-------------|
| **Time frame** | Clearly over time, or the demo breaks off. | Time roughly kept, but unbalanced (e.g. only an intro, no demo). | Time frame kept, all planned parts delivered. | Like "Met", plus: comes across as freely presented, not read off. |
| **Demo** | No working demo, no plan-B video prepared. | Demo works partially or only with the teacher's help. | Demo runs, shows a real user story, plan-B video ready as a fallback. | Demo is built so that even a failure is explained and caught live. |
| **Technical explanation** | State diagram/model missing or not explained. | Diagram is shown but not explained in the team's own words. | Diagram and a code excerpt are explained understandably. | Explanation meaningfully addresses a concrete question from the audience. |
| **Honesty** | Difficulties are concealed or glossed over. | Difficulties are mentioned but not concretely. | One real stumbling block is named, including the fix or an open point. | Reflection goes beyond the team's own work (e.g. comparison with other solutions). |
| **Giving feedback** | Gives no feedback, or only judgmental feedback, to the assigned team. | Feedback is superficial ("well done"). | Feedback follows the form *I like / I wonder / What if* and refers to a concrete user story. | Feedback points to a checkable observation from the demo. |

## Learning journal

Per person, at the end of each project (see [Learning Journal]({{% relref "projekte/lernjournal" %}})).

| Criterion | Not met | Emerging | Met | Outstanding |
|-----------|---------|----------|-----|-------------|
| **Completeness** | Several double lessons have no entry (not even "Absent."). | Some entries are missing, or were visibly written in one batch after the fact (timestamps give it away). | Every double lesson has an entry with the right file name, committed continuously through the project. | Entries are visibly written during/right after the lesson (commit time matches class time). |
| **Content of the journal tasks** | Headings from the template are missing or unanswered. | Answered, but very briefly (half a sentence) or off the question. | All questions from the template are answered in the student's own words, with reference to their own work. | Answers show independent thinking, not just a restatement of the book page. |
| **Evidence** | No screenshots, links or commit references. | Evidence exists but doesn't fit, or isn't visible (broken image path). | Every self-assessment row has a working, matching evidence link. | Evidence is chosen to show progress over time (e.g. an early and a later commit on the same topic). |
| **Self-assessment** | Missing or not filled in. | Filled in, but with no visible connection to the evidence. | Level and evidence match each other; an honest "1" or "2" is accepted. | Self-assessment becomes more consistent and differentiated across projects. |
| **Absence entries** | Missing lessons have no entry at all. | Entry exists but contains more than "Absent." (e.g. a reason). | Entry correctly consists only of "Absent.", with no reason. | — *(this level doesn't exist here: nothing more is required, see the privacy note in the Learning Journal)* |

{{% notice style="note" title="Why no points?" %}}
The assessment scheme (points per level, weighting of product/process/presentation/journal, grading key) is deliberately **not** part of the course book (see PLAN.md §5) — that stays your pedagogical decision, and it may differ between classes and projects. These templates only make sure you look at the same criteria for every project.
{{% /notice %}}
