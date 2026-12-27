# Zelva Studio | Visual and editorial field guide

Read [the measurement ledger](measurements.md) for all 84 editorial intervals, timestamps, individual caption boxes, beat palettes, waveform peaks and cue offsets. A frame index here means floor(seconds x 30), starting at zero. The four references are Spy (Chinese spy), Execution (scaffold), Paste (toothpaste) and Medal (principal). Miles is the control. Only the first four define the reference look.

## What was measured

FFprobe reports 1080 x 1920, 9:16 H.264 and AAC for the four references. They are 24000/1001 fps. Miles is 24/1. FFmpeg fps=30 gives a common clock, with repeats at 2, 7, 12, 17 and so on near the head. These are sampling repeats. Never infer an animation hold from one of them. Use native 30 fps for new renders per the delivery brief. All 11,705 samples were extracted at full size and measured in order on a second 180 x 320 decode. Shot labels combine per-frame RGB difference peaks, local motion and a visual review of neighboring compositions. The ledger gives exact counts under that segmentation. Source edit lists and hidden joins inside moves cannot be recovered.

|Title|Frames|Setups|Minimum / median / maximum frames|Setup starts by third|Median absolute offset to nearest word|
|---|---:|---:|---|---|---:|
|Paste|2731|13|68 / 209 / 472|3 / 6 / 4|3 f|
|Medal|2561|20|15 / 104.5 / 421|3 / 9 / 8|5 f|
|Spy|3143|20|20 / 132.5 / 393|7 / 8 / 5|3 f|
|Execution|2970|26|25 / 117 / 332|12 / 6 / 8|3 f|
|Miles|300|5|36 / 60 / 88|2 / 1 / 2|5.5 f|

## The first three seconds and the camera

The hook window is 0 through 89. Paste starts on the object at the mouth, closes on strained eyes by 62, closes the lids by 70 and holds them through 89. Execution opens wide, reaches the cheek against wood by 29, then switches to the raised weapon at 63. Medal holds a retreating frontal portrait through 45 and rolls overhead around 64 to 115. Spy recedes from the woman into ranks of guards around 60 to 90 and comes back by 245. The extreme first-three-second change in Execution is exceptional. In the other three the hook stays in one continuous setup.

Measure mean absolute interframe RGB difference on the 0 to 255 scale. Median change in successive 15-frame windows, repeats included, shows a distinct pulse.

|Shot|0-14|15-29|30-44|45-59|60-74|75-89|
|---|---:|---:|---:|---:|---:|---:|
|Execution|2.5|22.1|2.5|1.9|5.7|4.5|
|Medal|4.8|4.7|4.2|7.6|19.0|13.5|
|Spy|8.2|5.5|7.6|8.1|19.0|16.7|
|Paste|5.8|6.5|7.3|8.5|13.0|9.1|
|Miles|11.7|14.1|12.1|24.7|8.5|8.1|

Stage a readable action during the slow section. Accelerate through the reveal and ease to a target with a new silhouette. Use the measured window centers to place keys. A cubic ease is a reconstruction. A flash, an occluder, a camera move and an acting change can all raise this statistic. There is no evidence for a continuous shake generator. Reserve any vibration for a localized physical jolt. Paste 110 to 130 transfers focus from eyes to tube. Paste 163 uses radial blur. Spy 2452 matches two eyes to two disks. Medal 1624 cuts across age on the same axis. Execution 224-264 whips through a crowd. Move real foreground, action and skyline on separate depth planes so that a whip carries the closest form across frame first.

Use projected scale to solve a camera. For vertical FOV v, visible height h and distance d, v = 2 atan(h / 2d). Fit the face first, then compare the apparent background size. For example, a 0.24 m head filling 38% at 1 m implies 35 degrees vertical. Camera intrinsics, original lens, key and fill wattage, Kelvin, depth maps, shader nodes and exact splines are unidentifiable from the finished films. Parameters in the example are working choices.

## Drawing and acting

Paste 35 at native resolution is the portrait calibration. Hair crown near y400, chin near 1125, eye line around 770. Face including hair fills 38% of height, with 21% headroom. Eye openings span about 120 px against about 440 px of visible skin width, with cropped irises, short individual lashes, pinched brows and a long asymmetric nose. The face is quiet between marks. At y805, 825, 851 and 862, the dark nose run is 3, 3, 2 and 3 pixels using max RGB below 70. The jaw at y1078 reads 5 to 6 pixels. Hair has grouped dark masses, short directional hatching and irregular split tips. Fabric has broken strokes and pockets of solid black. Use tapered interior ink and a slightly heavier silhouette. A noisy edge on every frame will swim. Keep any wobble on the surface.

