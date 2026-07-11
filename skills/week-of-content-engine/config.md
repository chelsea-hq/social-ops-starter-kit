# week-of-content-engine config

Standing defaults the skill reads when a value is not given at intake. Edit these to change your preferences. Any default here can be overridden per run.

## Defaults

| Setting          | Value                                          | Notes |
|------------------|------------------------------------------------|-------|
| creator_name     | [your name]                                    | Whose voice the week is written in. |
| default_channels | [e.g. newsletter, x, linkedin, instagram]      | Which channels to produce for. Drop any per run. |
| default_cta      | TBD                                            | The one action the week drives. Fill this in. |
| output_dir       | content/calendar/                              | Where each week's folder is written. |
| timezone         | [e.g. America/Chicago]                         | Dates the project slug and calendar. |

## voice_sample (fill this in)

> PLACEHOLDER. Paste 3 to 5 paragraphs of your own real writing here: a past newsletter, a LinkedIn post, a few posts you are proud of. The voice pass rewrites everything to match this. Until it is filled, the voice pass is generic and the skill will say so in `00-overview.md`.

```
[paste real samples of how you write]
```

## voice_rules (fill this in)

> PLACEHOLDER. List the specific rules that make your writing sound like you. Examples to replace with your own:

- [word or phrase you always use]
- [word or phrase you never use]
- [sentence length preference: short and punchy, or longer and conversational]
- [how formal or casual: contractions yes/no, slang yes/no]
- [signature sign-off or opener]

## Notes

Keep `voice_sample` and `voice_rules` filled in here. The brand profile at
`.claude/brand-profile.md` carries brand identity; this file carries your
personal writing voice for weekly content runs.
