# Image Prompting Guide

How to write AI image generation prompts for your brand using Gemini, Flux,
DALL-E, and similar diffusion models. Derived from research on commercial-grade
image generation and adapted to your brand's visual system.

> **Brand customization**: Sections marked with `{variable}` should be substituted
> from the project's brand profile (`.claude/brand-profile.md`). Replace brand colors,
> visual style descriptors, and signature materials with your brand's specifics.

## Table of Contents

1. [The 7-Layer Prompt Architecture](#1-the-7-layer-prompt-architecture)
2. [Gemini and Flux Specifics](#2-gemini-and-flux-specifics)
3. [Human Portrait Realism](#3-human-portrait-realism)
4. [Multi-Subject Composition](#4-multi-subject-composition)
5. [Brand Visual Consistency at Scale](#5-brand-visual-consistency-at-scale)
6. [Material and Texture Language Bank](#6-material-and-texture-language-bank)
7. [Negative Constraint Library](#7-negative-constraint-library)
8. [Example Prompts](#8-example-prompts)

---

## 1. The 7-Layer Prompt Architecture

Every brand image prompt follows a 7-layer structure. The layers are ordered
by priority: information placed earlier in the prompt carries more weight with the model.

### Layer 1: Creative Intent and Brand Reference

Open with what you are making and why. Anchor the model to the creative concept.

> Example (customize for your brand): "I want you to create a social media graphic using the {brand_name} {primary_color_name} gradient on {secondary_color_name} in the style of {brand_visual_style}."
> Example: "I want you to create a beautiful social image using the {brand_name} logo in the style of {reference_style}."

### Layer 2: Technical Cinematic Frame

Specify the camera and composition before the subject.

Key specifications:
- Lens: 35mm (environmental), 50mm (natural), 85mm (portrait), 135mm (compressed)
- Composition style: editorial, movie poster, magazine cover, product hero
- Aspect ratio when relevant: 16:9 (cinematic), 4:5 (Instagram), 9:16 (stories/reels)

### Layer 3: Environment and Background

Specify the background with precision. Vague backgrounds produce vague results.

Options:
- Clean studio (default for product and social imagery)
- Soft gradient (for editorial variation)
- Environmental context (for lifestyle shots, specify location precisely)

Always specify depth of field behavior with the background.

### Layer 4: Lighting and Post-Production Direction

Lighting shapes mood more than any other element. Use directional, specific language.

Effective lighting specifications:
- Direction: "soft directional from camera left at 45 degrees"
- Quality: "diffused," "hard with defined shadows," "backlit with rim separation"
- Color temperature: "warm golden hour," "cool blue-grey," "neutral studio"
- Post-production: "film grain," "high-end retouching," "editorial color grade"

Avoid vague terms: "good lighting," "cinematic lighting," "dramatic lighting."

### Layer 5: Subject Description

Describe subjects left-to-right with extraordinary specificity. Each subject gets:
ethnicity, hair, eyes, complexion, body type, exact pose direction, gesture semantics.

Subject description rules:
- Always specify ethnicity explicitly for accurate representation
- Describe body angle in degrees: "turned approximately 30 degrees to the left"
- Describe arm/hand/finger position precisely
- Describe gesture semantics: "as if she is pointing at someone"
- Each subject should have distinct body type, proportions, and pose
- Specify expression through observable behavior, not emotional labels

### Layer 6: Material, Texture, and Metaphor Language

Materials and textures separate professional output from generic results.
Describe optical properties, not just names.

Material language should specify:
- How light interacts with the surface (sheen, matte, reflective, translucent)
- How the material moves (flowing, rigid, draped, liquid, cascading)
- Metaphor connections that tie materials to your brand's symbolic language

> Example metaphor: "paint as fabric, color as liquid, texture as emotion"
> Example metaphor: "{primary_color_name} as intelligence, {secondary_color_name} as focus, light as creation emerging from darkness"

### Layer 7: Emotional Viewer Directive + CRITICAL DIRECTIVES

Close with two components: the emotional impact on the viewer, and explicit
negative constraints.

**Emotional directive:**
Describe what the viewer should feel when they see the image. Connect this
to the brand's emotional promise. Reference the voice-and-emotion guide
for methodology.

> Example: "The image should evoke effortless mastery and quiet confidence. The viewer should feel that sophisticated [outcome] is within their reach."
> Example: "The image should evoke desire and emotion. The viewer should be able to imagine themselves standing in front of the scene where the classical beauty makes them speechless."

**CRITICAL DIRECTIVES (always include):**

Substitute from your brand profile (`.claude/brand-profile.md`):

```
CRITICAL DIRECTIVES:
- Do not include: robots, cyborgs, circuit boards, glowing neon brains, futuristic hologram cliches, floating binary code, generic AI imagery
- No stock photos
- No appearance of AI generation
- All UI screenshots must reflect the actual {brand_name} interface aesthetic: {brand_color_palette_description}
- Never depict {negative_emotional_framing}; always show {positive_emotional_framing}
```

> Example directives:
> - Do not include: robots, cyborgs, circuit boards, futuristic neon, AI brain imagery
> - Women must be hyper realistic
> - Women must be ethnically accurate in body type, complexion, and hair style

---

## 2. Gemini and Flux Specifics

### Gemini Image Generation
Gemini excels at concept-level understanding and brand-consistent output:

- **Describe intent clearly.** Gemini responds well to natural language descriptions
  of the desired outcome rather than purely technical photography jargon.
- **Use the full 7-layer structure.** The model benefits from hierarchical,
  organized prompts where each layer builds on the previous.
- **Brand consistency:** Include "{brand_name} brand style: {brand_color_palette_description}"
  in every prompt for visual coherence.
- **Iteration:** Generate 3-4 variants per concept and select the strongest.

### Flux and DALL-E Specifics
For Flux and DALL-E models used alongside Gemini:

- **Prioritize precision over atmosphere.** Clear numerical specifications
  ("3 subjects," "30 degrees," "85mm lens") outperform vague atmospheric language.
- **CFG scale guidance (Flux):** For photorealistic output, keep CFG in the 5-8 range.
- **Sampling steps (Flux):** 25-40 steps for production work. Diminishing returns above 50.
- **Seed management:** Fix seeds for approved compositions, then vary targeted
  prompt elements while maintaining the seed for controlled iteration.

---

## 3. Human Portrait Realism

### Skin Texture
Always specify: "natural skin texture with visible pores, fine lines appropriate
to age, subtle irregularities and micro-variations in skin tone, soft luminosity
without airbrushed appearance."

### Eyes
Specify: "bright, natural eye reflection with multiple catch lights suggesting
appropriate lighting direction, moist eye surface with subtle glistening, eyes
conveying genuine emotion rather than blank stare."

### Facial Asymmetry
Specify: "naturally asymmetrical facial features without appearing disfigured,
with subtle variation in cheekbone prominence and slight variation in eye size."

### Hands
Specify: "hands with correct digit count, natural proportion, anatomically
plausible joint structure, no webbing or malformation between digits."

### Micro-Expressions
Use FACS-informed language: "slight cheek raiser creating natural eye crinkles
combined with subtle lip corner puller for genuine warmth" rather than generic
"happy expression."

---

## 4. Multi-Subject Composition

### Spatial Arrangement
Describe positions relative to stable anchors: "three women positioned side by side,
center figure facing camera directly, left and right figures angled approximately
30 degrees inward."

### Left-to-Right Sequencing
Always describe subjects in reading order for unambiguous spatial assignment.

### Pose Mirroring and Variation
Use deliberate mirroring for compositional balance with variation in body type.

### Diversity
Always specify: "all subjects must be well proportioned with an emphasis on not
being of identical body type."

---

## 5. Brand Visual Consistency at Scale

### Seed-Based Workflow
1. Generate baseline image with specific seed
2. Get creative team approval
3. Generate variants by modifying targeted prompt elements while preserving seed
4. Maintain approved seeds in a reference library

### Template Prompt System
Use fixed elements with bracketed variables:

```
[CREATIVE INTENT: {brand_name} social media graphic for {platform}]
[FRAME: cinematic portrait, {lens}mm lens, {composition} composition]
[BACKGROUND: {background_type}, no depth of field]
[LIGHTING: {lighting_setup}, film grain, high-end professional photography]
[SUBJECTS: {subject_descriptions}]
[MATERIALS: {material_descriptions}]
[EMOTIONAL DIRECTIVE: {viewer_impact}]
[CRITICAL DIRECTIVES: standard {brand_name} block]
```

### Batch Quality Gates
When generating 10+ images, review at 25% intervals. If quality degrades,
stop and adjust parameters before completing the batch.

---

## 6. Material and Texture Language Bank

### Fabric and Clothing
- Liquid flow: "fabric appears to be liquid flowing over the body"
- Structured: "tailored wool with defined edges and crisp silhouette"
- Metallic: "metallic fabric catching light with shifting color reflections"

### Skin and Body
- Natural: "natural skin texture with visible pores and micro-variations"
- Luminous: "soft luminosity with subtle micro-highlights on cheekbones"
- Warm: "warm undertones visible in natural light, healthy glow without filter"

### Brand Signature Materials

Substitute from your brand profile (`.claude/brand-profile.md`). Define 3-5 signature material descriptions that embody your brand's visual language:

> Example (tech brand with gold/midnight palette):
> - Gold metallic: "brushed metallic gold surface catching warm directional light, subtle reflections shifting across the grain, luxurious without being gaudy"
> - Midnight depth: "deep midnight black with barely perceptible blue undertone, rich and dimensional rather than flat"
> - Gold-on-dark gradient: "warm gold ({primary_color}) transitioning smoothly into midnight ({secondary_color}), the boundary between them soft and luminous"
> - Glass UI: "frosted glass panel with subtle gold-tinted edge highlights, floating above a dark background with soft depth shadow"
> - Light emergence: "soft warm light breaking through a dark surface, suggesting creation from raw material"

> Example (paint/color brand):
> - Flowing: "multicolored paint flowing and cascading, liquid texture, perfectly blended"
> - Splash: "paint splash with dynamic movement, vibrant droplets"
> - Gradient: "harmonious color gradient transitioning smoothly across the surface"

### Environment
- Studio: "clean white studio backdrop with controlled lighting, no texture"
- Soft: "soft gradient background transitioning from white to subtle warm tone"
- Atmospheric: "gentle atmospheric haze creating depth separation"

---

## 7. Negative Constraint Library

### Standard Block (Include in Every Prompt)

```
CRITICAL DIRECTIVES:
- Do not include: robots, cyborgs, circuit boards, glowing neon brains, futuristic hologram cliches, floating binary code, generic AI imagery
- No stock photos
- No appearance of AI generation
- All human subjects must be hyper realistic
- No identical body types across subjects
```

### Portrait-Specific Additions
```
- No airbrushed or plastic skin texture
- No symmetrically perfect faces
- No blank or vacant stare
- No anatomically incorrect hands or fingers
```

### Social Media Additions
```
- No text overlays (add in post-production)
- No watermarks or borders
- Compose with safe zones for platform cropping
```

---

## 8. Example Prompts

### Example 1: Hero Social Image

Example (customize for your brand):

```
I want you to create a beautiful social image using the {brand_name}
{primary_color_name} gradient on {secondary_color_name} in the style of
{brand_visual_style}.

This is a cinematic product hero shot on 85mm lens, editorial composition.

The background is {secondary_color} ({secondary_hex}), no depth of field.

Warm studio lighting with soft {primary_color_name} rim light from camera
left, subtle film grain, high-end intentional professional photography
and editing.

A sleek laptop or tablet displaying the {brand_name} dashboard interface,
screen glowing with warm {primary_color_name} UI elements against a dark
interface. The device sits on a minimal dark surface, angled slightly
toward camera. Clean, uncluttered, premium tech product photography.

The device surface catches subtle {primary_color_name}-tinted reflections
from the screen. The surrounding darkness frames the glowing interface,
creating a sense of emergence: [brand metaphor]. The {primary_color_name}
({primary_hex}) accents on screen feel warm and intentional against the
{secondary_color_name} environment.

The viewer should feel that this tool is refined and powerful, that using
it elevates the quality of their work. The image conveys quiet mastery.

CRITICAL DIRECTIVES:
- Do not include: robots, cyborgs, circuit boards, glowing neon brains, generic AI imagery
- No stock photos
- No appearance of AI generation
- UI on screen must feel realistic and premium, not a generic mockup
- No cluttered desk or lifestyle props: the product is the only focus
- {primary_color_name} accents should be warm and sophisticated, never garish or neon
```

> See the voice-and-emotion guide for emotional directive methodology.

### Example 2: Product Feature Visualization

Example (customize for your brand):

```
Create a {brand_name} product visualization image.

Shot on 50mm lens, clean product photography composition with editorial quality.

Background is a soft warm gradient from white to pale blush, no depth of field.

Soft directional studio lighting from camera left at 45 degrees, warm color
temperature, film grain, high-end retouching.

A user's hands resting confidently on a keyboard, screen visible in
the background showing a [product dashboard] with multiple generated assets:
[output types listed]. The screen glows with warm {primary_color_name} UI
elements on a {secondary_color_name} interface. The hands are relaxed,
not typing frantically. The composition suggests calm productivity, not
hustle. Natural skin texture, realistic proportions.

The image conveys effortless productivity and the feeling that [core task]
has become a calm, controlled process rather than a scramble.

CRITICAL DIRECTIVES:
- No appearance of AI generation
- Hyper realistic skin texture with natural pores and variations
- Ethnically accurate proportions
- Anatomically correct hands with proper digit count
- No stock photo aesthetic
```

### Example 3: Founder Portrait

Example (customize for your brand):

```
Create a founder portrait for {brand_name} brand storytelling.

Cinematic portrait on 85mm lens, editorial magazine quality.

Background is a naturally blurred interior environment suggesting a creative
workspace. Warm tones, depth of field separating subject from background.

Soft natural window light from camera right combined with subtle fill light,
warm color temperature, minimal film grain, high-end editorial retouching.

A confident founder in their mid-30s, wearing a simple dark crew neck,
seated in a modern creative workspace. Natural posture, leaning slightly
forward with hands loosely clasped. Expression is focused and approachable:
slight lip corner pull suggesting quiet confidence, eyes engaged with
camera. Mixed heritage, natural skin texture with visible pores, subtle
laugh lines. Hair styled simply. The workspace behind them is tastefully
minimal with a monitor showing the {brand_name} interface, soft-focused.

The viewer should feel they are looking at someone who sees what others miss.

CRITICAL DIRECTIVES:
- No appearance of AI generation
- Hyper realistic, editorial photography quality
- No stock photo aesthetic
- Natural facial asymmetry for authenticity
- No glamour or beauty campaign styling
```


