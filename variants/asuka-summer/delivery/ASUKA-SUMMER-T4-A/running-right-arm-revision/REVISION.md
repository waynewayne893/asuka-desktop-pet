# Rightward run arm revision

The frozen summer-dress master supplied the face, costume, and proportions. A crop of the v4 lower body supplied the eight leg phases. The new artwork was generated in two four-pose passes, one for each arm position, using diagrams that marked the near and far limbs and the left wrist. A targeted second pass tightened the rear left elbow bend in frames 02–05. The original generated PNGs and their prompts are in `raw/`.

| Frame | Leg phase | Left wrist and watch |
| --- | --- | --- |
| 00 | Right contact | Forward |
| 01 | Right absorption | Forward |
| 02 | Right push-off | Behind the torso |
| 03 | Airborne into left contact | Behind the torso |
| 04 | Left contact | Behind the torso |
| 05 | Left absorption | Behind the torso |
| 06 | Left push-off | Forward |
| 07 | Airborne into right contact | Forward |

`running-right-revised.png` is the assembled 4480 × 544 RGBA row. `frames/` contains its eight 560 × 544 poses. Assembly used cropping, a uniform scale within each source, registration, and removal of alpha values below 8. Each source pose was drawn by the image generator. The row preserves clear gutters and has zero alpha on every border. See `FRAME_SOURCES.json` for the frame order and registration.

Visual review on light and dark backgrounds confirmed that the forward and rear hands are visibly separated throughout the strip. The cherry-red watch follows the darker left arm, with a bare right wrist in all eight frames, including frame 02. The near/far leg distinction is subtler under the skirt than it is at the shoulders.
