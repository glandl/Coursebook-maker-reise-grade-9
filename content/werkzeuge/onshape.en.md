+++
title = "Onshape (3D Design)"
weight = 8
+++

[**Onshape**](https://www.onshape.com/en/education) is a CAD program in the browser: you design 3D parts, which we then print on the school's 3D printer. It runs on school PCs and your own devices, with nothing to install.

Onshape is **parametric**: you don't just draw a shape, you describe it with **dimensions**. Change one dimension and the whole model follows. It's the same idea as a **variable** in Python: define it once, use it everywhere.

## Part 1 · Account and team document

1. Create a free **Education account as a student** at [onshape.com/en/education](https://www.onshape.com/en/education). Use the **email address your teacher tells you to**.
2. One person in the team creates a new **Document**, named after your team code + `case`, e.g. `265a-team-03-case`.
3. Use **Share** to invite the other team members and the teacher with **Can edit**. You can all work in the same document at the same time, like a shared online document.

## Part 2 · The interface

| Area | What you find there |
|------|--------------------|
| **Part Studio** (tab at the bottom) | where you design the parts |
| **Feature list** (left) | your model's steps in order: Sketch 1, Extrude 1, … Double-click to change a step. |
| **Parts** (bottom left) | the finished bodies, e.g. base and lid |
| **Cube** (top right) | turn the view: Top, Front, Right … |

Mouse: **drag with the right button** = rotate, **scroll wheel** = zoom, **drag with the wheel pressed** = pan.

## Part 3 · Your first box

1. Choose **Sketch**, then click the **Top** plane.
2. **Center point rectangle**: start at the **origin** (the point in the middle) and drag out a rectangle.
3. **Dimension** (key `D`): click an edge, type a value, e.g. `60 mm`. Same for the other edge.
4. When all lines turn **black**, the sketch is **fully defined**. Blue lines can still be dragged, so a dimension is missing.
5. Close the sketch with the green check mark.
6. **Extrude**: click the rectangle, enter a depth, e.g. `30 mm`. Check mark. You have a block.

## Part 4 · Variables instead of fixed numbers

A case depends on a few dimensions: inside length, width and height, the wall thickness and the clearance. Define them **once** as variables:

1. The **Variable** tool (symbol `(x)`) in the toolbar. Name `inner_l`, value `72 mm`. Check mark.
2. Do the same for `inner_w`, `inner_h`, `wall` (`2 mm`) and `clearance` (`0.4 mm`).
3. In any dimension field you can now type **`#inner_l`** instead of a number, with arithmetic too: `#inner_l + 2 * #wall`.

If you change a variable later, the whole model is rebuilt. So measure first, then create the variables, then draw.

## Part 5 · Hollow body and lid

- **Shell**: click the top face of the block (it gets removed), thickness `#wall`. The block becomes an open shell.
- **Lid**: new sketch on the top edge, a rectangle in outside dimensions, **Extrude** with the option **New** (not **Add**), so you get a **second part**.
- **A rim on the lid**, so it doesn't slide: a narrow ridge pointing down that fits inside the shell, with `#clearance` of space to the wall.

## Part 6 · Openings and mounting

- **Opening**: sketch on the side face, draw a circle or rectangle and dimension it **from the edge**. Then **Extrude** with **Remove** and **Through all**.
- **Screw bosses** for the perfboard: cylinders from the floor up (**Extrude**, **Add**), outside diameter about `6 mm`, hole **0.5 mm smaller** than the screw, so it cuts its own thread into the plastic.
- **Fillet** rounds edges. Nicer, but do it last.

## Part 7 · Rules for 3D printing

| Rule | Why |
|------|-----|
| Walls at least **1.6–2 mm** | thinner walls get holes or break |
| **0.3–0.5 mm clearance** between parts that fit into each other | the printer isn't accurate to a tenth of a millimetre |
| Avoid **overhangs** flatter than 45° | the printer can't lay plastic onto thin air |
| The **largest flat side down** | it sits on the print bed and holds the part |
| Make holes **slightly smaller** | you can drill a hole wider, not narrower |
| Text at least **0.6 mm** deep or raised | otherwise it disappears |

## Part 8 · Export for the printer

1. Under **Parts** on the left, right-click a part, then **Export**.
2. Format **STL**, unit **millimetre**. Export each part separately.
3. Put the files in the team repository, folder `case/`, e.g. `case/base.stl` and `case/lid.stl`, and commit.

The teacher prepares the files for the printer and prints them.

## Reusing parts made by others

[Printables](https://www.printables.com/) has ready-made models, e.g. button caps or hinges. You may only use them if the **licence** allows it. With **Creative Commons**, the abbreviation tells you what applies:

| Abbreviation | Means |
|--------------|-------|
| **BY** | credit the creator |
| **SA** | your remix gets the same licence |
| **NC** | non-commercial |
| **ND** | no changes, so no remix |

Write in `case/README.md` **what** you used, **from whom**, with a **link** and the **licence**. And give your own model a licence too, e.g. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Keep learning

- [Onshape Learning Center](https://learn.onshape.com/): free courses and videos, e.g. on sketches and Part Studios
- [Video tutorial series on YouTube](https://www.youtube.com/watch?v=gloEpUt8_RM&list=PLw48L7HmCgMLBuNFmJOGZYsJtjEEr83jm)
