# Social Media Guide

Platform-specific content creation for Facebook, LinkedIn, Instagram, and TikTok.
The core voice (intentional simplicity, layered emotion, controlled intensity,
human over hype) applies across all platforms. What changes is the adaptation.

> **Brand customization**: Sections marked with `{variable}` should be substituted
> from the project's brand profile (`.claude/brand-profile.md`).

## Table of Contents

1. [Platform Adaptation Principles](#1-platform-adaptation-principles)
2. [Facebook](#2-facebook)
3. [LinkedIn](#3-linkedin)
4. [Instagram](#4-instagram)
5. [TikTok](#5-tiktok)
6. [Carousel Content Generation](#6-carousel-content-generation)
7. [Cross-Platform Rules](#7-cross-platform-rules)
8. [AI Disclosure Requirements](#8-ai-disclosure-requirements)

---

## 1. Platform Adaptation Principles

### Adaptation Spectrum

| Platform | Length | Tone | Primary Pattern |
|----------|--------|------|-----------------|
| Facebook | Long-form (150-500 words) | Warm, narrative | Validation Through Specificity |
| LinkedIn | Medium (100-300 words) | Professional, insightful | Progressive Realization |
| Instagram | Short (50-150 words) | Sensory, intimate | Soft Reframe |
| TikTok | Micro (under 150 chars) | Sharp, immediate | Identity Disruption |

### Never Repurpose Directly

Content written for one platform must be adapted, not copy-pasted.
A Facebook post shortened for TikTok will feel wrong on both platforms.

---

## 2. Facebook

### Format
- Long-form narrative (150-500 words)
- Full emotional arc (all 4 beats)
- 1-2 images or 1 video per post
- Link in body text (not comments)

### Structure Template

```
[HOOK - 1-2 lines]
Pattern: Validation Through Specificity or Identity Disruption
"I spent 3 hours [doing the task] last Tuesday. Today I did it in 3 minutes."

[STORY/BODY - 3-8 short paragraphs]
Full four-beat arc. Short paragraphs. Line breaks for rhythm.
Here's what changed: I stopped using [N] different apps and started using one.

{brand_name} takes my raw [input], [processes it], and [produces outputs]
ready to [use/publish].

I [minimal action]. I get [full output].

The [N]-hour workflow is now a [N]-minute workflow.

And honestly? The [output] is better.

[LANDING - 1-2 lines]
Pattern: Precision Statement or Soft Reframe
"The best tools don't make you work harder. They make the work disappear."

[CTA - 1 line]
Soft, conversational.
"Try it free at {domain}"
```

### Facebook-Specific Rules
- The hook must work in the preview (first 2 lines visible before "See more")
- Use line breaks generously for mobile readability
- Do not use hashtags on Facebook (they reduce reach)
- Pair long-form posts with a single strong image

---

## 3. LinkedIn

### Format
- Medium-form thought leadership (100-300 words)
- Hook must land within first 210 characters (before "see more")
- Professional but not corporate
- 1 image or carousel

### Structure Template

```
[HOOK - 210 characters max]
Pattern: Identity Disruption or Precision Statement
"The average [target user] uses [N] tools to [complete one task]."

[INSIGHT - 2-4 short paragraphs]
Pattern: Progressive Realization
[Step 1] > [Step 2] > [Step 3] > [Step 4] > [Step 5] > [Step 6] > [Step 7] > [Step 8].

That's [N] steps across [N] apps for a single [output].

We built {brand_name} to collapse that into one step. [Simple input]. [Comprehensive output]. [Key differentiators].

[TAKEAWAY - 1-2 lines]
What the reader should think differently about.
"The future of [industry] isn't more tools. It's fewer."

[CTA - 1 line]
Professional, value-driven.
"See it work: {domain}"
```

### LinkedIn-Specific Rules
- First 210 characters are critical (the "see more" threshold)
- Use line breaks between every sentence for mobile readability
- 3-5 relevant hashtags at the end (not inline)
- Frame content as industry insight, not product promotion

---

## 4. Instagram

### Instagram Feed Post

```
[MICRO-STORY - 2-4 sentences]
Pattern: Soft Reframe or Validation Through Specificity
Sensory language. Intimate tone.
"One [input]. [N] [outputs]. A full [time period] of [results]. [Time invested]. This is what happens when your tools actually work together."

[HASHTAGS - 3-5 relevant tags]
#{industry_tag_1} #{industry_tag_2} #{industry_tag_3} #{brand_name}
```

### Instagram Reel Caption

```
[SHORT CAPTION - 1-2 sentences]
Paired with on-screen text in the video.
"[Time] from [raw input] to [finished output]. [Simple action], [broad result]. Link in bio."
```

### Instagram Stories
- Use polls, questions, and sliders for engagement
- Keep text to 1-2 short sentences per story frame
- Use brand colors and typography consistently

### Instagram-Specific Rules
- Captions should be 50-150 words for feed posts
- Use 3-5 targeted hashtags (not 30 generic ones)
- Alt text on every image for accessibility
- Carousel posts: each slide should stand alone but build a narrative.
  For AI-generated carousel imagery, see the [Carousel Image Prompt Generation](image-prompting.md#8-carousel-image-prompt-generation) section in the image prompting guide

---

## 5. TikTok

### Format
- Micro-copy (under 150 characters for caption)
- 3-second visual hook imperative
- On-screen text carries the message; caption supports

### Structure Template

```
[CAPTION - under 150 chars]
Pattern: Identity Disruption
"POV: you just [achieved the transformation] #{industry_tag_1} #{industry_tag_2} #{brand_name}"

[ON-SCREEN TEXT SEQUENCE]
Frame 1 (0-3s): "I used to spend [time] on [task]..."
Frame 2 (3-7s): "Now I [simple action] and get [full output] back"
Frame 3 (7-end): "{brand_name}. {tagline}. Link in bio."
```

### TikTok-Specific Rules
- The first 3 seconds determine whether the viewer stays
- Caption is secondary to on-screen text and audio
- Use trending sounds when they align with brand voice
- Never use trending sounds that contradict brand tone
- 3-5 hashtags including 1-2 niche tags

---

## 6. Carousel Content Generation

Generate slide-by-slide text content for branded carousel posts. The output
is structured copy that feeds into a rendering pipeline (HTML/CSS templates,
Puppeteer, Canva, or any visual tool). The content engine produces the words;
the rendering pipeline produces the visuals.

### When to Use Carousel Format

Carousels work when the content has:
- A natural sequence (steps, process, timeline)
- A myth-to-truth structure (misconceptions, then reality)
- A question that requires a layered answer
- A comparison or before/after arc
- Educational depth that benefits from pacing

Do not force carousel format on content that works better as a single image
with a caption. If the idea fits in 2-3 sentences, it is not a carousel.

### Carousel Anatomy

Every carousel has four structural zones:

**Zone 1: Hook Slide (Slide 1)**
The single most important slide. It determines whether anyone swipes.
Must create a question, tension, or recognition in the viewer's mind.
Rules:
- Lead with a question the audience already asks, or a bold statement they react to
- Never open with your brand name or a greeting
- Include the topic label and brand mark for context, but the hook text dominates
- Keep it to 1-3 lines of large text maximum

**Zone 2: Body Slides (Slides 2 through N-2)**
Each slide delivers one idea. Not two. One.
Rules:
- One concept per slide, stated clearly
- Use short lines, arrows (→), or bullet points for scannability
- Build on the previous slide without repeating it
- Alternate between assertion slides and evidence/detail slides for rhythm
- Use contrast and negation early ("It's not X. It's Y.") to clear misconceptions before building

**Zone 3: Value/Proof Slide (Slide N-1)**
The payoff. Concrete numbers, outcomes, or the "so what" statement.
Rules:
- Specific numbers, metrics, or tangible outcomes
- Or an analogy that crystallizes the concept (e.g., "Think of it like owning a rental property")
- This is where skepticism converts to interest

**Zone 4: CTA Slide (Final Slide)**
Clear, confident, not pushy. Directs to next action.
Rules:
- 2-3 short lines maximum
- Tell them where to go and what they will find
- Match the brand's CTA style (inviting, not demanding)

### Carousel Narrative Patterns

**Pattern 1: Question and Answer (8-10 slides)**
Slide 1: The question everyone asks. Slides 2-3: What it is NOT (clearing
misconceptions). Slides 4-6: What it actually IS (building understanding).
Slides 7-8: Why it matters (value). Slide 9: Proof/scarcity. Slide 10: CTA.

**Pattern 2: How It Works (6-8 slides)**
Slide 1: The outcome hook ("Here's how [result] actually happens"). Slides
2-5: Step-by-step process, one step per slide. Slide 6: The compound result.
Slide 7: CTA.

**Pattern 3: Myth Busting (7-10 slides)**
Slide 1: The common belief. Slide 2: "Actually, no." Slides 3-6: The real
story, one truth per slide. Slide 7-8: What this means for you. Slide 9: CTA.

**Pattern 4: Listicle (6-10 slides)**
Slide 1: "N [things/reasons/ways] to [outcome]." Slides 2-N-1: One item per
slide with a brief explanation. Final slide: CTA or summary.

**Pattern 5: Story Arc (8-12 slides)**
Slide 1: Hook into the story ("We get this question every day"). Slides 2-4:
Setup and context. Slides 5-8: The core content with escalating value. Slide
9-10: Resolution and proof. Final slide: CTA.

### Slide Copy Rules

- **Maximum 3-4 lines of primary text per slide.** If it needs more, split into
  two slides. Viewers swipe, they do not read paragraphs.
- **Use sentence fragments.** Full sentences are for captions, not slides.
  "Enterprise-grade. CPU. GPU. Storage." reads better on a slide than
  "It contains enterprise-grade CPUs, GPUs, and storage."
- **Arrows (→) for cause-and-effect lists.** They scan faster than bullet points
  when showing processes or outcomes.
- **Bold or highlight one word per slide** for emphasis. The highlighted word
  should be the one that carries the emotional or conceptual weight.
- **Slide 1 text should be 2x larger** than body slides in the final render.
  Write the hook accordingly: fewer words, more impact.
- **Never end a slide with a period** unless it is a deliberate precision
  statement. Periods slow momentum on carousels.
- **Each slide must make sense if someone screenshots it alone.** Context from
  previous slides should enhance, not be required.

### Caption Rules

The caption accompanies the carousel as a whole. It is not a repeat of the
slide content.

Structure:
```
[1-2 sentence summary of what the carousel covers]
[1 sentence with the key takeaway or value statement]
[CTA: where to go for more]
[3-5 hashtags]
```

Caption should:
- Restate the carousel's core message in a single breath
- Add context the slides do not cover (e.g., "link in bio" details)
- Use 3-5 targeted hashtags (platform-specific)

Caption should NOT:
- Repeat slide content word-for-word
- Be longer than 4-5 lines
- Include a wall of hashtags

### Slide Template Types

Every slide maps to one of three visual template types. This tells the
rendering pipeline which layout to apply.

| Template | Used For | Visual Characteristics |
|----------|----------|----------------------|
| `hook` | Slide 1 only | Large headline text, topic label, brand mark, product image or icon. Maximum visual impact. |
| `body` | Slides 2 through N-1 | Medium text, supports arrows (→), bullet lists, short paragraphs. One idea per slide. |
| `cta` | Final slide only | Short closing text, brand mark, link/handle reference. Clean and direct. |

Every carousel output **must** label each slide with its template type.
This is not optional: the template type determines how the slide renders.

### Output Formats

Generate carousel content in the format requested. Default to numbered text
format. Use JSON format when the output feeds directly into a rendering pipeline.

**Format 1: Numbered Text (default)**

Every slide includes its template type in brackets after the slide number.

```
Slide 1 [hook]:
[topic label]
[hook headline]
[optional subtext]

Slide 2 [body]:
[body text, one concept]

Slide 3 [body]:
[body text, one concept]

...

Slide N [cta]:
[closing line]
[CTA direction]

Caption:
[caption text]
[hashtags]
```

**Format 2: JSON (for rendering pipelines)**

```json
{
  "carousel": {
    "topic": "[topic or title]",
    "platform": "[instagram/linkedin]",
    "slide_count": N,
    "slides": [
      {
        "slide": 1,
        "template": "hook",
        "topic_label": "[category or series label, e.g., 'WEEKLY TIPS']",
        "headline": "[large hook text]",
        "subtext": "[optional smaller supporting text or null]",
        "highlight_word": "[word to bold/accent color]"
      },
      {
        "slide": 2,
        "template": "body",
        "headline": "[primary text]",
        "subtext": "[supporting detail or null]",
        "highlight_word": "[word to bold/accent color or null]"
      },
      {
        "slide": 3,
        "template": "body",
        "headline": "[primary text]",
        "subtext": "[supporting detail, list items, or null]",
        "highlight_word": "[word to bold/accent color or null]"
      },
      {
        "slide": N,
        "template": "cta",
        "headline": "[closing text]",
        "subtext": "[CTA direction or null]",
        "highlight_word": null
      }
    ],
    "caption": {
      "text": "[caption copy]",
      "hashtags": ["#tag1", "#tag2", "#tag3"]
    }
  }
}
```

### Platform-Specific Carousel Notes

**Instagram:**
- 10 slides maximum (platform limit)
- 1080x1080px (1:1) or 1080x1350px (4:5) recommended
- First slide appears in the feed grid, so design it to work as a standalone thumbnail
- Swipe rate drops significantly after slide 5; front-load the best content

**LinkedIn:**
- Upload as a PDF document for carousel behavior
- 1080x1080px or 1280x720px (landscape) format
- Professional tone; carousels perform well for frameworks and processes
- Include your name/brand on every slide (LinkedIn carousels get shared widely)

> For AI-generated imagery to accompany carousel slides, see the
> [Carousel Image Prompt Generation](image-prompting.md#8-carousel-image-prompt-generation)
> section in the image prompting guide.

### Carousel Quality Checklist

- [ ] Slide 1 creates a question, tension, or recognition. Would you swipe?
- [ ] Each slide delivers exactly one idea
- [ ] No slide exceeds 3-4 lines of primary text
- [ ] The narrative builds: each slide earns the next swipe
- [ ] The final slide has a clear, inviting CTA
- [ ] The caption adds context without repeating slide content
- [ ] All copy follows the brand voice rules from the main content engine guide
- [ ] Hashtags are targeted, not generic (3-5 maximum)
- [ ] If JSON format: all fields are populated, highlight_word is intentional

---

## 7. Cross-Platform Rules

### Posting Frequency

Recommended posting frequency (adjust based on your team capacity and audience engagement):

- **Facebook:** 3-4 posts per week (long-form stories, product demos, user wins)
- **LinkedIn:** 3-5 posts per week (thought leadership, workflow comparisons, industry insights)
- **Instagram:** 5-7 posts per week (mix of feed carousels, reels, stories)
- **TikTok:** 5-7 posts per week (quick demos, before/after workflows, creator tips)

### Content Pillars

Define 4-6 content pillars that organize your social content. Each pillar should serve a distinct purpose. Here is a universal framework to customize:

1. **Workflow/Process Transformation**: Before/after comparisons showing how {brand_name} replaces painful workflows with elegant ones
2. **Education**: Tips on strategy, methodology, and optimization that help your audience regardless of whether they buy
3. **Product in Action**: Screen recordings, demos, and walkthroughs of features that show the product working in real scenarios
4. **Builder/Founder Story**: Behind-the-scenes of building {brand_name}, product decisions, roadmap transparency
5. **Social Proof**: User testimonials, outcome metrics, transformation results

> Example pillars (alternative framing):
> 1. Education (how the product/methodology works)
> 2. Validation (naming the reader's experience)
> 3. Founder story (behind the scenes, vision, build)
> 4. Social proof (testimonials, UGC, client stories)
> 5. Product feature (specific capabilities, demonstrations)

### Image and Video Pairing
- Every post should have a visual component
- Use image-prompting-guide for static visuals
- Use video-prompting-guide for video content
- Never use generic stock photography

---

## 8. AI Disclosure Requirements

### General Principle
Disclose AI-generated content transparently. This builds trust and
complies with emerging platform policies and regulations.

### Platform-Specific Disclosure
- **Instagram/Facebook (Meta)**: Use the "AI-generated" label when available.
  Include "Created with AI" in caption when label is not available.
- **TikTok**: Use the "AI-generated content" label. Include disclosure in caption.
- **LinkedIn**: Include "AI-assisted" or "Created with AI" in the post.

### What to Disclose
- AI-generated images (always)
- AI-generated video (always)
- AI-assisted copy (when substantially generated, not just edited)

### How to Disclose
Keep it natural and confident, not apologetic:
"Visual created with AI" or "AI-generated imagery" at the end of the caption.
