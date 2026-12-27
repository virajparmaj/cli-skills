---
name: v-design
description: "Use the AI Design Kit to build or audit a brand-specific website or app screen (Unvibe), remove generic AI styling, or design social media flyers and swipe carousels with a reviewable HTML storyboard and PNG export (Flyer Carousel). Use for art direction and brand design, not routine CSS debugging, website slider widgets or presentation decks."
---

# Brand Design Kit

Start from what the audience needs to see, understand and do. Inspect the supplied brief, existing work, assets and references before asking for anything. Use the user's facts, voice, brand constraints and chosen output format. Keep prices, dates, names, links and claims traceable to supplied or verified material. Flag missing facts instead of inventing proof.

## Choose the deliverable

- **Website or app screen** — Read [Unvibe](references/unvibe.md). For a build, design around a specific visitor task and implement it in the project's stack. For an audit, identify the evidence, relevant rule and proposed change. Keep reviews read-only unless fixes are requested.
- **Social carousel or single flyer** — Read [Flyer Carousel](references/flyer-carousel.md). Use the person's inspiration or develop distinct directions. Prepare a storyboard with the [offline HTML template](assets/storyboard.html) and keep final export separate from review. A single flyer gets one composition and no swipe cue.
- **Both** — Share the brand, facts and campaign idea. Apply the eleven website rules only to the interface. A campaign can use warm colours, familiar fonts, gradients or photography even when the site follows a different treatment.

Work to the stage requested. A request for concepts ends with concepts. For a finished design, inspect the rendered work, check the actual copy and contrast, and state what you verified and what remains uncertain. Delivery of files does not include publishing or posting.

For a working interface keep navigation, forms and real state wired through v-ui. For a campaign inspect the exported first and last frame at the intended crop, check text near the edges and verify that the final call to action remains readable without the surrounding caption.

## Contrast

For flat sRGB pairs, run the [contrast helper](scripts/contrast.py) from this skill's directory with one or more foreground/background pairs, e.g. `python3 scripts/contrast.py 172234 FFFFFF FFFFFF 004D40`. Compare the unrounded result against the threshold in the selected guide. For transparency or photography, sample the composited background behind the text with the lettering hidden. Check the weakest area, including other crops and states.

Adapted from Koladele Olaitan's *Studio-quality design for your brand* (@publikphigor, 13 December 2026), including the Unvibe and Flyer Carousel prompts and illustrated examples.
