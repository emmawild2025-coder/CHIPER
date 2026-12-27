# Review and revision

Use the original films as the comparator. Give each area a score out of ten and a concrete image or time range. A ten means comparable to the source example at normal playback and full-size inspection. A visible weakness gets a lower score even if the global statistics look good. Ask independent reviewers when requested. Preserve their findings and state whether reviewers are human or automated.

Check drawing and silhouette, acting and anatomy, depth and lighting, environmental detail, camera movement, edit and narrative clarity, caption design, audio and technical delivery. Inspect frame runs around every cut and the peak of each turn. Look for intersections, missing edges, texture drift, contact and sound sync. Compare a clean frame and the decoded master. Check all frames for decoding errors, blank frames and unexpected freezes.

For a failure, name the exact frame, its cause and the change to make. Fix the reusable module when the cause is systematic and the project when it is specific to the scene. Render the affected work and the neighboring shots again. Repeat the review using the same criteria. Keep before and after results. Distinguish a measured improvement from an opinion of parity. Never round a failing category away in a global average.

## Common failures in the Two Miles tests

- Compare all frames on each side of a blink. In Paste 62 to 63 the eyelid drawing switches within one frame. A shared mix of two full portraits changed the mouth and added scratches during the fall. Keep identical non-eye marks across the pair and threshold the switch. Check before and after each timeline remap.
- Review moving parts in the first sixteen frames. A name-prefix match once rotated an entire aircraft with the propeller. Address pivots explicitly. Do not select all parents by a partial name.
- At a doorway, three similar resting poses read as mannequins. Use an asymmetric action per actor. Solve the wrist against a fixed landmark and bend the elbow toward a pole. Check the palm, wrist and elbow silhouette together at full extension. Recheck hands after changing the torso or the camera. The [river crew](../scripts/crew.py) demonstrates separate actors and two-link reach controls.
- Compare hair, collars, sleeves and patches of skin at the same projected size. Use interrupted marks on the cloth and tapered directional hatching on the hair. Limit the glossy eye effect. Check for stray strokes, bald gaps, geometry poking through a collar, clipped hair cards and transparent layers covering a face.
- Check every reverse angle for existing foreground branches, bright particles, unmotivated glow and set boundaries. A haze pass can veil an entire expression. Keep silhouette crowds in distant views. Any recognizable supporting actor needs the same close inspection as the lead.

Run python -B scripts/audit.py MOVIE --qc 0 15 45 with actual in-range frame numbers. Inspect the half-second sheet, full-resolution selected frames and the CSV report beside the movie. Review every flag and all cuts. The program can flag a near-repeat or blank image but cannot certify acting or stylistic similarity.

## Test the action without the camera move

Paste 35, 62 and 70 show three distinct stages of attention. Compare the same landmarks before, during and after a turn in the new story. Play the character without sound and cover the captions. Record what changed in the eyes, mouth, pose, hand contact or breathing. If only the shot size changed, return to the performance design. A deliberate hold can work when the change is visible on either side of it.

Inspect the path to a grip from both camera and side view. Track the thumb, knuckles, back of hand and palm separately. One set of palm folds belongs on the curling side. Check wrists against knees, nearby props and other hands at every crossing. Use a held contact in the correct local space. Across a cut, look for a recognizable hand and the same supported weight. Check releases and follow-through in motion.

Check handedness in the actor's rest coordinates before judging a screen image. With local up along Z, the chest and palms facing negative Y and fingers pointing down, each thumb must point away from the torso. Order the fingers from index to little finger on each hand. Check the rotated hand again at the actual camera angle. Check the bottom of the chin against the full caption rectangle during a head dip, including the final fade frames.
