# Unvibe — websites and app screens

Use the brief and established brand system first, then the house rules, design principles and fallback values below. Scope a requested exception to the relevant element. Distinguish a stylistic preference from an accessibility or usability defect.

## Define the work

Write one sentence that makes quality testable for this audience. For a rental business, “A host on a phone can compare available chairs, total the hire cost and request a quote with the right quantities.” Check the actual inventory, pricing and contact route before promising those capabilities.

Map each section to one decision. Merge filler, put the most useful information first and keep further detail easy to find. Choose the structure from the material. A price ledger might replace three generic benefits, and a diagram of a seating plan might explain more than a hero photo. Decide the type, density, palette, grid, corner shape and motion together.

## Eleven house rules

1. **Metadata** belongs in a sentence, caption, margin note or table. Replace rows of pills separated by dots with information someone can act on. Keep functional filters.
2. **Headings** should stand alone. Fold the context from a small tracked uppercase eyebrow into the heading or first sentence.
3. **Highlighting** gets one idea from the subject, used sparingly. Try a proofreader's mark for an editor or a ticket punch for a festival. Avoid generic marker strokes and coloured keywords.
4. **Vertical borders** of 3–6 px on quotes, alerts, lists and cards add noise. Give the quote its own type treatment and keep meaningful status cues accessible.
5. **Horizontal rules** should help people follow a row, field or ledger. Separate sections with spacing, type or a change of surface.
6. **Typefaces** should express the subject. Explain the choice in one line. When choosing freely, avoid Inter, Roboto, Poppins, Montserrat, Open Sans, Lato, Archivo, DM Sans, Manrope, Plus Jakarta Sans, Space Grotesk and other Grotesks, Geist, Funnel, Instrument Serif, Playfair Display and Fraunces. Self-host licensed fonts where possible, preload the critical display face and use `font-display: swap` with a close fallback.
7. **Colour** starts from cool neutrals. Avoid beige, cream, sand, amber, terracotta and orange-brown defaults. Calculate contrast for each real foreground/background pair. Target **4.5:1** for normal text, **3:1** for large text (24 CSS px or 14 pt bold and up), and **3:1** for essential UI boundaries, icons and focus indicators. Reinforce colour with shape or words.
8. **Surfaces** use flat colour, photography, texture or type. Remove gradients from text, buttons, borders and backgrounds, along with glowing blobs. Use a solid scrim, a panel or a calmer crop for copy over photos.
9. **Motion** explains a change. Ease opacity or transform over 150–400 ms, moving at most 16 px. Avoid bounce, scroll choreography, infinite pulses and input delays. Remove movement under reduced motion.
10. **Numbering** conveys real order, such as recipe steps or clauses. Remove ornamental 01/02/03 labels.
11. **Accent** marks the main action or idea. Count where it appears. Keep the remaining headings, icons, links and lines visually quieter while preserving visible affordances.

## Build and finish

- **Composition and copy.** Give each screen one visual anchor. Challenge a centred hero, twin buttons, logo strip, equal icon cards, testimonial slider and “Most popular” badge when they appear by habit. Remove unsupported endorsements. Replace hype, three-adjective slogans, stock emoji, sparkles, glass panels and arbitrary shadows with specific evidence or a useful visual. “Check available dates” tells a visitor what happens next.
- **Orientation.** Use a descriptive page title, visible return path, `aria-current` for the current destination, links for places and buttons for actions. Keep familiar controls consistent. Show status, completion and consequences before loss. Test long labels, sparse and busy lists and the empty state.
- **Tokens.** Reuse project tokens. If none exist, use a rem scale, up to two families and two weights per screen. Aim for 16–18 px body, 12 px minimum for required small copy, 45–75 characters per line (try 65ch), line heights 1.45–1.5 body, 1.05–1.2 headings and 1 display. Balance headings, use pretty paragraph wrapping, typographic quotes and tabular digits where appropriate.
- **Space and shape.** Start with 4, 8, 12, 16, 24, 32, 48, 64, 96, 128 and 160 px spacing. Keep related items closer. Use shared edges, up to 1440 px page width and at least 16 px phone gutters. Use square corners or a small set such as 8/12/20 px. Subtract padding from the outer radius for nested corners.
- **Surfaces and assets.** Name tokens by role (`--bg`, `--surface`, `--text`, `--text-muted`, `--line`, `--accent`, `--danger`). Design raised dark surfaces lighter than their base. Use consistent crops, modern image formats, reserved image dimensions and one icon family with appropriate stroke weight.
- **Interaction.** Aim for 44 × 44 CSS px touch targets. Include pointer, hover, pressed, keyboard focus and applicable disabled/loading states. Use 150–250 ms for feedback, 250–400 ms for reveals. Keep field labels visible, set input types, keyboards and autocomplete, show corrective errors beside fields on blur and retain input. Keep the submitting button stable, indicate progress, prevent repeat submission and confirm success.

## Audit and verification

1. Inspect the actual screen and code where available. Search for gradients, clipped background text, thick left borders, repeated dividers, uppercase labels, dot separators, default fonts, decorative numbers, infinite animation, `transition: all`, hidden outlines and unsized images. Verify each match in context. A screenshot cannot establish keyboard behaviour or computed CSS.
2. Inventory accent uses and measure text and UI contrast by token pair, state and background. Include muted text, overlays and focus rings. Use the helper linked in the skill entry point. Do not infer a pass from a rounded ratio.
3. Check **390 px and 1440 px**, the primary task, keyboard navigation, 200% zoom, reduced motion, font/image loading and horizontal overflow. Squint at each view to identify what draws the eye first. Compare with the quality sentence. For a whole site also inspect footer, empty and error states, 404, favicon, theme colour, selection and social preview.
4. Report each finding with **location, evidence, rule and smallest change**. For verified bugs give the trigger and **frequency × impact = score**, each 1–10 with reasons grounded in current use. Below 5, defer once in an existing authorized backlog or under **Deferred issues**. At 5 or above, fix only within authorized scope. Honour an explicit project threshold. Keep design suggestions distinct from bugs.
5. Recheck affected views and required tests after edits. Return the quality sentence, font rationale, colour pairs and measured ratios, proposed or completed changes, and any unverified checks. For a partial review, stay within the available evidence.
