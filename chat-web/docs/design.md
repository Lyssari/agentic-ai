# Design spec: Bright Ideas

## Colors
| Token | Hex | Job | Contrast |
|---|---|---|---|
| --bg | #f0edff | page background | |
| --surface | #fffaf1 | model messages, inputs | |
| --text | #24224A | all body text | 13.01:1 on --bg, 14.39:1 on --surface |
| --muted | #565575 | small labels, hints | 6.18:1 on --bg |
| --accent | #b03060 | Send button, links, focus ring | 5.31:1 on --bg |
| --on-accent | #fffaf1 | text on --accent | 5.87:1 on --accent |
| --user | #24224a | text on user messages | --text is 13.01:1 on --bg |
| --error-bg | #FDECEC | error message background | |
| --error-text | #9B1C1C | error message text | 7.13:1 on --error-bg |
| --border | #000000 | lines and outlines | |

## Type
- UI: system-ui, -apple-system, "Segoe UI", sans-serif
- Model's words: Georgia, "Times New Roman", serif
- Sizes: body 16px, model messages 17px, title 26px, small labels 14px. Line height 1.55.

## Spacing and shape
- Spacing scale: 4, 8, 12, 16, 24, 32 px
- Corner radius: 10px for messages, inputs, and buttons

## Components
- **My message:** --user background, right-aligned, max 78% wide
- **Model message:** --surface with a --border outline, serif, left-aligned
- **Buttons:** primary = --accent with --on-accent text; secondary = outline in --accent.
  Hover: 8% darker. Focus: 3px --accent outline, 2px offset. Disabled: 50% opacity, no hover.
- **Input and model picker:** --surface, --border outline; focus uses the same ring as buttons
- **Error:** --error-bg with --error-text, a short message in plain words
- **Explanation Level picker (add-on):** looks like the model picker, sits next to it

## Phone width (under 600px)
- One column, 12px side padding. Send and New chat stay on the same row as the input.
- Nothing scrolls sideways.