Execution 525 has a tapered jaw, long neck, thin downturned mouth and only a few marks framing pale eyes. Medal 1285 instead hides the upper face with hair. Spy 1218 makes the robe pattern much denser than the face. Wide figures in Medal 165 and Execution 6 carry small heads, long arms and legible hands. Aim for roughly six to eight head heights in a standing dramatic pose, then compare in projection. Move shoulders, wrists and fingers toward different targets. Keep the gaze fixed through the head lag. Paste 62-101 shows an extended expressive closure, not a prescribed blink period. Use separate closed-lid poses with lash arcs. Make a change of attention visible before pulling away.

## Light, ink and air

At Paste 35 the cheek around (680,820) has median RGB 207,109,123. The 14 px patch has only 0.5 code levels of intensity deviation. Blush around (470,870) is 208,94,112. The scarf around (550,1170) is 183,50,31 with 7.4 levels of variation. Preserve smooth fields, sharply bounded occlusion under bangs and chin, and rough directional marks at seams. A narrow bright edge on the left hair leads to the light behind the plane. Keep rim on the source side. A dark face can remain a single color even against a bright sky. Reserve gradients for atmosphere, light spill and depth.

Use the measured Y05 / Y95 pair as a display contrast check. Paste 35 spans 9 to 171 while Paste 1146 spans 0 to 73. The lit skin and scarf patches above differ by about 1.6 times in display luma. This is a material comparison. No physical key-to-fill ratio can be deduced from it. Avoid a fixed shadow hue. Paste 1146 puts plum against midnight blue. Medal 165 makes a warm floor cut across blue walls. Spy 1254 has diagonal underwater light, 1380 and 1400 alternate warm and cool across the same dance. Execution 946 uses a doorway as a narrow light source. Bloom follows the bright opening, with no universal black vignette. At 35 the background is optically soft while the eyelashes remain sharp. Grain belongs below ink contrast. The local deviations above include codec effects.

Median frame S95 ranges from 0.71 to 0.97. Median S50 ranges from 0.47 to 0.56. Do not clamp a saturated accent to the median. See the 20 palette rows in the ledger for exact sampled hex triplets, including the control. They are decoded image colors, not source swatches. For figure separation use a local test as well as center delta. Execution has a negative median center delta despite the clear silhouette at 6.

## Sets

Paste 515 has a large defocused fire, two seated figures, multiple seats, a broken wing, cabin windows, snow and receding conifers. Stack props in groups with a clear passage to the face. At 1025 repeated crowns and long parallel shadows sell altitude. Medal 165 places a rifle, a group of children, a door and a bank of windows on intersecting diagonals. At 2085 bubbles and shafts divide the foreground from the upper surface. Spy 1965 repeats columns and reveals supports under the floor. Execution 6 places the crowd shadow across a warm square. Build overlap at the margins, contact shadows at the feet and decreasing contrast with distance. Keep scale landmarks visible in a wide. Avoid uniformly sharp silhouettes at every distance.

## Type and timing

Use the clean rows in the ledger. Paste 35 has gold interior #E1A905 at x374-705 and y1471-1543, with a near-black surround roughly 10 px on the outer left. Medal 6 has #DDB306 at y1511-1566. Execution 32 has #D7A504 at y1476-1533. Spy 1050 has #E1A906 at y1498-1564. The result is a heavy rounded geometric sans with mixed case, usually one to three words on one line. The precise font is unknown. Use the licensed Montserrat ExtraBold approximation. Keep the ink box near 78-80% of height and inside the middle four fifths of width as a production guard. Test the actual player controls. Background gold contaminates masks such as Spy 405. Fade between chunks rather than bouncing the baseline. Paste 50 is faint and 62 is solid. Time to a stressed word and check the encoded transition against speech.

## Audio and pauses

The audio ledger uses FFmpeg loudnorm input measurements and silencedetect at -35 dB for 100 ms. Whisper small.en estimates 147-164 WPM across the references, with a compressed 108 WPM control calculation over its full ten seconds. These are approximate, particularly around numbers and names. The compact clauses suggest fast narrative delivery interrupted by distinct character reactions. Paste has about 0.58 s before the dinner reveal and 0.56 s before the crash explanation. Spy has 0.60 s before the warning and 0.70 s before the next premise. Medal has 0.66 s before the classroom. Execution has a 1.00 s break before the apology. Execution word alignment often joins adjacent words. Check a waveform before treating those zero gaps as exact.

Three films measure near -17 LUFS. Spy is an outlier at -9.19 with a positive true peak. Use the three-film group for the mix and leave peak headroom. Gaps in speech rarely become silence in the mixed master. Keep a bed beneath pauses. Put a short movement accent at the change of velocity, a rising sound before a scale reveal and a lower impact at the arrest if the narration leaves space. Compare the ledger's local peak values and inspect events.csv for transient candidates. A mixed file does not establish a separate effect, narration pitch setting, music gain envelope or ducking ratio. These sound design choices reconstruct a result. They are not stem measurements.
