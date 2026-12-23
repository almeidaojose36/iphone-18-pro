# Pitfalls already met

**Look**
- Grey-looking silver: metal needs bright reflections. Use the metal materials, and do not lower the page's environment light to fix washed-out whites; darken the backdrop instead (#9ba0a7 works).
- Black seams or flickering patches: two faces lie in the same plane. Offset one by .1 mm or merge the outlines.
- An output that looks like a spring, or a coil that looks like a block: check cables and coils close up, not only from the default view.
- Openings the photo shows closed: compare side views too, not just the front.
- Labels aimed at bounding-box centres pointed at empty air. The page now pins each label to a visible pixel of its part and hides labels for hidden parts. Keep that code.

**Geometry**
- Parts whose group does not move stay floating in mid-air when exploded. Put fasteners in the group of the part they belong to.
- `c.part` centres the pivot on the part unless `origin` is given. Spinning parts need `origin=(0, 0, 0)` on their axis.
- Materials must exist before parts are built: call `palette()` first, then any `board_mat` or `mat`.
- Linked copies share meshes. Editing one changes all, which is intended for repeated fans or memory sticks.

**Page**
- Software rendering in the test browser is slow and never shows real frame rates. Say that speed was not measured on a graphics card.
- "High quality" drops by itself on slow machines. Texture sizes drive the file size more than triangles do.

**Process**
- Keep commands to about a minute: run renders in the background, two at a time on four cores.
- Copy the final outputs from the build folder into the repository folder before committing, and delete `__pycache__`.
- Rebuild, then re-test: a check that ran before the last change does not count.
- New cloud chats start from the default branch. Work on other branches has to be fetched by name.
