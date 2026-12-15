import os

# Craft: LOCK first with one unmissable anchor (left-cheek mole) so reuse checks are visual, not vibes; slots keep it under 1000 chars.
TEXT = (
    "LOCK: [NAME]=Mara Vale, 34, oval face, warm olive skin, dark-brown almond eyes, "
    "straight nose, full lips, small mole on left cheek, black bob, blunt fringe, faint smile lines. "
    "Never change age/face/hair/mole.\n"
    "STYLE: soft 3D render, matte skin, teal+amber palette, film grain, shallow depth.\n"
    "LIGHT: warm key 45deg left, cool fill right, soft shadows, catchlights in both eyes; "
    "keep this ratio in every scene.\n"
    "PROMPT: [NAME] + [POSE: standing, relaxed] + [WARDROBE: cream sweater] + "
    "[SCENE: cozy kitchen] + [CAMERA: eye-level, 50mm, waist-up] + STYLE + LIGHT. "
    "Negative: different person, face morph, extra fingers, text, watermark.\n"
    "SCENES: 1) Mara, cream sweater, kitchen, holding a mug, morning window. "
    "2) Mara, navy coat, rainy street, umbrella, same bob and mole. "
    "3) Mara, red dress, cafe, laughing, same face and light.\n"
    "CHECK: mole+fringe visible; same eye spacing, nose, lips; key light left, warm/cool split; "
    "palette teal+amber only; no age drift, no beauty-filter smoothing."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
