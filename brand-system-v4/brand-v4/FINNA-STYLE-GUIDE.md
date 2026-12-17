# The Finna Brand System 4.0 — implementation guide for ChatGPT, Codex and Claude

<!-- Finna Brand System · Rev 80 · 17 DEC 2026. -->

## Start here

Use the [4.0 visual guide](../brand/index.html#for-ai) for the At Home website. The **Copy AI instructions** button supplies the same project instructions as [brand-system.json](brand-system.json). Resolve links in that file from its own directory.

1. Match the guide revision to [version.json](version.json). Keep previews and published files from the same revision.
2. Select the [page template](../brand/index.html#templates) and check the same route in [the original prototype](../brand/prototype.html). Follow the template for composition, the website stylesheet for reusable rules and the forms section for the new form extension.
3. If a reference is missing or conflicts with another, identify the affected page and ask before inventing a rule. Report the revision, widths tested and unresolved differences.

## At Home website foundations

For website work use [Website foundations](../brand/index.html#foundations) and [website.css](website.css). Load chrome/fonts.css, tokens.css and website.css in that order. Apply .sg to a parent of the website content. Its white palette stays light in either guide theme. The prototype supplies no dark website theme.

- [Colour](../brand/index.html#gran). Inside .sg, --primary is #246853. The main action uses --forest (#184537) at rest and --bg-dark (#0D231B) on hover, focus and press. Black headings, #2C2C2C copy, #F2F6F5 features and #E5EDEA Freya panels.
- [Type](../brand/index.html#type). Lexend Variable 500 for .sg-h1, .sg-h2, .sg-h3 and actions. Use 400 for .sg-copy and .sg-label. The hero uses dedicated .sg-hero rules including its line breaks.
- [Spacing](../brand/index.html#spacing). Use .sg-wrap, .sg-pad and .sg-duo. The content limit is 1,500 px. At 760 px and below switch to one column and 5.13vw side margins. Keep the hero full bleed.
- [Actions](../brand/index.html#buttons). Use .sg-choices with .sg-key and .sg-link, .sg-key.sg-inverse on dark and .sg-key.sg-compact in navigation. Use .sg-watch for film playback. Use links for navigation and buttons for actions. The guide demonstrates states without opening destinations.

### Website inputs, actions and forms

Use [Buttons](../brand/index.html#buttons) for prototype actions and [Inputs and forms](../brand/index.html#forms) for their 4.0 extension. The At Home prototype contains no input forms. The waitlist uses existing Finna field types to demonstrate this extension.

- Load website.css after tokens.css. Put .sg-form inside .sg. Use .sg-fields for the grid, .sg-field for a labelled group, .sg-control for a native input, textarea or select and .sg-check for checkboxes, switches and radio buttons. Use .sg-range for a labelled slider with a visible output. Use native types and correct autocomplete values on real forms.
- Use Lexend 16 px for input text, 15 px medium labels and 14 px help. Use a white background, 1 px edge, 14 px corners, 16 px side padding and minimum height 52 px. At 760 px and below stack fields in one column and use 48 px controls. Maintain the light website palette in either guide theme.
- For a dropdown, use a labelled native select.sg-control. Keep the empty prompt in the field and the real choices in the menu. Where supported, use the website picker with a 10 px gap, 14 px corners, 44 px rows and the same Lexend type as the field. Hover uses --primary-6. A checkmark and --primary-12 distinguish the selection from keyboard focus. Keep scrolling inside the open menu. The guide uses data-lenis-prevent on the select so smooth page scrolling leaves menu input alone. Preserve the platform picker elsewhere.
- Keep date and number inputs native. Use the calendar icon with a 44 px target and retain the system date picker. For amounts, use decimal input, tabular figures and keyboard stepping without small spinner arrows.
- For .sg-range, keep a 44 px input area, 6 px track and 20 px thumb. Set --sg-progress to the value's percentage of its range on first render and on input. Update the visible output and accessible value at the same time. Keep native controls in high contrast mode.
- Keep labels visible. Use placeholders only as examples. Associate instructions and errors with aria-describedby. Keep read-only entries selectable. Disable unavailable controls with native disabled. Use fieldset and legend for groups. Expose mixed selection through indeterminate. Label icon buttons, make clear-search restore focus and support arrow keys for radio groups and sliders.
- Follow the 56 px forest pill, 46 px compact pill and mobile sizes in website.css. Use .sg-inverse on dark and .sg-link for the secondary action. Reserve .sg-remove for destructive actions. Use .sg-icon-key for icon-only actions with a 44 px target. Use aria-pressed only for toggle buttons. Keep the browser’s native focus indicator on fields, buttons, links and disclosures. Preserve keyboard focus visibility and validation borders. Avoid extra focus outlines, offsets and shadow rings. Respect reduced motion.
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

Follow [Freya](../brand/index.html#freya) and the [dedicated prototype page](../brand/prototype.html#/freya). The [Sea Glass portrait](../Assets/freya-sea-glass.webp) is a 672 × 672 transparent WebP. Preserve its proportions and shadow. Use [the small image](../Assets/freya-small.webp) only in the film control.

- Use .sg.sg-ui around .sg-freya with website.css and website.js. Use --primary-12 for the introduction, white for .sg-ask, --primary-24 for the border and --primary-6 for .sg-source. Keep the sample light in both guide themes.
- On the homepage use the section heading and the link “Your first weekly briefing”. On the Freya page use the page heading, omit the link and put the three briefing topics below. Keep “She prepares. You decide.” on its own line. The prototype supplies the text.
- On desktop, align the columns at the top. Set portrait width to clamp(128px, 11.1vw, 180px) and shift it left 15%. At 760 px and below stack the introduction above the card, centre the portrait at clamp(88px, 26vw, 128px) and remove the shift. Tighten record padding at 390 px and below.
- Keep “Sample household · Scripted preview” visible. Group the three .sg-exchange details by a unique name per instance, with just the first one open initially. Click, tap, Enter or Space opens or closes the focused question. A nested .sg-source opens independently and links to the relevant desk. Keep focus visible.
- Opening a question triggers a single 1.44-second listening gesture when the portrait is visible. Opening a source or closing a question leaves it still. Use a same-origin or embedded image. With reduced motion or unavailable canvas, show the original static image.
- These examples contain fixed answers. Never use them as household data, connect them to a live assistant or imply that Freya moves money.

### Website visual identity

Use [Visual identity](../brand/index.html#identity) and the [website artwork map](website-identity.json). Asset paths in the map resolve from brand-v4/. The website uses its own ten SVGs.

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

### Motion and interactions

Try [Motion](../brand/index.html#motion). Use the existing transitions in [website.css](website.css).

- Use --t-state (140 ms) for button feedback and --t-move (240 ms) for entrances. Buttons use CSS ease. Panel entrances use --ease, cubic-bezier(.2,.8,.2,1). Press scales to 98%. Focus is immediate.
- A newly opened answer fades in from 5 px below. Its plus turns 45°. A chevron turns 180°. Let native details and summary handle keyboard and pointer input.
- The [Freya](../brand/index.html#freya) gesture runs once for 1,440 ms when a question opens.
- For busy form actions, disable repeat submission, keep the label in the layout, set aria-busy and announce progress. The spinner turns once every 720 ms. End only when the real operation settles. The guide timer is a simulation.
- Under prefers-reduced-motion, skip transitions, movement and rotation animations. Keep the final state, visible focus, progress text and result.

## Implementation status

The 16 page templates represent the At Home prototype. Forms are a 4.0 extension. All sample submissions, records and conversations are illustrative. The guide theme, seasonal effects and preview controls belong to the guide only. [Version 3.0](../../brand-system/brand/index.html) is archived.
