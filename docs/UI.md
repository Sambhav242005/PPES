# UI design standard

Use this guide when designing, implementing, or reviewing a user interface. Start with the user's task, the screen's main action, and the existing design system. The examples below translate the supplied UI design slides into instructions an agent can implement and a reviewer can verify.

## Layout and typography

### Visual hierarchy

Give the most important content the strongest visual weight through size, placement, typography, or contrast. Where the screen has one main task, use a clear heading and one visually dominant action. Give secondary actions quieter treatments while keeping them readable and discoverable.

**Example brief.** Make “Create project” the primary action. Use a descriptive page heading and style “Import project” as a secondary action.

### Whitespace

Use space to show which elements belong together and where a section ends. Keep related labels and controls close and give separate sections more room. Increase section gaps on a cramped page and check the result at narrow widths.

**Example brief.** Try doubling the gap between sections while keeping each label close to its field. Add comfortable page gutters so cards have room at both edges.

### 8-point grid

Use a shared spacing scale for margins, padding, and gaps. An 8-point grid gives you values such as 8, 16, 24, and 32. Reuse existing design tokens and keep intentional exceptions local, such as a small optical correction.

**Example brief.** Set form gaps to 16, card padding to 24, and section gaps to 32 using the project's spacing tokens.

### Type scale

Use a small, reusable set of sizes with clear roles. For a new interface, try a scale with a ratio of 1.25 and at most five sizes. A rounded example in pixels is 13, 16, 20, 25, and 31. Assign roles consistently, such as captions, body text, section titles, page titles, and display headings.

**Example brief.** Reuse the body and heading tokens throughout the page. Keep the type hierarchy clear when headings wrap or users enlarge text.

## Colour and alignment

### One accent colour

Start with neutral surfaces and one action accent where this suits the brand. Reserve its strongest treatment for the main action. Keep semantic error, warning, success, and focus cues distinct and supplement colour with text or another visible cue where needed.

**Example brief.** Use neutral grey surfaces and apply the accent to the primary button. Give secondary controls a neutral treatment and retain readable error labels.

### Contrast ratio

Contrast measures how strongly the foreground stands out against its background. Require at least 4.5:1 for normal body text under WCAG AA. Measure actual text and background pairs, including subdued copy and supported themes.

**Example brief.** Adjust muted explanatory text until it reaches 4.5:1 on its actual background. Report the measured ratio.

### Optical alignment

Judge alignment by how the content looks in the rendered component. An asymmetrical icon can appear off-centre even when its bounding box is centred. Adjust the glyph locally and preserve the control's hit area and focus outline.

**Example brief.** Start with the play triangle centred in the button and nudge the glyph slightly right if it looks left-heavy. Inspect it at the actual control size.

## States and interaction

### Empty state

Treat first use as part of the main workflow. Explain what belongs on the screen and give one useful next action. Use wording that matches the cause of the empty result, such as no projects yet or no search matches.

**Example brief.** Show “No projects yet” and a “Create project” button. When filters yield no matches, offer a way to clear them.

### Skeleton screen

When the incoming layout is predictable, show placeholders shaped like the real content. Keep the surrounding interface visible and reserve space for the loaded content to reduce layout shifts. Represent loading, empty, and error states distinctly.

**Example brief.** Show placeholder avatars and text lines inside the feed layout while it loads. Replace them with the real feed, an empty state, or a recovery action based on the response.

### Micro-interaction

Use brief motion to acknowledge a specific user action. A small pressed-state transition or a quick toggle movement is enough. An illustrative starting point is 150 ms with ease-out. Preserve understandable feedback with reduced motion enabled.

**Example brief.** Give the primary button a subtle 150 ms ease-out press response and keep a visible state change when motion is reduced.

### Affordance

Make controls recognisable before someone hovers or clicks. Use familiar shapes, labels, and interaction states. A filled, rounded primary button with a visible pressed state is one option. Give links and secondary controls their own recognisable treatment and keep keyboard focus visible.

**Example brief.** Give “Save changes” a button treatment and visible focus and pressed states. Check it with keyboard, pointer, and touch.

### Restraint

Keep visual effects and text that serve the task. Review shadows, gradients, glows, and badges for a specific purpose. Try removing one unnecessary effect from an overloaded component and see whether the hierarchy becomes clearer. Preserve feedback, labels, and accessibility cues that users depend on.

**Example brief.** Remove the decorative glow and redundant badge from the card. Keep the status label and the border that separates the card from the background.

## Review before shipping

- Inspect the actual screen at narrow and wide widths. Confirm the primary action reads first and check spacing, text wrapping, and optical alignment.
- Measure normal body-text contrast and exercise the affected workflow with keyboard and pointer. Check touch and reduced-motion behaviour where applicable.
- Exercise the first-use, loading, populated, and error states with realistic fixtures where applicable. Confirm that the user can act or recover in each state.
- Keep reusable sizes, colours, and spacing in existing tokens. Use automated contrast, token, and interaction checks where the project supports them. Review hierarchy and optical alignment in rendered screenshots.

See the [skill map](SKILL_MAP.md) for design critique and browser verification workflows and the [testing standard](TESTING.md) for selecting checks.
