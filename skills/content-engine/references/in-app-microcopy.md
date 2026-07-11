# In-App Microcopy Guide

UI copy for buttons, errors, onboarding, tooltips, empty states, loading states,
and all in-product text. Every word inside the product carries the brand voice.

> **Brand customization**: Sections marked with `{variable}` should be substituted
> from the project's brand profile (`.claude/brand-profile.md`). Replace product
> feature names, onboarding steps, and tooltip descriptions with your product's specifics.

## Table of Contents

1. [Microcopy Principles](#1-microcopy-principles)
2. [Buttons and CTAs](#2-buttons-and-ctas)
3. [Onboarding Flow](#3-onboarding-flow)
4. [Error States](#4-error-states)
5. [Loading and Progress States](#5-loading-and-progress-states)
6. [Empty States](#6-empty-states)
7. [Tooltips and Help Text](#7-tooltips-and-help-text)
8. [Notifications and Alerts](#8-notifications-and-alerts)

---

## 1. Microcopy Principles

### Voice in Product

The brand voice inside the product is the same voice as marketing, but at
lower intensity. Think of it as the brand speaking quietly in a focused room
rather than across a crowded space.

### Rules
- Clarity over cleverness (always)
- Outcome-based language over mechanic-based language
- Respect the user's time and intelligence
- Never condescend, never over-explain
- Use action verbs that reflect creation, not consumption
- Match the energy of a creative tool, not an enterprise dashboard

---

## 2. Buttons and CTAs

### Primary Actions

| Action | Wrong | Right |
|--------|-------|-------|
| Start the process | "Submit" | "Start Creating" |
| View results | "View Results" | "See Your {output_type}" |
| Upgrade | "Upgrade Now" | "Go {premium_tier_name}" |
| Share | "Share" | "Share to {destination}" |
| Save | "Save" | "Save Draft" |

> Examples:
> - Start: "Start Creating" instead of "Submit"
> - View: "See Your Content" instead of "View Results"
> - Upgrade: "Go Pro" instead of "Upgrade Now"

### Button Copy Rules
- Use first person ("my" not "your") for primary actions
- Describe the outcome, not the mechanic
- 2-4 words maximum
- No exclamation marks

---

## 3. Onboarding Flow

### Welcome Screen

Substitute from your brand profile (`.claude/brand-profile.md`):

```
Headline: "Welcome to {product_space_name}"
Subhead: "{onboarding_subhead_describing_primary_actions}"
CTA: "Create Your First {output_type}"
```

> Example:
> Headline: "Welcome to your content studio"
> Subhead: "Upload a video, write a script, or let AI generate one for you"
> CTA: "Create Your First Piece"

### Step Indicators

Use progress language that builds anticipation:

```
Step 1: "Your {input_concept}"
Step 2: "Your {strategy_concept}"
Step 3: "Your {output_concept}"
```

> Example:
> Step 1: "Your source"
> Step 2: "Your strategy"
> Step 3: "Your content"

### Primary Input Screen

Substitute from your brand profile (`.claude/brand-profile.md`):

```
Headline: "{input_action_headline}"
Instructions: "{accepted_formats}. {what_happens_next_description}."
```

> Example:
> Headline: "Drop your video here"
> Instructions: "MP4, MOV up to 2GB. We'll transcribe, caption, and optimize it for every platform."

---

## 4. Error States

### Principles
- Name what happened without blame
- Tell them what to do next
- Keep the brand voice even in errors

### Error Messages

| Error Type | Wrong | Right |
|-----------|-------|-------|
| Upload failed | "Error: Upload failed" | "That upload didn't make it. Check your file and try again." |
| Bad input quality | "Invalid [input]" | "We need a clearer [input] to work with. Try uploading a higher resolution." |
| Network error | "Network error" | "Looks like you're offline. We'll retry when you're back." |
| Payment failed | "Payment declined" | "That payment didn't go through. Double-check your card details and try again." |
| Generic error | "Something went wrong" | "Something hit a snag. Give it another shot, or reach out if it keeps happening." |

> Examples:
> - Upload: "That upload didn't make it. Check your file and try again."
> - Input quality: "We need a clearer image to work with. Try uploading a higher resolution."
> - Network: "Looks like you're offline. We'll retry when you're back."
> - Payment: "That payment didn't go through. Double-check your card details and try again."

---

## 5. Loading and Progress States

### Processing in Progress

Substitute from your brand profile (`.claude/brand-profile.md`) and describe your product's actual processing stages:

```
State 1: "{upload_stage_message}..."
State 2: "{processing_stage_message}..."
State 3: "{generation_stage_message}..."
Complete: "{completion_message}."
```

> Example:
> State 1: "Uploading your video..."
> State 2: "Transcribing every word..."
> State 3: "Generating your content..."
> Complete: "Your content is ready."

### Rules
- Never use generic spinners with no text
- Each state should feel like progress, not waiting
- The final state should feel like arrival

---

## 6. Empty States

### No Results Yet

```
Headline: "No {output_type} yet. Let's fix that."
CTA: "Start Creating"
```

> Example:
> Headline: "No content yet. Let's fix that."
> CTA: "Start Creating"

### No Saved Items

```
Headline: "No saved drafts yet. Your work-in-progress will show up here."
```

> Example: "No saved drafts yet. Your work-in-progress will show up here."

---

## 7. Tooltips and Help Text

### Principles
- One sentence maximum
- Answer the question "What does this do?" or "Why is this here?"
- Use plain language, no jargon

### Examples

Substitute from your brand profile (`.claude/brand-profile.md`) and list your product's key features and their tooltip descriptions:

| Element | Tooltip |
|---------|---------|
| {feature_1_name} | "{feature_1_tooltip}" |
| {feature_2_name} | "{feature_2_tooltip}" |
| {feature_3_name} | "{feature_3_tooltip}" |
| {feature_4_name} | "{feature_4_tooltip}" |
| {feature_5_name} | "{feature_5_tooltip}" |

> Example tooltips:
> - "Turn one video into posts, carousels, newsletters, and more."
> - "Your brand's voice, colors, and style rules. AI uses these to stay on-brand."
> - "Track every piece of content from idea to published."
> - "Reference material and knowledge that makes your AI smarter over time."
> - "Reusable frameworks that shape how AI writes for you."

---

## 8. Notifications and Alerts

### Push Notification Templates

Substitute from your brand profile (`.claude/brand-profile.md`):

```
[RESULTS READY]
"Your {output_type} is ready. Take a look."
> Example: "Your content is ready. Take a look."

[NEW FEATURE]
"New in {brand_name}: try the updated {feature_name}."
> Example: "New in {brand_name}: try the updated carousel editor."

[REMINDER]
"You have a draft waiting. Pick up where you left off."
> Example: "You have a draft waiting. Pick up where you left off."
```

### Notification Rules
- Never use urgency language in notifications
- One notification per event, never batched
- Respect notification preferences absolutely
- Always lead with what is ready, not what the user should do
