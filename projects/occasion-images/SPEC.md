# Occasion images 2027: spec

> **Status:** v0.1, 2026-12-18. Image-model pass: 11 of 50 done; the rest wait on a credit decision (§5). Blender pass planned next (§6).
> **What:** 50 square illustrations, one per occasion, in one shared style. Only the scene changes.
> **Exact prompts sent:** [`shots.json`](./shots.json). **Images:** [`images/`](./images/).

---

## 1. Deliverable

| Item | Value |
| :--- | :--- |
| Count | 50 images (two share 19 Nov) |
| Size | 1080 × 1080 px, square |
| Format | PNG, sRGB |
| Final files | `images/MMDD-slug.png`, for example `images/0101-new-years-day.png` |
| Model output | `images/raw/MMDD-slug.png`, kept unedited as generated |
| Contact sheet | `images/contact-sheet.png`, all 50 on one page for review |

---

## 2. Style (identical for every image)

The brief:

- Flat ink on paper. Not a photograph.
- Background `#15110d`, paper `#fff4df`, one accent `#d9a34a`.
- No glass, no gradients, no logos, no readable text, no watermark, no named living person.
- One quiet scene, slightly wry, never cruel.
- For remembrance and illness, stay solemn. Do not cartoon the people those days are about.

How the three colours are used:

| Role | Hex | Used for |
| :--- | :--- | :--- |
| Ink / ground | `#15110d` | Background, shadows, dark masses |
| Paper | `#fff4df` | Lit surfaces and all linework |
| Accent | `#d9a34a` | One small focal element per image, never more |

The style block sent with every prompt:

```text
Flat ink illustration on paper, in the manner of a three-colour screen print or linocut.
Not a photograph, not a 3D render. Use exactly three flat colours and nothing else:
near-black #15110d for the background and all shadow, warm cream paper #fff4df for lit
shapes and clean ink linework, and a single gold accent #d9a34a on one small focal element.
Flat fills with crisp edges. No gradients, no soft shading, no glow, no bloom, no glassy or
reflective rendering, no texture noise. The artwork fills the entire canvas edge to edge: it is
not a print shown on a sheet, so there is no paper margin, no border line, no frame and no
vignette; the near-black ground touches all four edges. Generous dark negative space, one
quiet, still scene. No people or faces unless the scene says so. No readable text,
letters, numbers, logos, signatures or watermark anywhere.
```

### 2.1 Tone

Each shot carries one tone, and its line is added after the style block.

| Tone | Line added to the prompt | Shots |
| :--- | :--- | :--- |
| `solemn` | Tone: solemn and still, respectful, no humour, nothing cartoonish. | Remembrance and illness: Holocaust Remembrance, World Cancer Day, Yom Kippur, World Mental Health Day, Remembrance Day, World AIDS Day |
| `quiet` | Tone: quiet and warm, observational, respectful. | Religious and cultural days, family days |
| `wry` | Tone: quiet with a slightly wry, gentle humour; never mocking or cruel. | Commercial and awareness days where the joke is on the ritual, never on people |

### 2.2 Colour words in the scenes

Some scenes name colours outside the palette. The rule:

- **Red carries the meaning** in three scenes: the red egg (Orthodox Easter), the red tag (Black Friday) and the red thread (World AIDS Day). In those three, a muted red `#b8432e` replaces gold as the single accent, and the image has no gold. *Provisional; see §7.*
- **Green** (St Patrick's hat, Earth Day pamphlets, Environment Day poster) is drawn in paper cream. The shape carries the point.
- **Flags** (Sweden's National Day, US Independence Day) are drawn in the palette, not in their real colours.
- **White** (Peace Day cloth, Toilet Day ceramic) is paper cream.

### 2.3 Prompt assembly

```text
prompt = STYLE + TONE line + "Scene: " + scene + " Accent: " + accent
```

`shots.json` holds each shot's `scene` (as written in the brief) and `prompt_scene` (what was sent). In 40 of the 50 shots, `prompt_scene` differs from the brief in one of two ways:

- **It is more concrete** where a phrase is abstract for an image model. For example, "a half-finished repair" becomes a small chair upside down with a clamp on one leg, and "a clock" becomes a clock with plain tick marks and no numerals.
- **It drops negatives the model would likely draw anyway.** "A pair of hands is not shown" tends to produce hands, so the sentence goes and the style block carries the constraint.

The changes that alter meaning or drop a sentence:

| Shot | Change |
| :--- | :--- |
| 0101 New Year's Day | Calendar page made explicitly blank |
| 0516 Eid al-Adha | Dropped "A hand is not shown" |
| 1001 Older Persons | Dropped "A pair of hands is not shown" |
| 1201 World AIDS Day | Dropped the ribbon sentence; added "no ribbon shape" |
| 1231 New Year's Eve | Clock face with plain ticks, no numerals; the list became "a sheet of paper lying face down" |
| 0605 Environment Day | "Glossy green poster" became a poster printed with a leaf pattern (no gloss, no green) |
| 1213 St Lucia's Day | The crown is worn by a figure seen from behind, so the model does not float it |

---

## 3. Shot list

Sorted by date. The brief listed Rosh Hashanah after Democracy Day and Hanukkah after St Lucia's Day; both are moved into date order here. Scenes are as written in the brief.

| # | Date | Occasion | File | Tone | Accent | Scene |
| --: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 1 Jan | New Year's Day | `0101-new-years-day` | quiet | flame on the stub | A single candle burned down to a stub beside a fresh unlit candle on a bare table. An old calendar page curls at the corner. |
| 2 | 6 Jan | Epiphany | `0106-epiphany` | quiet | the small star | Three plain parcels on a dark floor. One is open and empty. A small gold star sits in the wrapping, not in the box. |
| 3 | 24 Jan | International Day of Education | `0124-education-day` | wry | the pencil | A tall stack of diplomas used as a chair. A child-sized stool beside it holds one open blank notebook and a pencil. |
| 4 | 27 Jan | Holocaust Remembrance Day | `0127-holocaust-remembrance` | solemn | the candle flame | A dark hall of empty wooden chairs in rows. One candle on the floor. No people, no symbols of violence, no text. |
| 5 | 4 Feb | World Cancer Day | `0204-world-cancer-day` | solemn | the lamp's light | An empty hospital chair by a window at dusk. A folded blanket. A small lamp left on. Quiet, not medical horror. |
| 6 | 6 Feb | Lunar New Year | `0206-lunar-new-year` | quiet | the paper lantern | A round table set for a family, one place still empty. A paper lantern, unlit, and a pair of chopsticks crossed on a plate. |
| 7 | 8 Feb | Ramadan begins | `0208-ramadan` | quiet | the thin moon | A closed door at dusk, a bowl of dates and a glass of water on the step. A thin moon in a dark sky. No people, no scripture. |
| 8 | 14 Feb | Valentine's Day | `0214-valentines-day` | wry | the single real flower | Two paper hearts, one printed like a price tag. A single real flower lying next to a stack of identical shop roses. |
| 9 | 8 Mar | International Women's Day | `0308-womens-day` | wry | the bouquet | A podium with a microphone and a bouquet. Behind it, an empty desk still covered in unfinished work. |
| 10 | 9 Mar | Eid al-Fitr | `0309-eid-al-fitr` | quiet | the lantern flame | A long cloth on the ground with shared plates, more food than places set. A lantern just lit. No people, no calligraphy. |
| 11 | 17 Mar | St Patrick's Day | `0317-st-patricks-day` | wry | the gold coin | A green paper hat on a bar stool. One gold coin on the floor, missed by everyone. A dark pub, no logos. |
| 12 | 20 Mar | Nowruz | `0320-nowruz` | quiet | the apples | A windowsill with sprouting wheat, a mirror, and a bowl of apples. Morning light on a dark room. |
| 13 | 22 Mar | Holi | `0322-holi` | quiet | the powder splash | A dark courtyard. One splash of gold and cream powder on a black wall, the rest of the wall still clean. |
| 14 | 28 Mar | Easter Sunday | `0328-easter` | quiet | the cracked eggshell | An empty stone ledge at dawn. A cracked eggshell and a folded cloth. No figures, no crucifixion. |
| 15 | 1 Apr | April Fools' Day | `0401-april-fools` | wry | the blank headline bar | A newspaper folded so the headline is a blank gold bar. A whoopee cushion under a serious leather chair. |
| 16 | 22 Apr | Earth Day | `0422-earth-day` | wry | the tree | A conference table of identical green pamphlets. Through the window, one small unremarkable tree. |
| 17 | 30 Apr | Walpurgis Night | `0430-walpurgis` | quiet | the bonfire | A hill bonfire seen from far away, gold against a black sky. Winter coats piled on a bench. Swedish spring night. |
| 18 | 1 May | International Workers' Day | `0501-workers-day` | quiet | the clock | A factory whistle and a row of hanging coats. One coat still on a chair, the chair empty. A clock stopped at quitting time. |
| 19 | 2 May | Orthodox Easter | `0502-orthodox-easter` | quiet | the red egg (red) | A dark kitchen table, a red egg, and a candle. Bread broken, not styled. No saints, no faces. |
| 20 | 16 May | Eid al-Adha | `0516-eid-al-adha` | quiet | the covered dish | Two plates where one would do. A hand is not shown. A covered dish and an empty chair pulled out for a guest. |
| 21 | 19 May | Vesak | `0519-vesak` | quiet | the lotus | A single lotus in a dark bowl. A candle. The rest of the room bare. No statues of people. |
| 22 | 30 May | Mother's Day (Sweden) | `0530-mothers-day-se` | quiet | the child's drawing | A kitchen at morning. Coffee for two, one cup already cold. A child's drawing pinned with a plain pin, no readable words. |
| 23 | 5 Jun | World Environment Day | `0605-environment-day` | wry | the designer pot | A glossy green poster curling off a wall. Under it, the same wall, stained. A dying houseplant in a designer pot. |
| 24 | 6 Jun | Sweden's National Day | `0606-national-day-se` | wry | the flag's cross | A small flag on a kitchen table, slightly crooked. A half-eaten cake. No crowd, no parade. |
| 25 | 25 Jun | Midsummer Eve | `0625-midsummer-eve` | quiet | the flower crown | A maypole in a field at the blue hour, flower crown on the grass, nobody dancing yet. One accordion closed. |
| 26 | 26 Jun | Midsummer Day | `0626-midsummer-day` | wry | the wilted crown | The same field in hard morning light. The flower crown wilted. Dew on an empty blanket. |
| 27 | 4 Jul | US Independence Day | `0704-independence-day-us` | wry | the paper flag | A folding chair on a dark lawn. A spent sparkler. A paper flag stuck in a cupcake, slightly askew. |
| 28 | 8 Aug | International Cat Day | `0808-cat-day` | wry | the cat | A large armchair occupied by a cat seen from behind. A human footstool, empty, pulled up to it. |
| 29 | 8 Sep | International Literacy Day | `0908-literacy-day` | wry | the bookmark ribbon | An open book with blank pages. A phone face-down on top of it, screen dark. |
| 30 | 11 Sep | Rosh Hashanah | `0911-rosh-hashanah` | quiet | the honey | Apples and a small dish of honey on a dark table. A calendar page turned, the new page blank. No text, no ritual crowd. |
| 31 | 15 Sep | International Day of Democracy | `0915-democracy-day` | wry | the pencil on the floor | A ballot box on a school chair. The slot is there. The room is empty. One pencil on the floor. |
| 32 | 20 Sep | Yom Kippur | `0920-yom-kippur` | solemn | the evening light | A closed book and an empty chair facing a window. Shoes left neatly by the door. No people. |
| 33 | 21 Sep | International Day of Peace | `0921-peace-day` | quiet | a line of light on the table | Two chairs turned slightly toward each other, a table between them with nothing on it. A white cloth folded, unused. |
| 34 | 1 Oct | International Day of Older Persons | `1001-older-persons-day` | quiet | the afternoon light | A pair of hands is not shown. An armchair, a folded newspaper, reading glasses, and a window with afternoon light. |
| 35 | 10 Oct | World Mental Health Day | `1010-mental-health-day` | solemn | a patch of sun on the floor | A heavy coat on a chair in a bright kitchen, as if someone is still wearing the weight indoors. No face. |
| 36 | 31 Oct | Halloween | `1031-halloween` | wry | the mask | A plain coat rack. One costume mask hung among ordinary coats. The mask is slightly smiling. The coats are not. |
| 37 | 8 Nov | Diwali | `1108-diwali` | quiet | the oil lamp flame | A dark stairwell. One oil lamp on a step, the steps above still dark. No deities, no text. |
| 38 | 11 Nov | Remembrance Day | `1111-remembrance-day` | solemn | the flower | A single flower on a stone step. Rain. No graves named, no uniforms, no weapons. |
| 39 | 14 Nov | Father's Day (Sweden) | `1114-fathers-day-se` | quiet | the child's glove | A workbench with a half-finished repair. A coffee cup. A child's small glove left on the bench. |
| 40 | 19 Nov | International Men's Day | `1119-mens-day` | quiet | light under the door | Two mugs on a step outside. Neither picked up. A closed door. Quiet, not a slogan. |
| 41 | 19 Nov | World Toilet Day | `1119-toilet-day` | quiet | the exposed pipes | A clean white ceramic fixture in an otherwise unfinished room. Pipes exposed. Dignity in the plumbing, no joke props. |
| 42 | 26 Nov | Black Friday | `1126-black-friday` | wry | the red tag (red) | A shopping cart in an empty dark aisle. One red tag, no readable price. The shelves are full and identical. |
| 43 | 1 Dec | World AIDS Day | `1201-world-aids-day` | solemn | the red thread (red) | A red ribbon is too on-the-nose if it looks like a logo. A kitchen table, two cups, one chair turned toward the other, a small red thread on the cloth. No faces. |
| 44 | 4 Dec | Hanukkah begins | `1204-hanukkah` | quiet | the one flame | A window at night. One candle lit in a plain holder. Eight unlit. No Hebrew lettering. |
| 45 | 10 Dec | Human Rights Day | `1210-human-rights-day` | quiet | the scales | A courthouse bench, empty. A pair of scales slightly off level. No flags, no text. |
| 46 | 13 Dec | St Lucia's Day | `1213-lucia` | quiet | the candle flames | A dark Swedish hallway before dawn. A crown of candles seen from behind, no face, the flames the only gold. A tray of buns. |
| 47 | 24 Dec | Christmas Eve | `1224-christmas-eve` | quiet | the unopened present | A dining table set for more people than chairs. One present still unwrapped under a small tree. A clock near evening. |
| 48 | 25 Dec | Christmas Day | `1225-christmas-day` | wry | a curl of ribbon | Wrapping paper on the floor, the gifts already opened and ordinary. A full plate and an empty one. |
| 49 | 26 Dec | Kwanzaa begins | `1226-kwanzaa` | quiet | the bowl of fruit | A table with seven unlit candles in a straight row, and one bowl of fruit. A dark room, warm paper light. No text. |
| 50 | 31 Dec | New Year's Eve | `1231-new-years-eve` | wry | the untouched glass | A clock at a minute to midnight. A glass, untouched. A list of resolutions face down. |

---

## 4. Acceptance check (per image)

An image ships only when all of these hold:

1. Square, 1080 × 1080.
2. Reads as flat ink on paper: no photographic light, no 3D-render look, no gradients, no glassy surfaces.
3. Colours stay within the palette: ground, paper and one accent (red only in the three shots in §2.2).
4. Exactly one accent element, and it is the one named in the shot list.
5. No readable text, letters, numerals, logos or watermark. Look closely at clocks, newspapers, calendars, tags and the ballot box.
6. No faces. People appear only where the scene calls for a figure (St Lucia, seen from behind).
7. Solemn shots hold their tone: nothing cute, nothing cartoonish.
8. The scene matches the brief: the right objects and the right absence.

Misses are regenerated with the same prompt first; the prompt is tightened only if the miss repeats.

---

## 5. Production, pass 1: image model (11 of 50 done)

| Item | Value |
| :--- | :--- |
| Route | Figma MCP `generate_image`, into the Figma file *Occasion images 2027* (drafts) |
| Model | `gemini-3.1-flash-image` (Google's "Nano Banana" family), 1024 × 1024 output |
| Why this route | No Gemini API key on this machine, and Vercel AI Gateway does not serve Gemini's image models. Figma does. |
| Post | `finish.py` crops any paper margin, scales to 1080 × 1080, snaps ground and paper to the exact hex values, checks the palette and builds the contact sheet. |
| Cost | Figma AI credits: 13 calls on 2026-12-18 (3 style tests, 10 for the set) used up the day's allowance. It resets daily at 00:00 UTC. |

**Done (11):** every shot from 0101 New Year's Day through 0317 St Patrick's Day. The New Year's Day image is the third style test, made with the final prompt.

**Open (39):** 0320 Nowruz through 1231 New Year's Eve. Three ways to finish, not yet decided:

| Option | Model | Cost | When |
| :--- | :--- | :--- | :--- |
| Figma Weave | Nano Banana 2 (same family, same prompts) | 6 Weave credits per image, 234 for 39 | At once |
| Wait for Figma's daily reset | `gemini-3.1-flash-image` | Included in the Figma plan | About 13 a day, so 3 more days |
| Vercel AI Gateway | GPT Image 2 (not Nano Banana) | A few USD of AI Gateway credits | At once, but all 50 redone so the set keeps one look |

What the style tests showed:

- The first prompt gave a cream paper margin with a frame line ("a print on a sheet"). The edge-to-edge sentence in the style block fixed most of it, and `finish.py` crops what remains (2 of 11 needed it).
- The colours hold: the ground comes out around `#16120c` and the paper around `#fbf0d6` before the snap. Off-palette pixels are 1–4 %, all on anti-aliased edges.

Run the finishing step again after replacing any raw image:

```powershell
python projects/occasion-images/finish.py
```

---

## 6. Production, pass 2: Blender (next)

Blender 5.3 is installed, and the Blender MCP bridge is registered in [`registry.yaml`](../../registry.yaml) (`127.0.0.1:9876`). The image-model set serves as the composition reference, and Blender gives exact colours, a repeatable camera and props shared across scenes.

### 6.1 Look

- **Render engine:** EEVEE, or Workbench in Flat lighting mode. Every material is an Emission shader at strength 1.0, so no lighting gradient appears.
- **Colour management:** View Transform **Standard**, Look None, Exposure 0, Gamma 1. AgX and Filmic shift the hex colours; Standard keeps `#fff4df` as `#fff4df` in the PNG.
- **World:** flat `#15110d`.
- **Materials:** three only, `INK #15110d`, `PAPER #fff4df` and `ACCENT #d9a34a`, plus `ACCENT_RED #b8432e` for the three red shots.
- **Lines:** Freestyle, or a Grease Pencil Line Art modifier, in `#fff4df` at constant thickness and roughly 2 px at 1080. No taper, so the line reads as ink.
- **Output:** 1080 × 1080, PNG RGB 8-bit, film not transparent.
- **Camera:** one camera rig shared by all scenes. Use a long lens (about 70 mm) or orthographic, eye level or a slight top-down view, and leave dark negative space above.

### 6.2 Prop kit (build once, reuse)

Count of scenes that use each prop, from the shot list:

| Prop | Scenes |
| :--- | --: |
| Chair / armchair / stool | 16 |
| Table / desk / bench | 14 |
| Candle / lamp / lantern | 11 |
| Plate / bowl / dish | 9 |
| Window / door | 8 |
| Book / notebook / paper | 8 |
| Cup / mug / glass | 6 |
| Coat / coat rack | 4 |
| Clock | 3 |

Building the chair, table, candle, window and cup first covers more than half the set.

### 6.3 File layout

```text
projects/occasion-images/
├── SPEC.md          # this file
├── shots.json       # prompts and per-shot data (Blender scripts read it too)
├── prompt.py        # prints the exact prompt for a shot
├── finish.py        # border crop, resize, levels snap, palette check, contact sheet
├── images/          # final 1080 PNGs (image-model pass)
│   └── raw/         # untouched model output
└── blender/         # next pass
    ├── kit.blend    # shared props, materials, camera rig
    └── renders/     # final 1080 PNGs (Blender pass)
```

---

## 7. Open questions

1. **Four dates are 2026 dates in a 2027 set.** All other rows match 2027 (for example Lunar New Year 6 Feb, Easter 28 Mar, Midsummer Eve 25 Jun, Black Friday 26 Nov). For 2027:
   - Rosh Hashanah: 2 Oct (begins at sundown 1 Oct), not 11 Sep
   - Yom Kippur: 11 Oct (begins at sundown 10 Oct), not 20 Sep
   - Diwali: 29 Oct (28 Oct in some regions), not 8 Nov
   - Hanukkah begins: sundown 24 Dec, not 4 Dec. **This falls on Christmas Eve.**

   File names keep the dates from the brief until this is decided.
2. **Red accent.** The brief fixes one accent, gold, but three scenes name red. The spec lets red replace gold in those three. The alternative is to draw them gold and let the shape carry the meaning.
3. **Moon-dependent dates** (Ramadan, Eid al-Fitr, Eid al-Adha, Vesak) can move by a day depending on local sighting or calendar.
