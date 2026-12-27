# Production procedure

Use Python 3.13 with the Blender 5.3 bpy package, Pillow, NumPy, SciPy, PyYAML, FFmpeg and ffprobe. Use a graphical driver capable of EEVEE even in background mode. The tested versions are in [requirements.txt](../requirements.txt). The recipe uses Blender as a Python module. There is no dependency on a Blender executable, Node or a particular assistant. Run from the skill root. Replace uppercase path variables before running.

## Local check and worked example

```text
python -B scripts/validate.py --runtime
python -B scripts/studies.py OUT/studies
python -B scripts/render.py OUT --empty --save --sample 70 280
python -B scripts/render.py OUT --preview --sample 0 22 70 95 126 139 143 185 218 280
python -B scripts/render.py OUT --save
python -B scripts/finish.py OUT
```

Check each stage as described in the skill. The preview switch reduces size and samples. For full size, omit it. Review files use zero-based frame names. Animation sequences and Blender start at one. Keep the two naming schemes separate. A 300-frame timeline ends at 10.000 seconds, exclusive. Resume interrupted renders only with unchanged settings and assets using --resume. This checks contiguous valid full-size images and continues from the first bad or absent file. Choose a new output directory for design revisions.

## Another story

Keep the skill read-only. Create a fresh PROJECT. Refer to the example for the file format only. Use your own recording named voice.wav or synthesize it from script.json using the optional local models. If a target recording exists the synthesis path stops to preserve it. For alignment alone omit --kokoro. Supply the actual local paths. For existing aligned audio you may skip this step entirely.

```text
python -B scripts/narrate.py PROJECT --kokoro VOICE_MODEL_DIR --whisper TIMING_MODEL_DIR
```

Optional packages are kokoro-onnx and faster-whisper. The voice directory contains kokoro-v1.0.onnx and voices-v1.0.bin. The timing directory contains a local English CTranslate2 model. No model is downloaded by the scripts. Check words.json against the intended text, especially names, dates, number expansions and speech gaps. Start with a new edit.json for new narration. Narrate creates a draft when that file is absent. Replace the generic chords and check the actual word boundaries. Preserve the final natural release.

Write PROJECT/scene.py using [the example](../scripts/two_miles.py) as a structural pattern. Use a different stage, cast and timings for a new subject. Keep shot helpers at module scope or import your local project modules explicitly. Supply total picture frames N. The final voice should include the chosen tail or end before N / 30.

```text
python -B scripts/render.py OUT --scene PROJECT/scene.py --length N --preview --sample 0 15 45
python -B scripts/render.py OUT --scene PROJECT/scene.py --length N --save
python -B scripts/finish.py OUT --project PROJECT --length N --title Film
```

Use [edit.json](../assets/example/edit.json) for the schema. Captions are start frame, exclusive end frame and text. Clips are name, first frame, exclusive end. The other timing values are seconds. Chords contain center time, root frequency in Hz and envelope width. Bells contain time and frequency. Rush, hits, steps and calls are event lists. The optional forest key activates the demonstration's transition from wind to river. Omit it for new stories. Use layers to place local recordings from the new setting. Each entry takes a file relative to the project, a start time in seconds and an optional gain_db. Without sound cues the program adds no environmental sound. The finalizer creates score, effects, a speech-ducked mix, a two-pass master, captioned film, clips, mobile copy and decoded audio measurements. Use simple file names for titles.

If an image fails to render, inspect the first exception and verify the Blender version and driver. If memory runs short, test fewer samples and smaller preview frames before lowering final quality. For a face sliding through hair, inspect the rig in local coordinates. For missing type, check start and end frames in the edit list. A failing validation or an unreviewed scene is not a finished production.

## The extended rescue film

For the reviewed 22.67-second production, use the included [stage](../assets/rescue/scene.py) and [edit](../assets/rescue/edit.json). The recording is a condensed English dramatization, with a fictional character design. The supplied alignment file contains machine-estimated timings and a corrected character name. Use the edit list for final phrasing.

```text
python -B scripts/render.py OUT --scene assets/rescue/scene.py --length 680 --save
python -B scripts/finish.py OUT --project assets/rescue --length 680
python -B scripts/audit.py "OUT/Two Miles.mp4" --qc 15 98 217 287 414 581 641 674
```

The example keeps the fall and river in separate coordinate groups. It remaps hero poses to the longer performance, then adds a practical shelter, three individually controlled rescuers and a reverse angle. The wrist solver uses the world position of the target and a pole to choose the elbow plane. Calibrate those targets for any new cast. The forearm lengths in this example are specific to its models. The render switch --span FIRST LAST restricts output to an inclusive zero-based interval. Use --ranges 2-4 9-11 for multiple inclusive intervals. Preserve identical scene timing and seeds across all ranges. The --empty switch leaves the props and removes actors. To inspect the two original set extensions, use the short example's empty renders.

Use the actual script and voice for a new subject. The speech model can mispronounce a name or number. Always compare the recorded delivery with the submitted spelling. The cue file is an editorial guide.
