# Designing new casts and worlds

## Write a casting breakdown first

Read the script aloud. Assign each action to a named actor, mark who observes it, and identify everyone visible in a reflection or distant group. One protagonist can have several costume or damage states. Several speaking roles need separate controls. Record the same person's persistent measurements, handedness, parting, facial landmarks and clothing closures in one design record. Keep a continuity list by beat. Reuse an existing model only when its identity fits.

For every new role, sketch the head in front, three-quarter and profile, and draw a black full-body silhouette. Choose a head-to-body ratio, jaw angle, shoulder width, center of weight, dominant shape, hair mass, wardrobe cut and identifying prop appropriate to age, period and occupation. Design at least two differences visible without color between actors who share a frame. Look at Medal 165 for group separation and Spy 405 for the role of costume motifs. The passenger example is one specific cast member. Recoloring her alone will rarely solve a new brief.

## Build a reusable actor

- Put a new actor factory in the project. Give each call its own parent, pose controls, meshes and animated material nodes. Share static shaders and rigid props where useful. Prefix texture names with identity and expression, including generated file names and image datablock lookups. The example reuses matched portraits across takes of one actor.
- Design cross sections from clavicle through waist to pelvis. Use the loft helper to change silhouette. Use tapered paths for limbs, pivots at real joints, and an ankle below each shin. A skinned armature with normalized weights is useful for soft costume deformation. For rigid controls, overlap the ends inside sleeves and test the full limb range.
- Model cheeks, bridge and chin in profile before projecting facial marks. Draw lids over the iris, break the hair silhouette with directional masses, taper hatching into the lit shape and cluster fabric marks near tension. Inspect a closed mouth, a thought, alarm, closed eyes and the hardest profile. Preserve landmarks when swapping expressions.
- Make the lead read at phone size before adding supporting detail. For a crowd, vary height, hairline, negative spaces, costume, gesture and timing. Use several grouped silhouettes at distance. Keep an unbroken path from the audience's gaze to the important hand or eye. Use a shared target for exchanged looks. Animate the listener after the speaker's cue. During a handoff, keep one prop and switch its constraint while preserving its world transform.
- Stage a neutral turn, a key-light portrait and a hand contact test for each principal. Compare the full cast together on a common floor. Reject floating wrists, sliding features, duplicate identities and visible intersections.

## Build a location from the action

1. Decide whether this is a new location, a reverse angle or a time change. Keep one map of sun direction, exits, landmarks and the path an actor takes. Two Miles uses two sets in one continuous geography. A second camera alone does not require another set.
2. Draw an overhead floor plan in meters. Mark the actor path, the swept camera volume and the first and last visible edges. Define the three shapes by which someone could recognize the location with the people hidden. For a classroom these might be high window mullions, rows of desks and a chalkboard. For a port they might be pilings, an interrupted horizon and working cranes. These are design examples.
3. Start with a grey model at human scale. Place a near occluder, the action surface and a far landmark at different depths. Walk the camera through the entire move. Make a set extension wider than the most oblique view including camera roll. Test without depth of field before hiding detail in blur.
4. Give each location its own palette per story beat. Establish a practical key with a visible cause. Project a hard, recognizable shadow across the architecture. Choose a cooler fill from the environment, a local reflected color under the jaw and a controlled bright edge. Add volume only along an actual light path. Check a monochrome thumbnail.
5. Build one detailed group of props where an action takes place. Repeat secondary modules with wear, spacing and scale variation. Attach dirt, seams and small highlights to the geometry. Leave quiet areas behind faces and text. Make foliage respond to gravity and wind. Reflect objects in water and place moving rings at foot contacts. In interiors, check feet against floor grout or planks and hands against real handles.
6. Render a clean plate, a cast pass and a transition test. Compare the limits of camera travel for exposed cards, missing ceilings, gaps and changing scales. Confirm that the action makes sense with sound and captions hidden. Keep the approved module in the project and import it in each shot that returns to this location.

## Implementation boundary

The scene entry is a Python module exposing stage(empty=False). Build a root per location and parent cameras to it. Construct the set in both modes. Construct actors only when empty is false. Use separate controls for continuous movement, hold poses and expression swaps. Each named camera gets a start index and a sequence of frame, position, target, visible height in meters and bank in degrees. Use a start at zero. Hide inactive takes or place them outside every active frustum. The runner imports your chosen module. It cannot infer an unseen location or invent a production-ready character from a noun alone.

## Direct a reaction for this story

Identify what each actor can actually see or hear. A narrator may know more than the people in the scene. Write the thought before and after the event. Assign a visible change to the person affected, such as a shift of focus, an interrupted motion or a released grip. Derive the cue and duration from this recording and the action. Hold still when the character is listening. Avoid a fixed blink schedule.

For a portrait, draw the iris direction, lids, brow, cheek tension and mouth as a coherent performance. Compare a neutral drawing, a change of attention and its consequence. Keep the nose, ears and jaw registered. Decide which moves first and how the weight settles. Test with a static camera and muted narration. A viewer should be able to describe the change in intention.

The reusable [drawing helper](../scripts/drawings.py) takes an actor's emission material, ordered pairs of final frame index and pose name, a function returning an RGB image for a name, and a unique texture name. Start at zero. Pass None as the pose to restore the underlying expression. It packs a UV atlas and keys the active drawing. Supply your own face, drawings and timeline for each role. Match the UV layout and check every switch at the final clock rate.
