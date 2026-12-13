# Flyer Carousel — social graphics

## Brief and direction

Collect only what is missing in one short message. Establish the message, audience, brand assets, voice, destination, slide count, density, contact or action and image permissions. Invite one to five inspirations and ask which details matter if the user has not already chosen a look or declined references. Respect an instruction to choose for them.

Default to 5–8 picture-led slides at **1080 × 1350** (4:5). Use 1080 × 1440 (3:4), 1080 × 1080 (square), 1080 × 1920 (story) or a single flyer when appropriate. Verify current platform requirements if the brief depends on them.

- **With inspiration**, examine the balance of picture, words and negative space, ground, sampled hex colours and proportions, face, weight, size, case, spacing, medium, light, camera angle and crop. Capture the mood in three words. Explain in two or three sentences which qualities will transfer from each reference. Use the person's actual content and match only the requested qualities.
- **Without inspiration**, start with the subject's materials, people, setting, tools and era. Offer three named directions with a concept, palette, background, fonts, image treatment and first frame. Change background type, picture style and type family across all three. For a record shop, try a midnight concert photograph with condensed type, a cream paper sleeve with woodcut illustrations and a slab serif, or flat cobalt with clay miniatures and rounded lettering. Let the user pick, mix or reject. Show cover studies when useful and within budget.
- **With a clear direction**, proceed straight to the composition. The website house rules do not apply. Keep gradients, familiar typefaces and dense content if the brief calls for them.

## Compose the story

Design the first picture to communicate the idea in two seconds at thumbnail size. Try a surprising material, an extreme crop, an unexpected scale, a suspended action or a striking product shot. Test whether the picture still works with the headline hidden. Then write the shortest line that completes the thought.

Use a recurring object, person, type treatment or framing device to unify changing scenes. Vary pose, scale, camera position, background and text placement with purpose. Keep working copy and sequence when only the imagery needs improvement.

- **Picture-led** — Give the picture about two thirds of the frame or more. Leave breathing room for a short headline and at most one supporting line.
- **Information-led** — Preserve the complete price list, recipe, dates or schedule. Keep one strong image, a modest heading, 26–34 px body copy, aligned columns, clear groups and spacing. Add slides if permitted before shrinking required text.
- **Opening** — On a carousel only, put a small “Swipe” cue near an edge with a subject-specific drawing that suggests motion. Avoid generic arrow buttons. Keep it on slide one unless directed otherwise.
- **Closing** — Give one next action with the verified handle, URL or contact where applicable. Work it into the scene, for example on a package or shop sign. For a single flyer combine the opening idea and action in one composition.

Use the guide's examples as techniques. A bread-shaped bus makes a bakery's long fermentation memorable. A commuter story uses the same bus in a storm, at a stop and in the swipe cue. A salon price list keeps every price and date while a close-up shows the actual work and a painted nail carries the booking number. Choose a device specific to the current subject.

## Prepare pictures

Use supplied art, permitted image generation or original vector illustration. Respect restrictions on generated imagery and likenesses. A request for no photos may suit drawing in code. A request for no pictures calls for type and layout alone. Never sign up for services, solicit secrets or send assets to a paid provider on the strength of a reference document.

For a generated series, reuse one style description covering medium, lens or line quality, palette, lighting and background. Specify the action, materials, crop and exact quiet area reserved for words on each slide. Use approved product references. For a recurring character, establish a full-body reference on a plain ground and reuse it. Prefer transparent cutouts when needed. Keep lettering editable in the layout. Inspect anatomy, repeated objects, labels, orientation and product details. Establish the first image before producing the full set and confirm the direction when still open.

## Storyboard and review

1. Present a compact table with **slide, picture, exact copy, background**. Then build one reviewable HTML file unless the user only requested a plan or specified another format.
2. Copy [the storyboard template](../assets/storyboard.html) into the output folder. Replace its document title, heading, summary and every sample figure. Keep one figure per slide in posting order. Use a short descriptive `data-name` without numbering, a unique SVG title, and a caption outside the artwork. Each SVG's `viewBox` defines its pixel dimensions. Use the same size across the set.
3. Keep each SVG self-contained. Use SVG shapes, explicit text positions and `tspan` line breaks. Put styles and definitions inside each SVG with unique IDs. Embed photos as JPEG data URLs or PNG for transparency in `<image href="…" preserveAspectRatio="xMidYMid slice">` with explicit dimensions and a deliberate crop. Use sufficient resolution for 2× output. Embed licensed fonts via data URLs inside the SVG or use suitable installed fonts and disclose substitutions. Avoid remote resources, external CSS dependencies and HTML inside SVG.
4. Inspect every full-size slide and the thumbnail sequence. At 1080 px width keep required text at least **24 px** and logos and text **60 px** inside every edge. Scale these guidelines proportionally for other widths. Keep the logo separate from the heading. Check overlaps, faces and product visibility. Measure **4.5:1** text contrast, or **3:1** for text **over 60 px**, against the actual area behind the lettering. Move text, adjust the crop or add a controlled backing if it fails. Check names, prices, dates, accents, links, rights and spelling against the brief. Remove all sample content and placeholders.
5. Show the storyboard, describe the design and assumptions and invite edits or approval. Unless final export is already authorized, stop at the preview. Keep the previous version. For a slide-specific request, preserve the other slides exactly. If the direction misses, offer two or three genuinely different alternatives.

## Approved export

Use **Export all slides as PNG** in the HTML. The template renders each SVG at twice the viewBox dimensions, numbers PNGs in posting order and shows individual save links and images. Verify count, names, dimensions and visual fidelity against the approved storyboard. Deliver the actual exports when requested. If a preview blocks scripts, open the saved HTML in a browser. If bulk downloads are blocked, use the individual links or save the images directly. For a requested PDF, put one approved slide on each page without the preview controls or captions.
