# A Tropical Christmas TODO

## Refactor the Ren’Py scripts

- [x] Move character definitions into `characters.rpy`, image definitions into `images.rpy`, and audio definitions into `audio.rpy`.
- [x] Keep story labels, dialogue, and choices in `script.rpy`. Check that the extracted definitions and their dependencies load in the correct order.
- [x] Test the refactor by starting a new game, loading an existing save, and checking that characters, images, and audio resolve during play.

## Start in a maximized window

- [x] Configure the game to launch in a maximized window.
- [ ] Verify that the game opens in a maximized window on a fresh launch.

## Add the TemerStudio opening logo

- [x] Use *Dragon’s Heart* as a reference for the logo’s timing and fade. Locate the TemerStudio logo asset for *A Tropical Christmas*.
- [x] Show the TemerStudio logo at startup, then fade into the main menu.
- [ ] Launch the game and verify the logo, fade, and main menu appear in the intended order.

## Review the new images

- [ ] Check `images/` and its subfolders for ZIP archives and standalone `.jpg` and `.jpeg` files.
- [ ] Review the contents of each archive and the standalone images for duplicates, missing variants, and the scenes or screens where they belong.
- [ ] Record the asset paths and intended uses before updating image definitions or scene references.

## Add the extra scenes

- [ ] Compare `A Tropical Christmas W EXTRA SCENES.pdf` with `script.rpy` to identify extra scenes and determine where each fits in the story.
- [ ] Put the extra scenes in `extra_scenes.rpy` under named labels. Add calls from `script.rpy` at the appropriate story branches and return to the main script when each scene ends.
- [ ] Play through the affected branches to verify each extra scene appears at the intended point and the story resumes correctly afterward.
