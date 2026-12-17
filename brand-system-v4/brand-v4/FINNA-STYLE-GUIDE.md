# The Finna Brand System 4.0 — implementation guide for ChatGPT, Codex and Claude

<!-- Finna Brand System · Rev 76 · 17 DEC 2026. -->

Finna is a family-office platform for households: one view of everything owned, owed,
insured and inherited, with a chief of staff called Freya and a Learn system that opens
access as understanding is demonstrated.

## Start here

Use [For AI](../brand/index.html#for-ai) to copy project instructions and review your design.
Check [version.json](version.json) before starting online. Use the [machine-readable rules](brand-system.json) with this guide.
When offline, use the revision in the extracted package and identify it as an offline copy. If revisions differ, request matching files before implementing.

Use Finna Brand System 4.0 for the redesign. For At Home use [the website foundations](../brand/index.html#foundations) and the matching website files. Use version 3.0 only to maintain existing work.
This edition starts from [version 3.0](../../brand-system/brand/index.html), revision 67.

1. Match the guide and files to the same Finna revision. Use the 4.0 files together.
2. Open the [visual guide](../brand/index.html). For At Home inspect the [full Lexend prototype](../brand/prototype.html). The [worked app example](../brand/index.html#example) covers existing product screens.
3. Use [tokens](tokens.css) with [website styles](website.css) and [navigation](website.js) for At Home. The [app styles](components.css) and [app behaviour](components.js) apply to the existing product. [Structured system data](system-data.js) lists the available values and patterns.
4. Treat approved examples as guidance. Ask before using an Alpha or Beta pattern, inventing a missing state, or resolving conflicting rules. Use [Sea Glass](../brand/index.html#freya) for Freya on the website. Only the existing app’s replacement mark is pending.
5. Check desktop and mobile widths, keyboard focus and touch. Keep At Home light and check both themes for the existing app. Name the components and tokens used and flag anything unverified.

Maintain this guide in `Finna-Inc/www` under `brand-system-v4/`. The visual guide is `brand/index.html`. Its definitions, shared components and downloads are in `brand-v4/`. Keep the files on the same revision.

## At Home website foundations

For website work use [Website foundations](../brand/index.html#foundations) and [website.css](website.css). These website rules take precedence over the existing product examples below. Load chrome/fonts.css, tokens.css and website.css in that order. Apply .sg to a parent of the website content. Its white palette stays light in either guide theme. The prototype supplies no dark website theme.

- [Colour](../brand/index.html#gran). Inside .sg, --primary is #246853. The main action uses --forest (#184537) at rest and --bg-dark (#0D231B) on hover, focus and press. Black headings, #2C2C2C copy, #F2F6F5 features and #E5EDEA Freya panels.
- [Type](../brand/index.html#type). Lexend Variable 500 for .sg-h1, .sg-h2, .sg-h3 and actions. Use 400 for .sg-copy and .sg-label. The hero uses dedicated .sg-hero rules including its line breaks.
- [Spacing](../brand/index.html#spacing). Use .sg-wrap, .sg-pad and .sg-duo. The content limit is 1,500 px. At 760 px and below switch to one column and 5.13vw side margins. Keep the hero full bleed.
- [Actions](../brand/index.html#buttons). Use .sg-choices with .sg-key and .sg-link, .sg-key.sg-inverse on dark and .sg-key.sg-compact in navigation. Use .sg-watch for film playback. Use links for navigation and buttons for actions. The guide demonstrates states without opening destinations.

### Website inputs, actions and forms

Use [Buttons](../brand/index.html#buttons) for prototype actions and [Inputs and forms](../brand/index.html#forms) for their 4.0 extension. The At Home prototype contains no input forms. The waitlist uses existing Finna field types to demonstrate this extension. The app controls, app patterns and app example below apply to the existing product only.

- Load website.css after tokens.css. Put .sg-form inside .sg. Use .sg-fields for the grid, .sg-field for a labelled group, .sg-control for a native input, textarea or select and .sg-check for checkboxes, switches and radio buttons. Use .sg-range for a labelled slider with a visible output. Use native types and correct autocomplete values on real forms.
- Use Lexend 16 px for input text, 15 px medium labels and 14 px help. Use a white background, 1 px edge, 14 px corners, 16 px side padding and minimum height 52 px. At 760 px and below stack fields in one column and use 48 px controls. Maintain the light website palette in either guide theme.
- Keep labels visible. Use placeholders only as examples. Associate instructions and errors with aria-describedby. Keep read-only entries selectable. Disable unavailable controls with native disabled. Use fieldset and legend for groups. Expose mixed selection through indeterminate. Label icon buttons, make clear-search restore focus and support arrow keys for radio groups and sliders.
- Follow the 56 px forest pill, 46 px compact pill and mobile sizes in website.css. Use .sg-inverse on dark and .sg-link for the secondary action. Reserve .sg-remove for destructive actions. Use .sg-icon-key for icon-only actions with a 44 px target. Use aria-pressed only for toggle buttons. Preserve 3 px keyboard focus rings with 4 px clearance. Respect reduced motion.
- Check empty, hover, press, keyboard focus, populated, autofill, valid, invalid, selected, mixed, read-only and disabled states as applicable. Show specific text alongside an invalid field, use aria-invalid, --warning for the edge and --warning-dark for text. On submit focus the first invalid entry and clear resolved errors. Use the actual field constraints and validate again on the server.
- Handle submission once. Expose progress with aria-busy and a live status message. Keep the button width stable with .sg-busy-label and block repeat submissions. Preserve values after failure. Focus the retry notice or success confirmation and announce the result. Show success only after confirmation.
- The waitlist example is local and simulated. Exclude forms-demo.js, data-demo-state, example details and failure switches from real sites. Replace the demo with actual service behaviour. Never send the sample details.

### Website page templates

Start with [Page templates](../brand/index.html#templates) for a whole At Home page. Choose a page, then open it at the same width as the [Lexend prototype](../brand/prototype.html). Full width fills the available space. Tablet uses 820 px and Phone uses 390 px where they fit. To check a narrower width, resize the standalone page. All three views render at natural size.

- Find the exact file and source route in `designSystem.website.templates.pages` in [brand-system.json](brand-system.json). Resolve its links relative to brand-v4/. Each entry lists the visible page heading and section order. Use the template for composition, copy, image crops, interactions and responsive order. The short header and footer example omits the middle of the homepage.
- [Home](../brand/templates/index.html) combines the opening photo, statement, Freya, desks, steps, security and closing. [Office](../brand/templates/office.html) uses the desk chooser. Each [desk page](../brand/templates/records.html) starts with the same five links, with one current desk. Preserve the distinctive page content and the matching record for each desk.
- [Freya](../brand/templates/freya.html) opens directly on the conversation. [Learn](../brand/templates/learn.html), [Plans](../brand/templates/plans.html) and [Resources](../brand/templates/resources.html) share a photo opening and use different interactive content below. Follow the individual outline for every route, including the text-led introductions on Help, Contact and How it works.
- All pages keep the light website palette, shared sticky header and closing photo before the footer. The header switches at 920 px. Check the content either side of 760 px and preserve the original source order. Also test at 1440, 820, 390 and 320 px.
- The standalone HTML, template-page.css and template-page.js are generated references. The page viewer belongs to the guide. For implementation use the .sg examples with website.css and website.js. Never combine both sets of handlers or import template-page.css into the app. Preserve reviewed destinations, replace simulated actions with approved routing and confirm legal copy before release. Leave the sample records and scripted answers in the examples.

### Website layouts

Use [Layouts](../brand/index.html#layouts) alongside the [16-page prototype](../brand/prototype.html). Match the relevant page at the same viewport width. The prototype is a visual reference. Use the current guide for the revision, tokens and class names. Keep the .sg parent full width. Use semantic headings with the example classes.

- [Text and photo](../brand/prototype.html#/office) uses .sg-feature with two equal columns. The image covers its half at 55% 50%. At 760 px and below it sits under the copy with a 1.27:1 crop.
- [Page title](../brand/prototype.html#/how-it-works) uses .sg-wrap.sg-pad.sg-duo.sg-title. Centre the two columns vertically. The gap is 7%, then 5% at 761–1,100 px and 24 px when stacked.
- [Two columns](../brand/prototype.html#/security) uses .sg-wrap.sg-pad.sg-duo.sg-narrative with .sg-parts. Align the columns at the top. The stacked gap is 38 px.
- [Films](../brand/prototype.html#/resources) uses .sg-triptych inside .sg-wrap.sg-pad. Use three columns, 32 px gaps and 16:9 thumbnails. Stacked films have a 36 px gap.
- [Closing](../brand/prototype.html) uses .sg-closing with a full-width photo and .sg-wrap for the content. The shading changes from the left to the top at 760 px. Use .sg-key.sg-inverse.

### Freya on the At Home website

Follow [Freya](../brand/index.html#freya) and the [dedicated prototype page](../brand/prototype.html#/freya). The [Sea Glass portrait](../Assets/freya-sea-glass.webp) is a 672 × 672 transparent WebP. Preserve its proportions and shadow. Use [the small image](../Assets/freya-small.webp) only in the film control. The separate app mark, bar and Alpha states do not apply here.

- Use .sg.sg-ui around .sg-freya with website.css and website.js. Use --primary-12 for the introduction, white for .sg-ask, --primary-24 for the border and --primary-6 for .sg-source. Keep the sample light in both guide themes.
- On the homepage use the section heading and the link “Your first weekly briefing”. On the Freya page use the page heading, omit the link and put the three briefing topics below. Keep “She prepares. You decide.” on its own line. The prototype supplies the text.
- On desktop, align the columns at the top. Set portrait width to clamp(128px, 11.1vw, 180px) and shift it left 15%. At 760 px and below stack the introduction above the card, centre the portrait at clamp(88px, 26vw, 128px) and remove the shift. Tighten record padding at 390 px and below.
- Keep “Sample household · Scripted preview” visible. Group the three .sg-exchange details by a unique name per instance, with just the first one open initially. Click, tap, Enter or Space opens or closes the focused question. A nested .sg-source opens independently and links to the relevant desk. Keep focus visible.
- Opening a question triggers a single 1.44-second listening gesture when the portrait is visible. Opening a source or closing a question leaves it still. Use a same-origin or embedded image. With reduced motion or unavailable canvas, show the original static image.
- These examples contain fixed answers. Never use them as household data, connect them to a live assistant or imply that Freya moves money.

### Website visual identity

Use [Visual identity](../brand/index.html#identity) and the [website artwork map](website-identity.json). Asset paths in the map resolve from brand-v4/. The website uses its own ten SVGs. Reserve icons.json, the app logo ladder and the illustrated icons for the existing app.

- Use [the complete black wordmark](../Assets/at-home-wordmark.svg) on white with alt text “Finna”. Keep its aspect ratio. Header and footer widths are 128 px above 760 px and 102 px at 760 px and below. Only the header drops to 84 px below 320 px. The orange [tab icon](../Assets/at-home-favicon.svg) is a prototype reference. Confirm before using it on a public site.
- Use the supplied SVG paths with a 24 × 24 viewBox, currentColor, 1.75 stroke, round caps and joins. Name the control and hide its decorative SVG from assistive technology. Chevrons are 16 px in navigation and 19 px in disclosures. Rotate 180° when open. Menu and close are 28 px in the mobile header. Film close is 24 px.
- Use 24 px plus signs that rotate 45° on expansion. Use forest for 24 px FAQ symbols and the 19 px statement. Play is a 17 px filled white glyph with a 1-unit stroke in a forest circle. Circle diameters are 40 px above 1100 px, 34 px at 761–1100 px and 36 px at 760 px and below.
- Use the original photographs. In the opening picture select at-home-mobile.webp at 760 px and below and at-home-wide.webp above. Keep the responsive .sg-hero positioning. Match keys to Office, kitchen to About, album to Learn and Plans, and dusk to .sg-closing with its responsive gradient. Follow the prototype for other placements. Keep alt text for meaningful images and empty alt text on decorative crops.
- In .sg-people use three 4:5 portraits with captions below. Crop with object-fit cover and object-position 50% 30%. At 760 px and below, stack the rows with a square photo in the first 38% and the caption 20 px alongside. The examples reproduce the prototype’s names and roles.

### Website components

Use [Components](../brand/index.html#components) to inspect default and interactive states. Load [website.js](website.js) with defer after the website styles. Put .sg and .sg-ui on the same full-width parent. Use semantic headings with the example classes. Keep the website light when the guide changes theme. The guide-only .fd-* tabs and data-sg-preview simulate navigation. Omit these from real pages.

- Statement (.sg-ledger). Use native .sg-evidence details. The mortgage starts open. The home and total start closed. Each row opens independently. Right-align tabular figures and keep the original source visible inside its row.
- Five desks (.sg-desks). Use buttons with unique aria-controls and matching labelled regions. At 761 px and above keep one selection open beside the list. At 760 px and below insert the selected record directly under its button and allow all rows to close. Reopen the first desk when widening from an empty selection. Use the same values for the chart and its text.
- Desk navigation (.sg-tabs). Keep ordinary links with aria-current="page" on one destination. Wrap them on phones. Only the guide changes the sample sheet in place.
- Steps (.sg-how). Use native details with a shared name unique to the group. Start with step 01 open and show at most one answer.
- FAQs (.sg-trust .sg-faqs). Leave the details ungrouped. Keep the topic icon still. Rotate the trailing plus 45 degrees when open.
- Learn (.sg-paper). A single aria-pressed option updates .sg-result with polite feedback. The local demo uses data-feedback. Never copy sample answers or scoring into product logic.
- Plans (.sg-table-wrap). Keep real table headers with scope, then repeat the matching plan name using data-plan on every cell. Stack by feature at 760 px and below.
- Film (.sg-watch). Use aria-controls to open the labelled .sg-film dialog. Load the movie and captions on demand. Provide native controls, close on Escape, backdrop or close button, stop playback, rewind and restore focus.

Support Tab, Enter or Space on buttons and disclosures, visible focus and reduced motion. Check the original page at 1440, 820, 390 and 320 px. Sample records, links, plan descriptions and sample answers are design references only.

### At Home header, navigation and footer

See the [header and footer preview](../brand/at-home.html), [header](../brand/index.html#site-header) and [footer](../brand/index.html#site-footer). The example shortens the page to the header, hero and footer. Load [website.js](website.js) with defer. Use [the supplied wordmark](../Assets/at-home-wordmark.svg). Reuse the markup inside .sg with the corresponding website styles.

- Use a sticky white header with .sg-bar and .sg-word. The wordmark is 128 px wide and the desktop action uses .sg-key.sg-compact. At 920 px and below hide desktop navigation, put Log in in the mobile menu and keep Start for free visible. At 760 px and below the header is 66 px high and the wordmark 102 px wide. Below 320 px the header mark shrinks to 84 px.
- Use native details and summary with the supplied chevrons. Hover changes styling. Click, tap, Enter or Space toggles a menu. Open one at a time. Tab follows document order. Escape restores focus to the trigger. Close on selection, outside click, focus leaving or switching layouts. Keep the mobile menu scrollable.
- Use .sg-columns with the wordmark, Product, Resources and Finna in that order. At 760 px and below place the wordmark above two columns and split Finna links into two columns on the next row. Keep the notice and copyright last.
- Only previews use data-sg-preview and .sg-feedback. For a real site remove those and confirm routing and legal copy. The prototype explicitly marks its footer as awaiting clearance.

## Implementation status

For the existing product use the shared app components. Check these exceptions before copying an example. Historical revision notes describe earlier decisions.

| Pattern | Status | What to use |
|---|---|---|
| Primary Gradient (--wash-hero) | Approved | Use on existing product screens only. |
| Boreal, Snowmelt and Fjord gradients | Beta | Examples for review only. Use the approved Primary Gradient for a hero. |
| At Home Freya | Prototype | Use the [Sea Glass example](../brand/index.html#freya) and the original scripted interactions. |
| App Freya states | Alpha | The existing app logo is pending. Confirm before implementation. Keep the website portrait separate. |
| App Freya UI effects | Reference only | Keep these effects specific to her bar. They are outside the shared token set. |
| Inline prose links (.prose a) | Proposed | Use the shared .link for standalone links. Ask before adopting the inline treatment. |
| New Lucide placements | On hold | Existing placements may stay. The icon list is a reference for maintenance. |

## Existing product guidance from here onward

Everything must read **an institution that explains itself** — a textbook, not a brochure. Serious, quiet, and willing to show its working. If it would look at home in a consumer investing app or a private-bank pastiche, it is wrong.

## Colour roles

The base is black and white. Colour says who is speaking: one role per place, and the key
recolours but never reshapes. Inside a desk wrap the place in `.on-desk`, on Learn in
`.on-learn` (components.css): the scope hands the role's colour to the whole primary family,
so every key, link, chip and focus ring follows without a per-component rule.

| voice | colour | where it speaks | never |
|---|---|---|---|
| The base | Black and white (`--black`) | The bars, the menus, the pages, type and lines. The key is foreground; the current place is black with white words. | Never tinted. A grey is a tint of the foreground, not a colour. |
| Desk accent | Boreal Green (`--desk`) | Inside a desk: its keys, links and eyebrows, the chosen state, the opener's ground, your line in a chart. | The same green as Learn. Never in Freya's voice. |
| Freya | Black (`--black`) | Her key, her bar, her summaries and every Ask Freya key. White in dark mode. | She has no colour of her own, so she is never read as data. |
| Learn | Boreal Green (`--learn`) | Learn's pages, its card on Home, the tags, Opens next, the XP, the film's marks. | Shared with the desks. Elsewhere green is only ever data. |
| Earned | Bullion (`--gold`) | A certificate once it is earned, and attention: the card that needs you. | About 2% of a screen. Never a series. |
| Wrong | Fiery (`--warning`) | A field that is wrong, Freya's needs-you ring, her has-something dot. | Never a loss, never decoration. |

Money is drawn in the chart colours, and the question picks the family: how much do we
have (one green in six steps, `--map-1…6`); what are we invested in (the asset classes, liquid
green and illiquid blue, always in order of liquidity, `--c-*`); what sits inside a class (five
shades, `--h-<class>-1…5`); how did we do (you `--you` solid, the reference `--ref-1` copper,
a second `--ref-2` grey dashed; gains and losses `--gain-*`, `--mid`, `--loss-*`). What you owe
is `--owe-1/2`, never red. Words never wear a data colour: words on a fill take its `-ink` token.
Every chart colour has a dark twin in `:root[data-mode="dark"]`.

## Colour

Use these names and values exactly.

### Backgrounds & borders

| token | value | what it is for |
|---|---|---|
| `--bg` | `#FFFFFF` | Background — White. Every page starts here. |
| `--bg-sunken` | `#F0F0F0` | Background, sunken — 6% text tint · input fields, loading blocks. |
| `--border` | `#E0E0E0` | Border — 12% text tint · dividers between rows. |
| `--border-strong` | `#CCCCCC` | Border, strong — 20% text tint · the edge of a card or object. |
| `--bg-raised` | `#FFFFFF` | Background, raised — A card or panel's face. White on white; in dark mode it lifts lighter than the page. |
| `--bg-selected` | `#E6E6E6` | Background, selected — A selected item's ground: a chosen filter, a chip, a picked row. Primary 12% — the foreground's tint, so a grey. |
| `--bg-current` | `#000000` | Background, current — The current place: a menu's chosen row, the chosen lens, the page you are on. Black with white words; white with black words in dark mode. |
| `--text-current` | `#FFFFFF` | Text, current — The words on --bg-current. White on the black place; black in dark mode. |
| `--bg-dark` | `#161616` | Background, dark — Midwinter. The one dark surface: headers, footers, moments of ceremony. Near-black with nothing in it. |
| `--bg-closing` | `#2C2C2C` | Background, closing — The ground under the closing on every page — Polar Night, the foreground itself. |

### Text

| token | value | what it is for |
|---|---|---|
| `--black` | `#000000` | Black — Headings and section icons on white, the current place, the key's shelf, the mark's dark version. 21:1. |
| `--white` | `#FFFFFF` | White — Text, icons and objects on a dark ground — the inverse of --black. |
| `--text` | `#2C2C2C` | Text — All body text. 14:1 on white. Also the foreground key's face. |
| `--text-secondary` | `#555555` | Text, secondary — Meta: timestamps, units, captions. |
| `--text-tertiary` | `#737373` | Text, tertiary — The smallest labels — the floor for anything carrying information. |
| `--text-disabled` | `#9A9A9A` | Text, disabled — Disabled states only. Never carries information. |
| `--heading` | `#000000` | Heading — Headings and section icons. Black on white, white in dark mode. |
| `--text-link` | `#000000` | Text, link — Links and a secondary key's label. Black and underlined in the base; Boreal Green inside a desk and on Learn (the role scopes). White in dark mode. |
| `--text-selected` | `#000000` | Text, selected — Text on --bg-selected: a chip's words, a picked row. Black on the grey; white in dark mode. |
| `--text-error` | `#661C28` | Text, error — An error's words. Night Bordeaux on white. |

### Primary — monochrome foreground

| token | value | what it is for |
|---|---|---|
| `--primary` | `#2C2C2C` | Primary — The monochrome foreground. Primary means action: the key, the chosen control, a slider's fill. Polar Night, so the key's black shelf still shows under it. White in dark mode. |
| `--primary-hover` | `#3D3D3D` | Primary, hover — A key under the pointer: the foreground a step lighter, 92% toward white — the step every role colour takes. |
| `--primary-pressed` | `#000000` | Primary, pressed — Pressed keys and every foreground key's shelf. Black. |
| `--primary-72` | `#676767` | Primary 72% — Icon mid-tones; a bar that is not data. |
| `--primary-48` | `#9A9A9A` | Primary 48% — Bands and icon tints. The same grey as Sea Rime — the foreground's tints are the system's greys. |
| `--primary-24` | `#CCCCCC` | Primary 24% — The line a secondary key stands on. The strong border's grey. |
| `--primary-12` | `#E6E6E6` | Primary 12% — Chips, a selected item's ground, the covered state. |
| `--primary-6` | `#F2F2F2` | Primary 6% — The faintest tint. |
| `--primary-ink` | `#FFFFFF` | Primary, foreground — The words and marks on a primary face: white on the foreground, black on the white key of dark mode. |
| `--primary-glow` | `#F1FFE0` | Primary, glow — On trial since 8 Sep 2026 and still without a job. Parked in Considering: the monochrome base has no glow. |

### Desk green — the desks

| token | value | what it is for |
|---|---|---|
| `--desk` | `#246853` | Desk green — Boreal Green — the desks' colour, the same green as Learn. Inside a desk it is the primary: keys, links, eyebrows, the chosen state, the opener's ground, your line in a chart. 6.6:1 on white. Never in Freya's voice. |
| `--desk-hover` | `#33735F` | Desk green, hover — A desk key under the pointer. |
| `--desk-pressed` | `#184537` | Desk green, pressed — Pressed desk keys and their shelf. |
| `--desk-72` | `#619283` | Desk green 72% — Icon mid-tones inside a desk. |
| `--desk-48` | `#96B7AC` | Desk green 48% — The desk's words on the dark ground: 8.3:1 on the page. |
| `--desk-24` | `#CADBD6` | Desk green 24% — The edge of a desk's opener and of Home's desk cards. |
| `--desk-12` | `#E5EDEA` | Desk green 12% — A desk's chips and its selection. |
| `--desk-6` | `#F2F6F5` | Desk green 6% — The faintest desk tint. A desk opener's ground is Boreal Green 7% into the raised background. |
| `--desk-text` | `#246853` | Desk green, text — Words in the desk's colour: links, eyebrows, a chip's words. Boreal Green on white (5.5:1 on its 12% tint); the 48% step in dark mode. |

### Learn green — Learn

| token | value | what it is for |
|---|---|---|
| `--learn` | `#246853` | Learn green — Boreal Green — Learn's, and the desks' too since REV 63: its pages, its card on Home, the tags, Opens next, the XP, the film's leaves and marks. 6.6:1 on white. |
| `--learn-hover` | `#33735F` | Learn green, hover — A Learn key under the pointer. |
| `--learn-pressed` | `#184537` | Learn green, pressed — Pressed Learn keys and their shelf. |
| `--learn-72` | `#619283` | Learn green 72% — A path's open steps; icon mid-tones on Learn. |
| `--learn-48` | `#96B7AC` | Learn green 48% — Learn's words on the dark ground: 8.3:1 on the page. |
| `--learn-24` | `#CADBD6` | Learn green 24% — The edge of Learn's card on Home. |
| `--learn-12` | `#E5EDEA` | Learn green 12% — A Learn tag, a leaf's fill. |
| `--learn-6` | `#F2F6F5` | Learn green 6% — The faintest Learn tint; the cover's disc. |
| `--learn-text` | `#246853` | Learn green, text — Learn's words: eyebrows, links, a tag's words. Boreal Green on white; the 48% step in dark mode. |

### Accents — bullion, fiery and the purples

| token | value | what it is for |
|---|---|---|
| `--gold` | `#BC9635` | Bullion — Earned: certificates. And attention — the edge of a card that needs you and the shelf of the attention key. About 2% of any surface. |
| `--gold-light` | `#E3C98C` | Gold, light — Champagne. The certificate medal, top of the gradient; the attention label and the attention key’s face. |
| `--gold-dark` | `#E1EAE4` | Mint Cream — A pale, cool ground — quieter than white. The public site's quiet band; never inside the app, where a tinted ground belongs to a role. |
| `--warning` | `#E54B28` | Fiery — Errors and nothing else: a field that is wrong, Freya’s needs-you ring, her has-something dot. Never a loss (that is bordeaux) and never a series in a chart. |
| `--warning-dark` | `#661C28` | Night Bordeaux — Error text on white, and the pressed face of a destructive key. The deep end of the losses. |
| `--midnight-violet` | `#2B0515` | Midnight Violet — The tip in dark mode — the box that names a folded icon, with white words. |
| `--purple-dark` | `#5B3E9E` | Purple Crystal — A thing being tried: the Lab, Beta, the Claude files. On white. |
| `--purple-bg` | `#1E1830` | Dark Purple — The surface behind a purple thing on the dark ground. |

### Chart colours · your wealth

| token | value | what it is for |
|---|---|---|
| `--map-1` | `#184537` | Your wealth 1 — The largest block of what you own: Records, Home's map, the statement. One green in six steps — the brand green's own steps, as before 3 Oct (REV 63) — darker is larger on white; lighter is larger in dark mode. |
| `--map-2` | `#246853` | Your wealth 2 — The second step. |
| `--map-3` | `#33735F` | Your wealth 3 — The third step. |
| `--map-4` | `#619283` | Your wealth 4 — The fourth step. Black words from here on. |
| `--map-5` | `#96B7AC` | Your wealth 5 — The fifth step. |
| `--map-6` | `#CADBD6` | Your wealth 6 — The smallest block, and the +n block that folds the rest. |

### Chart colours · the asset classes

| token | value | what it is for |
|---|---|---|
| `--c-cash` | `#BB9C4D` | Cash — Liquid, ochre. |
| `--c-bonds` | `#52819B` | Bonds — Liquid, slate blue. |
| `--c-eq` | `#1E6737` | Listed equities — Liquid, pine green. |
| `--c-hf` | `#38B4B3` | Hedge funds — Illiquid, teal. |
| `--c-re` | `#BD89CE` | Real estate — Illiquid, heather violet. |
| `--c-pc` | `#B65F32` | Private credit — Illiquid, copper. |
| `--c-pe` | `#3B4CA6` | Private equity — Illiquid, indigo. |
| `--fam-liquid` | `#298954` | Liquid — The liquid family as one colour, when a chart shows only the two. |
| `--fam-illiquid` | `#2B58B1` | Illiquid — The illiquid family as one colour. |
| `--other` | `#A6A6A6` | Other — Valuables, vehicles, anything without a class. Never a colour of its own. |

### Chart colours · inside a class

| token | value | what it is for |
|---|---|---|
| `--h-cash-1` | `#443300` | Cash 1 — The largest holding inside the class. |
| `--h-cash-2` | `#6C5304` | Cash 2 — Holding 2 inside cash, by size. |
| `--h-cash-3` | `#947623` | Cash 3 — Holding 3 inside cash, by size. |
| `--h-cash-4` | `#BB9C4D` | Cash 4 — Holding 4 inside cash, by size. |
| `--h-cash-5` | `#E4C475` | Cash 5 — Holding 5 inside cash, by size. |
| `--h-bonds-1` | `#053A51` | Bonds 1 — The largest holding inside the class. |
| `--h-bonds-2` | `#2D5D75` | Bonds 2 — Holding 2 inside bonds, by size. |
| `--h-bonds-3` | `#52819B` | Bonds 3 — Holding 3 inside bonds, by size. |
| `--h-bonds-4` | `#77A7C2` | Bonds 4 — Holding 4 inside bonds, by size. |
| `--h-bonds-5` | `#9DCFEB` | Bonds 5 — Holding 5 inside bonds, by size. |
| `--h-eq-1` | `#02411C` | Listed equities 1 — The largest holding inside the class. |
| `--h-eq-2` | `#1E6737` | Listed equities 2 — Holding 2 inside listed equities, by size. |
| `--h-eq-3` | `#468C59` | Listed equities 3 — Holding 3 inside listed equities, by size. |
| `--h-eq-4` | `#6CB37E` | Listed equities 4 — Holding 4 inside listed equities, by size. |
| `--h-eq-5` | `#94DBA4` | Listed equities 5 — Holding 5 inside listed equities, by size. |
| `--h-hf-1` | `#023E3E` | Hedge funds 1 — The largest holding inside the class. |
| `--h-hf-2` | `#046463` | Hedge funds 2 — Holding 2 inside hedge funds, by size. |
| `--h-hf-3` | `#088C8B` | Hedge funds 3 — Holding 3 inside hedge funds, by size. |
| `--h-hf-4` | `#38B4B3` | Hedge funds 4 — Holding 4 inside hedge funds, by size. |
| `--h-hf-5` | `#68DDDB` | Hedge funds 5 — Holding 5 inside hedge funds, by size. |
| `--h-re-1` | `#4C1D5A` | Real estate 1 — The largest holding inside the class. |
| `--h-re-2` | `#70407F` | Real estate 2 — Holding 2 inside real estate, by size. |
| `--h-re-3` | `#9663A5` | Real estate 3 — Holding 3 inside real estate, by size. |
| `--h-re-4` | `#BD89CE` | Real estate 4 — Holding 4 inside real estate, by size. |
| `--h-re-5` | `#E6B0F7` | Real estate 5 — Holding 5 inside real estate, by size. |
| `--h-pc-1` | `#5A2201` | Private credit 1 — The largest holding inside the class. |
| `--h-pc-2` | `#8D3A02` | Private credit 2 — Holding 2 inside private credit, by size. |
| `--h-pc-3` | `#B65F32` | Private credit 3 — Holding 3 inside private credit, by size. |
| `--h-pc-4` | `#E08559` | Private credit 4 — Holding 4 inside private credit, by size. |
| `--h-pc-5` | `#FFB38F` | Private credit 5 — Holding 5 inside private credit, by size. |
| `--h-pe-1` | `#1E277E` | Private equity 1 — The largest holding inside the class. |
| `--h-pe-2` | `#3B4CA6` | Private equity 2 — Holding 2 inside private equity, by size. |
| `--h-pe-3` | `#5B72CF` | Private equity 3 — Holding 3 inside private equity, by size. |
| `--h-pe-4` | `#7F99FA` | Private equity 4 — Holding 4 inside private equity, by size. |
| `--h-pe-5` | `#B3C5FF` | Private equity 5 — Holding 5 inside private equity, by size. |

### Chart colours · lines, gains and losses, what you owe

| token | value | what it is for |
|---|---|---|
| `--you` | `#246853` | You — Your line: the desk green, solid. The household is always the green line. |
| `--ref-1` | `#A95F23` | Reference — Copper: an index, the indicator in focus, a second scenario. Solid. |
| `--ref-2` | `#9A9A9A` | Second reference — Grey, dashed. A third line becomes small multiples, never a fourth colour. |
| `--gain-1` | `#1F507C` | Gain, strong — North Sea. Gains and losses: three equal steps each way around a grey, blue for gains. |
| `--gain-2` | `#547EA8` | Gain — Fjord Blue. The middle gain step. |
| `--gain-3` | `#94B5D6` | Gain, slight — Glacier Blue. The slightest gain. |
| `--mid` | `#ECECEC` | Neither — Snowfield. No change: the grey the two sides meet at. |
| `--loss-3` | `#DA9FA3` | Loss, slight — Frosted Rosehip. The slightest loss. Money called into a fund sits on the loss side. |
| `--loss-2` | `#B25D65` | Loss — Lingonberry. The middle loss step. |
| `--loss-1` | `#812A37` | Loss, strong — Use Iron Red for the strongest loss. |
| `--owe-1` | `#485955` | What you owe — Under what you own, to the same scale. The brand's grey, never red. |
| `--owe-2` | `#687672` | What you owe, second — The second band of what you owe; the smaller debts. |

### Chart colours · measured foreground for each fill

| token | value | what it is for |
|---|---|---|
| `--map-ink-1` | `var(--white)` | Words on Your wealth 1 — Measured: black or white, whichever reads. |
| `--map-ink-2` | `var(--white)` | Words on Your wealth 2 — Measured: black or white, whichever reads. |
| `--map-ink-3` | `var(--white)` | Words on Your wealth 3 — Measured: black or white, whichever reads. |
| `--map-ink-4` | `var(--black)` | Words on Your wealth 4 — Measured: black or white, whichever reads. |
| `--map-ink-5` | `var(--black)` | Words on Your wealth 5 — Measured: black or white, whichever reads. |
| `--map-ink-6` | `var(--black)` | Words on Your wealth 6 — Measured: black or white, whichever reads. |
| `--c-cash-ink` | `var(--black)` | Words on Cash — Measured: black or white, whichever reads. |
| `--c-bonds-ink` | `var(--black)` | Words on Bonds — Measured: black or white, whichever reads. |
| `--c-eq-ink` | `var(--white)` | Words on Listed equities — Measured: black or white, whichever reads. |
| `--c-hf-ink` | `var(--black)` | Words on Hedge funds — Measured: black or white, whichever reads. |
| `--c-re-ink` | `var(--black)` | Words on Real estate — Measured: black or white, whichever reads. |
| `--c-pc-ink` | `var(--black)` | Words on Private credit — Measured: black or white, whichever reads. |
| `--c-pe-ink` | `var(--white)` | Words on Private equity — Measured: black or white, whichever reads. |
| `--h-cash-1-ink` | `var(--white)` | Words on Cash 1 — Measured: black or white, whichever reads. |
| `--h-cash-2-ink` | `var(--white)` | Words on Cash 2 — Measured: black or white, whichever reads. |
| `--h-cash-3-ink` | `var(--black)` | Words on Cash 3 — Measured: black or white, whichever reads. |
| `--h-cash-4-ink` | `var(--black)` | Words on Cash 4 — Measured: black or white, whichever reads. |
| `--h-cash-5-ink` | `var(--black)` | Words on Cash 5 — Measured: black or white, whichever reads. |
| `--h-bonds-1-ink` | `var(--white)` | Words on Bonds 1 — Measured: black or white, whichever reads. |
| `--h-bonds-2-ink` | `var(--white)` | Words on Bonds 2 — Measured: black or white, whichever reads. |
| `--h-bonds-3-ink` | `var(--black)` | Words on Bonds 3 — Measured: black or white, whichever reads. |
| `--h-bonds-4-ink` | `var(--black)` | Words on Bonds 4 — Measured: black or white, whichever reads. |
| `--h-bonds-5-ink` | `var(--black)` | Words on Bonds 5 — Measured: black or white, whichever reads. |
| `--h-eq-1-ink` | `var(--white)` | Words on Listed equities 1 — Measured: black or white, whichever reads. |
| `--h-eq-2-ink` | `var(--white)` | Words on Listed equities 2 — Measured: black or white, whichever reads. |
| `--h-eq-3-ink` | `var(--black)` | Words on Listed equities 3 — Measured: black or white, whichever reads. |
| `--h-eq-4-ink` | `var(--black)` | Words on Listed equities 4 — Measured: black or white, whichever reads. |
| `--h-eq-5-ink` | `var(--black)` | Words on Listed equities 5 — Measured: black or white, whichever reads. |
| `--h-hf-1-ink` | `var(--white)` | Words on Hedge funds 1 — Measured: black or white, whichever reads. |
| `--h-hf-2-ink` | `var(--white)` | Words on Hedge funds 2 — Measured: black or white, whichever reads. |
| `--h-hf-3-ink` | `var(--black)` | Words on Hedge funds 3 — Measured: black or white, whichever reads. |
| `--h-hf-4-ink` | `var(--black)` | Words on Hedge funds 4 — Measured: black or white, whichever reads. |
| `--h-hf-5-ink` | `var(--black)` | Words on Hedge funds 5 — Measured: black or white, whichever reads. |
| `--h-re-1-ink` | `var(--white)` | Words on Real estate 1 — Measured: black or white, whichever reads. |
| `--h-re-2-ink` | `var(--white)` | Words on Real estate 2 — Measured: black or white, whichever reads. |
| `--h-re-3-ink` | `var(--black)` | Words on Real estate 3 — Measured: black or white, whichever reads. |
| `--h-re-4-ink` | `var(--black)` | Words on Real estate 4 — Measured: black or white, whichever reads. |
| `--h-re-5-ink` | `var(--black)` | Words on Real estate 5 — Measured: black or white, whichever reads. |
| `--h-pc-1-ink` | `var(--white)` | Words on Private credit 1 — Measured: black or white, whichever reads. |
| `--h-pc-2-ink` | `var(--white)` | Words on Private credit 2 — Measured: black or white, whichever reads. |
| `--h-pc-3-ink` | `var(--black)` | Words on Private credit 3 — Measured: black or white, whichever reads. |
| `--h-pc-4-ink` | `var(--black)` | Words on Private credit 4 — Measured: black or white, whichever reads. |
| `--h-pc-5-ink` | `var(--black)` | Words on Private credit 5 — Measured: black or white, whichever reads. |
| `--h-pe-1-ink` | `var(--white)` | Words on Private equity 1 — Measured: black or white, whichever reads. |
| `--h-pe-2-ink` | `var(--white)` | Words on Private equity 2 — Measured: black or white, whichever reads. |
| `--h-pe-3-ink` | `var(--black)` | Words on Private equity 3 — Measured: black or white, whichever reads. |
| `--h-pe-4-ink` | `var(--black)` | Words on Private equity 4 — Measured: black or white, whichever reads. |
| `--h-pe-5-ink` | `var(--black)` | Words on Private equity 5 — Measured: black or white, whichever reads. |

### Compatibility aliases for 1.x data only

| token | value | what it is for |
|---|---|---|
| `--d-equities` | `var(--c-eq)` | Equities (1.x name) — Now Listed equities, deep green. |
| `--d-fixed` | `var(--c-bonds)` | Fixed income (1.x name) — Now Bonds, slate blue. |
| `--d-private` | `var(--c-pe)` | Private markets (1.x name) — Now Private equity, indigo. |
| `--d-real` | `var(--c-re)` | Real assets (1.x name) — Now Real estate, heather violet. |
| `--d-cash` | `var(--c-cash)` | Cash (1.x name) — Now Cash, ochre. |
| `--l-property` | `var(--map-1)` | Property (1.x name) — Earth is retired: property is your wealth's green, like everything you own. |
| `--l-owed` | `var(--owe-1)` | What is owed (1.x name) — Now --owe-1. |
| `--l-owed-2` | `var(--owe-2)` | What is owed, second (1.x name) — Now --owe-2. |
| `--chart-bg` | `var(--bg-raised)` | Chart background — A chart sits on the raised card. The warm Birch White is retired. |

## Type

| face | role | when |
|---|---|---|
| Lexend | One face — Lexend | The whole estate is set in Lexend: the name, headings, reading text, every number — including the digits, which a ten-glyph Inter subset drew from 12–13 Sep — the interface and the small print. Variable on weight, self-hosted, open licence. Weight and size do the work a second or third typeface used to do. The serif, the grotesk and the monospace are withdrawn (REV 31). |

Self-hosted as a variable woff2 in `fonts/`, linked through `fonts.css`.

### The ladder

Six sizes. The minimum text size is 13px. Keep labels and reading text fixed. The four larger sizes adapt to the viewport.

| token | value | when |
|---|---|---|
| `--text-label` | `13px` | The smallest text there is: table headers, chips, figure captions, data, the small print. Weight 500 for a label, 400 for a number. Nothing on any surface goes below it. |
| `--text-reading` | `17px` | All reading text, and the interface with it — menu items, rows, the inside of a card. Fixed: body copy does not shrink on a phone. |
| `--text-subhead` | `clamp(19px,1.6vw,21px)` | The paragraph that opens a section, and the third-level heading. Weight 500. |
| `--text-title` | `clamp(24px,2.6vw,32px)` | A pull quote, a card's heading, a figure's title — bigger than the text around it, but not the thing the section is called. Weight 600. |
| `--text-heading` | `clamp(28px,3.6vw,42px)` | A section's heading. Weight 600. |
| `--text-display` | `clamp(34px,4.6vw,58px)` | The one headline a page is built around. Once on a page, and never twice. Weight 400 — at this size 600 reads as heavy. |
| `--lh-display` | `1.08` | Display and Heading. Tight — the words are the shape. |
| `--lh-subhead` | `1.3` | Subhead, and anything set over two or three lines. |
| `--lh-reading` | `1.6` | Reading text and labels. The comfortable measure. |
| `--weight-reading` | `400` | Reading text, and the display headline — at 58px, 600 reads as heavy. |
| `--weight-label` | `500` | Labels, the interface, subheads — anything small that must hold its own. |
| `--weight-heading` | `600` | Headings and titles. The estate's bold; there is no heavier one. |
| `--track-display` | `-.03em` | The display rung. The face has no optical size axis; this is the compensation. |
| `--track-heading` | `-.02em` | Heading and title. Half as much, because they are half the size. |

## Spacing

| token | value | when |
|---|---|---|
| `--space-1` | `4px` | Inside a chip. |
| `--space-2` | `8px` | Between a label and its value. |
| `--space-3` | `12px` | Between cards in a grid. |
| `--space-4` | `16px` | Inside a small card. |
| `--space-5` | `24px` | Inside a card. |
| `--space-6` | `32px` | Between a heading and its body. |
| `--space-7` | `56px` | Between blocks. |
| `--space-8` | `88px` | Between sections. |

## Shape

| token | value | when |
|---|---|---|
| `--r-none` | `0px` | Tables, dividers, figures. |
| `--r-chip` | `8px` | Version tags and chips. |
| `--r-card` | `14px` | Cards, fields, panes. |
| `--r-key` | `12px` | Keys. |
| `--r-tile` | `14px` | Icon tiles. |
| `--r-pill` | `999px` | The switch, and the pill labels promoted from the site’s chip — the status label and the filter tag. Nothing else. |
| `--line-hairline` | `1px` | Row dividers, table lines. Uses the border colour. |
| `--line-object` | `1px` | Cards and figures. Uses the strong border. |
| `--line-heavy` | `3px` | Openings, closings, totals. Uses the text colour. |
| `--line-figure` | `1.5px` | Figure strokes, round caps. |
| `--line-icon-s` | `1.5px` | Icons below 24px — interface glyphs, inline arrows. |
| `--line-icon` | `1.75px` | Icons 24 to 40px. The ratified stroke, unchanged. |
| `--line-icon-l` | `2px` | Icons above 40px — the plates, the section marks. |
| `--card-icon` | `24px` | A card’s own icon, top right: a tile, a summary box. The line icon at the size it is drawn at. |
| `--list-mark` | `32px` | A list’s mark and a desk card’s plate: Learn’s path marks, the week’s leaves. |
| `--sheet-w` | `560px` | The detail sheet: a record’s detail and its forms, over the work. |

## Motion

| token | value | when |
|---|---|---|
| `--t-state` | `140ms` | Hover, press, focus. A state change. |
| `--ease` | `cubic-bezier(.2,.8,.2,1)` | The one easing curve — the site and the product already used it; now it has a home. |
| `--t-move` | `240ms` | Something entering or leaving. |

Two durations and no third. Honour `prefers-reduced-motion`.

## The button — the hard key

One button for the estate. A face with a slight sheen — a fixed overlay of light and shade, 
identical in every state — on a solid offset thrown straight down at 90°. No blur, ever. 
On hover the face moves down halfway and the offset halves. Pressing sets the key down onto its
offset (offset 0, key moves the same distance), so the total height never changes.

| token | value | when |
|---|---|---|
| `--key-touch-target` | `48px` | Minimum mobile hit area, not visible face height. |
| `--input-height` | `48px` | Input desktop height, independent of compact buttons. |
| `--button-white-text` | `#000000` | White button label; aliases the black role. |
| `--key-height` | `40px` | Default button face. Mobile touch area is separately at least 48px. |
| `--key-radius` | `12px` | The key's corner. |
| `--key-offset` | `2px` | The solid offset under a key at rest — thrown straight down. |
| `--key-offset-hover` | `1px` | The offset on hover: half the rest offset — the key sinks halfway (27 Sep 2026, it used to lift). The face lightens one step. |
| `--key-offset-press` | `0px` | Pressed: the key sits down onto its offset and moves --key-offset. |
| `--key-sheen` | `linear-gradient(180deg,rgba(255,255,255,.16) 0%,rgba(255,255,255,0) 56%,rgba(0,0,0,.12) 100%)` | The face's light and shade. Fixed — it never changes between states, so hover animates. |
| `--key-edge` | `inset 0 1px 0 rgba(255,255,255,.14)` | The lit top edge. |
| `--key-height-s` | `32px` | Size S — Dense rows: a toolbar, a table row, the second action inside a card. |
| `--key-height-m` | `40px` | Size M — The default. Every ordinary action, on every surface. |
| `--key-height-l` | `48px` | Size L — The one action a page is built around. |
| `--key-height-xl` | `56px` | Size XL — A landing hero. Once on a page, and never twice. |
| `--key-radius-s` | `10px` | Size S's corner. |
| `--key-radius-m` | `12px` | Size M's corner. |
| `--key-radius-l` | `14px` | Size L's corner. |
| `--key-radius-xl` | `16px` | Size XL's corner. |
| `--key-offset-s` | `2px` | Size S's offset at rest. Hover halves it and the key sinks the same; pressed is 0. |
| `--key-offset-m` | `2px` | Size M's offset at rest. Hover halves it and the key sinks the same; pressed is 0. |
| `--key-offset-l` | `3px` | Size L's offset at rest. Hover halves it and the key sinks the same; pressed is 0. |
| `--key-offset-xl` | `4px` | Size XL's offset at rest. Hover halves it and the key sinks the same; pressed is 0. |
| `--key-label-s` | `14px` | Size S's label. |
| `--key-label-m` | `15px` | Size M's label. |
| `--key-label-l` | `16px` | Size L's label. |
| `--key-label-xl` | `18px` | Size XL's label. |
| `--key-icon-s` | `16px` | Size S's icon. Never below the 16px floor. |
| `--key-icon-m` | `18px` | Size M's icon. Never below the 16px floor. |
| `--key-icon-l` | `20px` | Size L's icon. Never below the 16px floor. |
| `--key-icon-xl` | `22px` | Size XL's icon. Never below the 16px floor. |

### The size ladder

Four compact face sizes. Mobile hit areas are at least 48px; face heights stay unchanged. Labels use Medium 500.
Padding either side is half the height; a key is never narrower than 2.25x its height.

| size | desktop | mobile | label | radius | offset | icon | when |
|---|---:|---:|---:|---:|---:|---:|---|
| S | 32px | 32px | 14px | 10px | 2px | 16px | Dense rows: a toolbar, a table row, the second action inside a card. |
| M | 40px | 40px | 15px | 12px | 2px | 18px | The default. Every ordinary action, on every surface. |
| L | 48px | 48px | 16px | 14px | 3px | 20px | The one action a page is built around. |
| XL | 56px | 56px | 18px | 16px | 4px | 22px | A landing hero. Once on a page, and never twice. |

| variant | colours | when |
|---|---|---|
| Primary | primary → primary-hover → primary-pressed; offset primary-pressed; primary-ink label — Polar Night on a black shelf with white words; in dark mode white with black words on a grey shelf | The one action on a surface. |
| In a role's colour | the same key inside a role scope: .on-desk and .on-learn take Boreal Green; Freya speaks in the foreground | Colour says who is speaking: a desk's action and Learn's are green (REV 63). The key recolours and never reshapes, and a place has one role. |
| White / Black text | white → 92% white → 88% white; white offset at 30%; black label | On the dark ground and on an image. In dark mode the foreground key turns into this key. |
| Cream | bullion at 10% on white, offset bullion at 42% into that; text label | The featured tier's action — earned, not loud. |
| Outline | outlined in the primary (white on dark); offset alone, no face | The second action beside a primary. On a coloured or tinted surface it is drawn in black (white on dark) — words, outline and shelf — so it holds on the tint and still reads as the second action; the link-coloured words and grey outline are for white backgrounds only. The surface carries .on-tint, or sets --key-secondary-text, -edge and -wash (Rose, 29 Sep 2026). |
| Quiet | text only, primary-12 wash on hover; no offset | A third action, or one inside a card. |
| Disabled | background-sunken face, text-secondary label; no offset, no motion | The label is still information — it is never faded into the disabled colour. |
| Destructive | Fiery mixed with Night Bordeaux on the face and hover; Night Bordeaux when pressed and for the offset; white label | Deleting or removing something that cannot be got back. Never a surface's default, and always beside a quiet way out. |
| With an icon | any variant's colours; the icon takes the size's own icon value and leads the label | When the icon says something the label cannot — a download, a link that leaves. |
| Icon only | any variant's colours, square: the width equals the height | A toolbar or the corner of a card, where the symbol is unmistakable. It always carries a spoken label. |
| Pending | the label and button size stay in place; a spinner accompanies the label and repeat activation is blocked | Announce saving, success and errors in nearby status text. Restore the action when the user can retry. |
| Full width | any variant's colours, stretched to its container | The phone, and the last row of a form. |

Every property that changes on hover is in one transition on one curve (`--t-move`, 
`cubic-bezier(.2,.8,.2,1)`); the transform on `--t-state`. A disabled button keeps a readable 
label — the state is carried by the flat face and the cursor, not by fading the words.

## Figure grammar

- **F1 · Lines only** — Strokes at 1.5px, round caps, radius 10 on node cards. No fills, no shadows, no effects.
- **F2 · One working part** — Exactly one element per figure is in colour: the thing being explained, in the colour of whoever is speaking — Boreal Green in a desk or on Learn, the foreground elsewhere. Two coloured elements means two figures.
- **F3 · Numbered and captioned** — Every figure carries FIG. N and one caption stating what to see. If it needs the body text to be understood, it is not done.
- **F4 · Labels are horizontal** — Names, annotations and measurements are all Lexend — weight and size do the separating, never a second face. Corrected 7 Sep 2026: this rule still named the serif, the grotesk and the monospace, all three withdrawn in REV 31.
- **F5 · Leader lines, not legends** — Point at the thing rather than making the reader hold a key in their head.

## The hero wash

| token | what it is for |
|---|---|
| `--wash-hero` | The header wash: Midwinter, lit. The top of a page, and nothing else. |

| layer | colour | geometry |
|---|---|---|
| Top-left glow | white 13% into bg-dark | 95% x 75% at 6% 4%, out to transparent at 60%. |
| Bottom-right glow | white 21% into bg-dark | 105% x 95% at 97% 104%, out to transparent at 72%. |
| Top-right trough | white 2% into bg-dark | 70% x 62% at 82% 6%, out to transparent at 70%. |
| The field under it | white 6% into bg-dark | Flat. Everything above sits on it. |


## Icons

Use the [illustrated icons](../brand/index.html#plates) at 20px and up.
New Lucide placements are on hold. Existing placements may stay. The following entries document **Lucide 1.39.0** (ISC),
restyled to `--line-icon`
(1.75, round caps, `currentColor`) in `brand-v4/icons.json`. Floor 16px. Use the
brand key, never the raw file. A name not in this table is not a brand icon.

| key | Lucide | job |
|---|---|---|
| `arrow` | `arrow-right` | A link that goes somewhere on this site. |
| `top` | `arrow-up` | Back to the top of the page. |
| `external` | `arrow-up-right` | A link that leaves the site. |
| `close` | `x` | Dismiss. |
| `menu` | `menu` | The site nav on a phone. |
| `download` | `download` | A file you will receive. |
| `sun` | `sun` | Theme switch — light. |
| `moon` | `moon` | Theme switch — dark. |
| `trend` | `trending-up` | Allocation and performance notes. |
| `shield` | `shield-check` | Protection: what is covered. |
| `statement` | `file-text` | The record: what is on file. |
| `build` | `asterisk` | A build-only marker on internal pages. |
| `tier-foundation` | `layers` | Service level — Foundation. |
| `tier-office` | `crown` | Service level — Family Office. |
| `tier-pro` | `gem` | Service level — Family Office Pro. |
| `present` | `presentation` | Show a deck full screen, to present it — the investor deck's top bar (REV 60). |
| `check` | `check` | Done, covered, confirmed. |
| `chevron` | `chevron-down` | Opens a list or a section. |
| `next` | `chevron-right` | The next step in a module — bottom of the screen, thumb reach. |
| `info` | `info` | Explanation on request. |
| `alert` | `triangle-alert` | Something needs the client. Uses the warning colour. |
| `search` | `search` | Find. |
| `plus` | `plus` | Add. |
| `lock` | `lock` | Locked until understanding is demonstrated. |
| `calendar` | `calendar` | A date. |
| `eye` | `eye` | Show / reveal. |
| `settings` | `settings` | Preferences. |
| `user` | `user` | One person. |
| `users` | `users` | The household. |
| `home` | `house` | Home. |
| `chart` | `chart-line` | A figure lives here. |
| `wallet` | `wallet` | What you own. |
| `learn` | `graduation-cap` | Learn. |
| `bell` | `bell` | Something happened. |
| `sidebar` | `panel-left` | Folds and opens the product's main bar and sub menu (REV 44). |
| `more` | `ellipsis` | A page's own options, at the end of the phone's header — Edit view on a Suggested view (REV 44). |

## Hard bans

- **Never set an icon as a text glyph.** A ↓ or → typed as a character inherits the label's font size and weight — at 11px mono it lands around 10px and reads as dirt on the button. It also cannot take a stroke weight, cannot align to the cap height, and changes shape with the face. Instead: Draw it. Inline SVG, 16px minimum, 1.75 stroke, currentColor so it inherits the control's state.
- **Never cream and italic serif.** The private-bank pastiche. It signals heritage nobody has yet. Instead: White, black foreground, and the working shown.
- **Never navy with neon data-glow.** Fintech dashboard cosplay. Glow implies a machine deciding. Instead: Black foreground on white, one role colour, and a number with its method attached.
- **Never gradient confetti.** Neobank playfulness. This is a household's balance sheet. Instead: A flat background, one accent, and space.
- **Never a number in a badge.** A figure with no working attached is decoration. Instead: Set the figure in Lexend, lining and tabular, next to what it was derived from — the serif is withdrawn (REV 31).
- **Never a fourth hue.** Every extra colour costs the reader a lookup. Outside a chart the roster is the foreground, the green of the desks and Learn, Bullion and Fiery — and the purple only ever for a thing being tried. Instead: Tints of the foreground, one role colour per place, and the chart colours inside chart marks.

## Accessibility bars

Contrast is measured, not assumed. Any text pairing must clear 4.5:1, or be set at large
size for 3:1. A chart fill is never trusted to carry a value alone: label it directly, in
its measured foreground (`--*-ink`).

## Themes

The visual guide opens dark and remembers an explicit choice. In products, set `data-mode` on `<html>` to `light` or `dark`.
Only `auto` follows the device. Without `data-mode`, the tokens default to light. Respect a saved choice.

## Info icons

Use the [working light and dark examples](../brand/index.html#info-tips). Pair each `.info-tip-trigger` with a unique `.info-tip-panel` ID via `aria-describedby`.

- **Hover** — Show beside the mouse pointer and follow it without lag. Flip or clamp at the viewport edge. Keep open while the pointer is over the icon or tip.
- **Keyboard focus** — Show beside the button on Tab focus. Keep focus on the button. Escape dismisses it; Tab away closes it. Enter or Space toggles a pinned tip.
- **Tap or click** — Pin beside the button. Dismiss on the next tap or click on the button, outside press, Escape, scrolling, or if focus leaves the button.
- **Appearance** — Use black with white text in light mode and Midnight Violet with white text in dark mode. Use a solid heading-colour circle with the i cut out: 16px in text and 20px in a heading. Use a minimum 48px touch target (var(--key-touch-target)) without enlarging the glyph.
- **Implementation** — Use a named button with aria-describedby and a non-interactive role=tooltip. Keep the text short and use a disclosure for content with links or actions. Fade opacity only, and use the system cursor and no animation with reduced motion.

## The component layer

### Component catalogue
The register of shared components. RECIPE: link tokens.css, then components.css, then components.js (defer); copy the canonical markup from the brand page's Markup drawers; check here before drawing anything new.
#### How the parts fit — the composition model (REV 37)
Atomic Design, with Finna's own names kept: TOKENS are the sub-atomic values; ATOMS are the elements (the key, the link, the input, the select, the controls, the status label); MOLECULES are the composed patterns (form row, search, pairs, record row, pager, the states); ORGANISMS are working sections (the toolbar, the data table, the page head, the Collection); TEMPLATES are screens without data (.screen — a list screen is .screen > page head > Collection); a PAGE is a template filled with real content — the Assets example in the visual guide is the worked example. Compose downward-only: an atom never reaches up, and a screen never re-draws what a tier below already owns.
| Component | Tier | Kind | Code | Behaviour | States | Status |
|---|---|---|---|---|---|---|
| Key | atom | element | `.key · .key-secondary · .key-white · .key-bullion · .key-quiet · .key-destructive · .key-full · .key-icon-only · .key-s/-l/-xl · .key[aria-pressed=true] / [aria-current=page] (selected)` | — | rest · hover · pressed · focus · selected (REV 44) · disabled (wins over every variant) | shared · in Figma |
| Tip | atom | element | `.info-tip-trigger · .info-tip-panel[role=tooltip]` | brand-v4/components.js | hidden · follows the mouse on hover · anchored to the control on focus · pinned by tap, click, Enter or Space | shared · working guide example |
| Info mark | atom | element | `.info-tip-trigger · .info-tip-inline` | brand-v4/components.js | rest · hover · keyboard focus · pinned | shared · working guide example |
| Card icon | atom | element | `.hl-k .ic (a tile) · .br-k .ic (Freya’s summary box) · .hm-dh .ic-section (a desk card)` | — | one | shared (REV 54) · in Figma |
| Count badge | atom | element | `.sm-count` | — | one digit (a 24px circle) · more (a 24px pill) | rule · in Figma |
| Link | atom | element | `.link (standalone) · .prose a (proposed)` | — | rest · hover · focus | shared / prose form proposed · in Figma |
| Text input | atom | element | `.input · textarea.input` | — | rest · hover · focus · invalid · disabled | shared · in Figma |
| Selection controls | atom | element | `.choice (checkbox/radio) · .switch` | — | rest · chosen · focus · disabled · disabled+chosen | shared · in Figma |
| Select | atom | element | `select.input` | — | rest · hover · focus · disabled | shared (REV 36) · in Figma |
| Slider | atom | element | `.slider · .slider-row (label + range + output)` | brand-v4/components.js (fill + output follow the value) | rest · drag · keyboard (native arrows) · focus · disabled | shared (REV 39) — consolidated from the §Controls drawing · in Figma |
| Status label | atom | element | `.status-label .ok/.attention/.neutral/.notify (REV 58: the calm chip in the box for you)` | — | ok · attention · neutral | shared (REV 36) — promoted from the site’s .chip · in Figma |
| Section introduction | molecule | pattern | `.intro (.eyebrow/.title/.lead)` | — | — | shared · in Figma |
| Prose | molecule | pattern | `.prose` | — | — | shared · in Figma |
| Text with an action | molecule | pattern | `.cta` | — | — | shared · in Figma |
| Form row | molecule | pattern | `.form-row (.label/.help/.error) · fieldset form` | — | rest · data-invalid | shared · in Figma |
| Panel | molecule | pattern | `.panel · .panel-body` | — | — | shared · in Figma |
| Actions row | molecule | pattern | `.actions` | — | — | shared · in Figma |
| Page head | organism | pattern | `.page-head · .page-head-actions` | — | — | shared (REV 36) · in Figma |
| Label/value pairs | molecule | pattern | `dl.pairs (.num/.pair-note/.unknown)` | brand-v4/components.js (data-amount / data-date formatting) | value · unknown | shared (REV 36) — the site’s .rec drawing · in Figma |
| Record row | molecule | pattern | `.record (-title/-sub/-meta) · .is-selected · .is-unavailable` | brand-v4/components.js (formatting) | rest · hover(link) · focus · selected · unavailable | shared (REV 36) · in Figma |
| Data table | organism | pattern | `.data-table (.num/.cell-sub)` | brand-v4/components.js (collection wiring optional) | populated · loading · empty · no-results · error | shared (REV 36) · in Figma |
| Toolbar | organism | pattern | `.toolbar · .search/.search-clear · select.input · .filter-tags/.filter-tag · .result-count` | brand-v4/components.js ([data-collection] wiring) | empty · filled search · active filters (tags) | shared (REV 36) · in Figma |
| Pager | molecule | pattern | `.pager · .pager-range` | brand-v4/components.js ([data-pager]) | mid · first (prev disabled) · last (next disabled) · hidden when one page | shared (REV 36) · in Figma |
| Collection states | molecule | pattern | `.collection-state · .skeleton` | — | loading (skeleton, aria-busy) · first-use empty · no-results · error+retry · unavailable | shared (REV 36) · in Figma |
| Collection | organism | composition | `[data-collection] — no class of its own; it IS the toolbar + a data table or record list + the pager + the states` | brand-v4/components.js ([data-collection] with data-page-size, data-noun) | live · filtered · no-results · paged at either limit | shared (REV 36) — named as the organism in REV 37 · in Figma |
| Screen | template | composition | `.screen` | — | — | shared (REV 37) — promoted from the lab page's container · drawn in Figma’s templates |
| Record detail | organism | composition | `composition only — .panel > .intro + dl.pairs + .actions` | brand-v4/components.js (formatting) | value · unknown | shared (REV 37) — composed entirely from existing parts, no new drawing · in Figma |
| Scene | organism | pattern | `.scene (.scene-records/-policy/-investment/-protection/-succession: one desk colour) · .sc-words .eyebrow/.sc-answer/.sc-sub · .scene.on-wash` | — | one desk colour for every desk — Boreal Green 7% into the raised background with a Desk green 24% edge · Learn's green ground on Learn · on the wash (the very top of a page) · light and dark | shared (REV 54) · in Figma |
| Fact tiles | molecule | pattern | `.sc-facts.hl > li (.hl-k/.hl-kt/.hl-v/.hl-l) · li.att` | — | rest · needs you (Champagne, a Bullion hairline, its status label) | shared (REV 54) · in Figma |
| Freya’s summary | organism | pattern | `.scene.brief.on-tint · .br-head/.br-who/.br-when/.br-ask · .br-boxes > .br-box (.br-k/.br-v/.br-l/.br-act) · .br-keys` | — | up to four boxes in order: For you (the bell and Freya’s dot, REV 58) · Noticed · Coming up · Opens next · on the wash · phone (one box a row, no Ask key) | shared (REV 54) · in Figma |
| Desk card | molecule | pattern | `.hm-grid > a.hm-desk (.hm-dh/.hm-st/.hm-v/.hm-l/.hm-vis/.hm-cap) · .hm-bar/.hm-mix/.hm-band/.hm-year/.hm-will/.hm-path · .hm-learn` | — | rest · hover (a hairline) · focus · light and dark | shared (REV 54) · in Figma |
| Note | atom | element | `.note` | — | one | shared (REV 54) · in Figma |
| Boundary | molecule | pattern | `.boundary (h3 + ul) · .draft-tag` | — | drafted (with the tag) · final | shared (REV 54) · in Figma |
| Coming next | molecule | pattern | `.next-list > .next-item` | — | one | shared (REV 54) · in Figma |
| Detail sheet | organism | pattern | `.scrim(.on) + .sheet(.on) (.sheet-head/.sheet-body)` | the host page (open, close, focus) | closed · open · phone (the full width) | shared (REV 54) · in Figma |

Find each component’s notes in `window.FINNA_SOURCE.system.components[].note` in [system-data.js](system-data.js).

`brand-v4/components.css` holds the shared components — the key family, link, input, selection controls, and the composed text and form patterns — written once, one level above the tokens. Link it after `tokens.css` on any page or product surface and reuse its classes; never re-draw a component that exists there. Two of its rules: a switch acts the moment it is flipped, so a setting deferred behind Save/Cancel is a checkbox; and the prose-link treatment is proposed, not yet ratified.

