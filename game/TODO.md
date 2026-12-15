# A Tropical Christmas TODO

## Refactor the Ren’Py scripts

- [x] Move character definitions into `characters.rpy`, image definitions into `images.rpy`, and audio definitions into `audio.rpy`.
- [x] Keep story labels, dialogue, and choices in `script.rpy`. Check that the extracted definitions and their dependencies load in the correct order.
- [x] Test the refactor by starting a new game, loading an existing save, and checking that characters, images, and audio resolve during play.

## Start in a maximized window

- [x] Configure the game to launch in a maximized window.
- [x] Verify that the game opens in a maximized window on a fresh launch.

## Add the TemerStudio opening logo

- [x] Use *Dragon’s Heart* as a reference for the logo’s timing and fade. Locate the TemerStudio logo asset for *A Tropical Christmas*.
- [x] Show the TemerStudio logo at startup, then fade into the main menu.
- [x] Launch the game and verify the logo, fade, and main menu appear in the intended order.

## Review the new images

- [x] Check `images/` and its subfolders for ZIP archives and standalone `.jpg` and `.jpeg` files.
- [x] Review the contents of each archive and the standalone images for duplicates, missing variants, and the scenes or screens where they belong.
- [x] Record the asset paths and intended uses before updating image definitions or scene references.

- [x] Place the two standalone JPEGs in the Crystal Cove swimming and beach pageant montage.
- [ ] Play through the Crystal Cove montage to verify both images appear at their dialogue cues.

The Downloads archive `Newest Illustrations-20261211T141351Z-1-001.zip` contains eight PNGs. The eight numbered WebP illustrations in `images/NUMBERED_ILLUS/` preserve the pixels of the archived PNG originals. Replaced artwork is filed under `images/NUMBERED_ILLUS/Old Illustrations/`. None of the ten reviewed images duplicates another file in `images/` byte for byte.

| Asset | Scene cue |
| --- | --- |
| `images/Untitled299_20261122104956.webp` | Crystal Cove swimming montage in Part 7, at the swimming and diving narration. |
| `images/Untitled305_0014-49-44_20261209003455.webp` | Crystal Cove beach montage in Part 7, when Maja and Perla compete in the pageant. |
| `61.webp` (Chace joins Isagani’s fire dance) | Part 6 firedancing performance. The PDF places illustration 31 in this sequence on page 112. |
| `46.webp` | Chace and Maja embracing on the beach at night, at the Part 8 Hug her choice. |
| `64.webp` (Derek and Chace) | Candidate for the Part 10 Derek and BeBot sequence around Extra Scene 12 in the PDF. |
| `65.webp` (Derek’s snow globe) | Candidate insert for Derek's Christmas gift reveal in Extra Scene 12, PDF page 315. |
| `57.webp` | Part 10 beach kiss. The former `57.webp` is archived as `Old Illustrations/Isagani Chace kiss.webp`. |
| `60.webp` (Liang, Perla, and Chace build a sandcastle) | The sandcastle scene in Extra Scene 3, PDF pages 77?87. |
| `62.webp` (Maja and Joon-ho with the merry-go-round) | Maja and Joon-ho's merry-go-round music box scene in Extra Scene 8, PDF pages 193?197. |
| `63.webp` (Simbang Gabi gathering) | Part 9 after Mass, at the puto bumbong stall near Extra Scene 10, PDF pages 284?285. |

## Add the extra scenes

- [x] Compare `A Tropical Christmas W EXTRA SCENES.pdf` with `script.rpy` to identify extra scenes and determine where each fits in the story.
- [x] Put the extra scenes in `extra_scenes.rpy` under named labels. Add calls from `script.rpy` at the appropriate story branches and return to the main script when each scene ends.
- [ ] Play through the affected branches to verify each extra scene appears at the intended point and the story resumes correctly afterward.
