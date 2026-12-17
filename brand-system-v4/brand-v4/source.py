# ══ THE ONE SOURCE ═══════════════════════════════════════════════════════════════
# Values and prose declared once. The page, tokens.css, the style guide and the
# Claude skill are all emitted from here, so they cannot disagree.
META = dict(name="Finna", system="Brand System", version="4.0", rev=0,
            date="",    # rev + date are DERIVED from REVISIONS — see the foot of this file
            edition="At Home · Website foundations, forms, layouts, components, visual identity, Freya and page templates")

ONE_RULE = ("Everything must read **an institution that explains itself** — a textbook, "
            "not a brochure. Serious, quiet, and willing to show its working. If it would "
            "look at home in a consumer investing app or a private-bank pastiche, it is wrong.")

# ── the mark — §3, rebuilt for the ring identity (REV 31, 6 Sep 2026) ─────────
MARK = dict(
  geometry="128-unit box · four rings, radius 16.5, centres at \u00b17 about the middle · wall 1.5. "
           "The shape all four share is the core: half-diagonal 7.941, its sides arcs of the ring's own "
           "radius. Every rendering falls out of those three numbers \u2014 nothing is drawn by hand.",
  laws=[
    ("Two legal colours", "True black #000000 on the light ground; true white #FFFFFF on the dark. Nothing "
                          "else \u2014 the mark never takes the primary green or the dark text green; there is "
                          "no green version, on purpose (Rose, 18 Sep 2026)."),
    ("One colour per rendering", "Rings and core never split."),
    ("The detail ladder", "One mark, four drawings, chosen by the size it is asked to be: 48px and up the four "
                          "rings at wall 1.5; 32\u201347px the same drawing at wall 2.0; 20\u201331px the four rings "
                          "become the one circle they sit inside; under 20px the core alone, opened up to fill "
                          "the box. Floor 16px screen / 5mm print."),
    ("The core \u2014 the fourth element", "The shape all four rings share, with a hole struck from the SAME four "
                          "circles at a smaller radius: given a target half-diagonal h, that radius is "
                          "sqrt((h+d)\u00b2 + d\u00b2). Both edges are true arcs from the same four centres, so the wall "
                          "keeps its bow the whole way round. This is the app icon, the favicon and the avatar."),
    ("Clear space and the box", "Half the core's width on all sides. A mark that TURNS needs a wider box: the "
                          "figure's furthest point is diagonal, 27.7 from the middle, so the drawing sits in 57 "
                          "units, not the 50.5 of its tight crop."),
    ("Wordmark", "The name is TYPE, not a drawing: \u201cFinna\u201d in Lexend 600, in the same colour as the mark. "
               "Beside the name: word 0.50\u00d7 the mark, gap 0.26\u00d7. Stacked: 0.58 and 0.30. Tracking "
               "\u22120.025em. In artwork the letters are OUTLINES instanced from the variable file, so a wordmark "
               "needs no font installed and cannot reflow."),
    ("Motion", "Once every five seconds and then it rests: the four rings draw themselves on, 60ms apart, while "
               "the figure takes a quarter turn. 90\u00b0 lands where it began \u2014 the figure is four-fold "
               "symmetric \u2014 so the loop restarts with nothing snapping back. Never a continuous spin."),
    ("Posture", "Small and solid, like a publisher's mark \u2014 never inflated into a watermark behind a headline."),
    ("App Freya", "Her app logo is pending. Use the Sea Glass portrait on the At Home website."),
  ],
  files=[("finna-mark-white.svg","white, for the dark background"),
         ("finna-mark-dark.svg","true black, for white backgrounds"),
         ("finna-core-white.svg","the fourth element, white"),
         ("finna-core-dark.svg","the fourth element, text colour")],
)

# ── colour, grouped the way it is actually used ────────────────────────────────
# ══ BRAND SYSTEM 2.0 — THE MONOCHROME BASE (15 Oct 2026) ═══════════════════════════════
# Christian, 15 Oct 2026: "update the brand system colors … the Black and white monochrome is
# the base of the app, implementing the blue and the green colors and the other colors". The
# app had already made the move (COLOUR ROLES and CHART COLOURS in the platform's app.css,
# 3 Oct 2026; the Learn films production canvas took them as they were). 2.0 writes it down:
#   · THE BASE IS BLACK AND WHITE. The primary is foreground — Polar Night on a black shelf — and the
#     current place is black with white words. White in dark mode, with black words.
#   · COLOUR SAYS WHO IS SPEAKING. The desks and Learn are Boreal Green (REV 63, 23 Nov 2026: the
#     desks' Harbour blue is retired — Rose: "Blue was not suited for us");
#     Freya is black — she has no colour of her own, so she is never read as data.
#   · MONEY IS DRAWN IN THE CHART COLOURS. One green in six steps for what you own (blue until REV 63); the asset
#     classes in two families, liquid green and illiquid blue, in order of liquidity; lines in
#     blue, copper and a dashed grey; gains and losses blue and bordeaux around a grey.
#   · Bullion is earned and attention; Fiery is an error and nothing else.
# The old palette is kept whole on the Old Brand System page (brand/), which every other page
# of the estate still reads until it is moved onto 2.0.
SURFACES = [
 ("--bg","#FFFFFF","Background","White. Every page starts here."),
 ("--bg-sunken","#F0F0F0","Background, sunken","6% text tint · input fields, loading blocks."),
 ("--border","#E0E0E0","Border","12% text tint · dividers between rows."),
 ("--border-strong","#CCCCCC","Border, strong","20% text tint · the edge of a card or object."),
 ("--bg-raised","#FFFFFF","Background, raised","A card or panel's face. White on white; in dark mode it lifts lighter than the page."),
 ("--bg-selected","#E6E6E6","Background, selected","A selected item's ground: a chosen filter, a chip, a picked row. Primary 12% — the foreground's tint, so a grey."),
 # THE CURRENT PLACE IS BLACK (2.0, from the app: the main menu, the sub menu and the lenses
 # all mark where you are with a black pill and white words). It needed a name of its own,
 # because it is not the selection's grey and not a key: it is where you are.
 ("--bg-current","#000000","Background, current","The current place: a menu's chosen row, the chosen lens, the page you are on. Black with white words; white with black words in dark mode."),
 ("--text-current","#FFFFFF","Text, current","The words on --bg-current. White on the black place; black in dark mode."),
 # MIDWINTER (2.0). The one dark surface was a very dark green, #0D231B. In a monochrome base
 # it is near-black with nothing in it — the same value as this page's dark ground and the
 # app's dark mode, so the estate has one dark, not three.
 ("--bg-dark","#161616","Background, dark","Midwinter. The one dark surface: headers, footers, moments of ceremony. Near-black with nothing in it."),
 ("--bg-closing","#2C2C2C","Background, closing","The ground under the closing on every page — Polar Night, the foreground itself."),
]
TEXT = [
 ("--black","#000000","Black","Headings and section icons on white, the current place, the key's shelf, the mark's dark version. 21:1."),
 ("--white","#FFFFFF","White","Text, icons and objects on a dark ground — the inverse of --black."),
 ("--text","#2C2C2C","Text","All body text. 14:1 on white. Also the foreground key's face."),
 ("--text-secondary","#555555","Text, secondary","Meta: timestamps, units, captions."),
 ("--text-tertiary","#737373","Text, tertiary","The smallest labels — the floor for anything carrying information."),
 ("--text-disabled","#9A9A9A","Text, disabled","Disabled states only. Never carries information."),
 ("--heading","#000000","Heading","Headings and section icons. Black on white, white in dark mode."),
 # THE LINK IS BLACK IN THE BASE (2.0). Underlined, so it still reads as a link; inside a desk
 # the role scope makes it Boreal Green, as on Learn. The secondary key's words follow it.
 ("--text-link","#000000","Text, link","Links and a secondary key's label. Black and underlined in the base; Boreal Green inside a desk and on Learn (the role scopes). White in dark mode."),
 ("--text-selected","#000000","Text, selected","Text on --bg-selected: a chip's words, a picked row. Black on the grey; white in dark mode."),
 ("--text-error","#661C28","Text, error","An error's words. Night Bordeaux on white."),
]
# ── PRIMARY IS INK (2.0) ────────────────────────────────────────────────────────────────
# The brand green leaves the primary for Learn (LEARN below). The primary is the foreground: a face
# of Polar Night on a black shelf, so the key keeps its hard edge. Its tints run toward white
# and land on the greys the system already had — 48% is Sea Rime, 24% the strong border — so
# the ramp adds no new hue. In dark mode it turns white, with black words (--primary-ink).
PRIMARY = [
 ("--primary","#2C2C2C","Primary","The monochrome foreground. Primary means action: the key, the chosen control, a slider's fill. Polar Night, so the key's black shelf still shows under it. White in dark mode."),
 ("--primary-hover","#3D3D3D","Primary, hover","A key under the pointer: the foreground a step lighter, 92% toward white — the step every role colour takes."),
 ("--primary-pressed","#000000","Primary, pressed","Pressed keys and every foreground key's shelf. Black."),
 ("--primary-72","#676767","Primary 72%","Icon mid-tones; a bar that is not data."),
 ("--primary-48","#9A9A9A","Primary 48%","Bands and icon tints. The same grey as Sea Rime — the foreground's tints are the system's greys."),
 ("--primary-24","#CCCCCC","Primary 24%","The line a secondary key stands on. The strong border's grey."),
 ("--primary-12","#E6E6E6","Primary 12%","Chips, a selected item's ground, the covered state."),
 ("--primary-6","#F2F2F2","Primary 6%","The faintest tint."),
 ("--primary-ink","#FFFFFF","Primary, foreground","The words and marks on a primary face: white on the foreground, black on the white key of dark mode."),
 ("--primary-glow","#F1FFE0","Primary, glow","On trial since 8 Sep 2026 and still without a job. Parked in Considering: the monochrome base has no glow."),
]
# ── THE DESKS ARE GREEN (REV 63) ────────────────────────────────────────────────────────
# Rose, 23 Nov 2026: "Blue was not suited for us." The desks take the brand green again — the
# same Boreal Green ramp as Learn, every step unchanged. Harbour, the blue 2.0 gave them from the
# platform's COLOUR ROLES (3 Oct 2026), is retired. The tokens keep their names, so nothing that
# reads them has to change. Inside a desk it takes the primary's
# job through the .on-desk scope in components.css. Every step is written as a hex so the
# swatch can state it; the recipe is 92% toward white for hover, a third black for pressed,
# 72 / 48 / 24 / 12 / 6 per cent toward white for the tints.
DESK = [
 ("--desk","#246853","Desk green","Boreal Green — the desks' colour, the same green as Learn. Inside a desk it is the primary: keys, links, eyebrows, the chosen state, the opener's ground, your line in a chart. 6.6:1 on white. Never in Freya's voice."),
 ("--desk-hover","#33735F","Desk green, hover","A desk key under the pointer."),
 ("--desk-pressed","#184537","Desk green, pressed","Pressed desk keys and their shelf."),
 ("--desk-72","#619283","Desk green 72%","Icon mid-tones inside a desk."),
 ("--desk-48","#96B7AC","Desk green 48%","The desk's words on the dark ground: 8.3:1 on the page."),
 ("--desk-24","#CADBD6","Desk green 24%","The edge of a desk's opener and of Home's desk cards."),
 ("--desk-12","#E5EDEA","Desk green 12%","A desk's chips and its selection."),
 ("--desk-6","#F2F6F5","Desk green 6%","The faintest desk tint. A desk opener's ground is Boreal Green 7% into the raised background."),
 ("--desk-text","#246853","Desk green, text","Words in the desk's colour: links, eyebrows, a chip's words. Boreal Green on white (5.5:1 on its 12% tint); the 48% step in dark mode."),
]
# ── LEARN IS GREEN (2.0) ────────────────────────────────────────────────────────────────
# The brand green, every step of it unchanged, moved from the primary to Learn. It is the
# film's own colour. Since REV 63 the desks share it.
LEARN = [
 ("--learn","#246853","Learn green","Boreal Green — Learn's, and the desks' too since REV 63: its pages, its card on Home, the tags, Opens next, the XP, the film's leaves and marks. 6.6:1 on white."),
 ("--learn-hover","#33735F","Learn green, hover","A Learn key under the pointer."),
 ("--learn-pressed","#184537","Learn green, pressed","Pressed Learn keys and their shelf."),
 ("--learn-72","#619283","Learn green 72%","A path's open steps; icon mid-tones on Learn."),
 ("--learn-48","#96B7AC","Learn green 48%","Learn's words on the dark ground: 8.3:1 on the page."),
 ("--learn-24","#CADBD6","Learn green 24%","The edge of Learn's card on Home."),
 ("--learn-12","#E5EDEA","Learn green 12%","A Learn tag, a leaf's fill."),
 ("--learn-6","#F2F6F5","Learn green 6%","The faintest Learn tint; the cover's disc."),
 ("--learn-text","#246853","Learn green, text","Learn's words: eyebrows, links, a tag's words. Boreal Green on white; the 48% step in dark mode."),
]
# ── UNDER CONSIDERATION ───────────────────────────────────────────────────────
CONSIDERING = [
 ("--primary-hover", "A functional step, not a colour: the foreground key's hover face. It is in the file because the key needs it, and nothing else uses it."),
 ("--desk-hover",    "The same kind of resident: the desk key's hover face, Aurora Green as on Learn. Too close to Boreal Green to read as a colour of its own."),
 ("--learn-hover",   "Aurora Green, the Learn key's hover face. Too close to Boreal Green to stand alone (Rose, 10 Sep 2026); it moved with the green to Learn."),
 ("--primary-glow",  "Birch Sap. On trial since 8 Sep 2026 and still without a job. The monochrome base has no glow, so it waits here: it earns a job or it goes."),
]

ACCENTS = [
 ("--gold","#BC9635","Bullion","Earned: certificates. And attention — the edge of a card that needs you and the shelf of the attention key. About 2% of any surface."),
 ("--gold-light","#E3C98C","Gold, light","Champagne. The certificate medal, top of the gradient; the attention label and the attention key’s face."),
 ("--gold-dark","#E1EAE4","Mint Cream","A pale, cool ground — quieter than white. The public site's quiet band; never inside the app, where a tinted ground belongs to a role."),
 ("--warning","#E54B28","Fiery","Errors and nothing else: a field that is wrong, Freya’s needs-you ring, her has-something dot. Never a loss (that is bordeaux) and never a series in a chart."),
 ("--warning-dark","#661C28","Night Bordeaux","Error text on white, and the pressed face of a destructive key. The deep end of the losses."),
 ("--midnight-violet","#2B0515","Midnight Violet","The tip in dark mode — the box that names a folded icon, with white words."),
 ("--purple-dark","#5B3E9E","Purple Crystal","A thing being tried: the Lab, Beta, the Claude files. On white."),
 ("--purple-bg","#1E1830","Dark Purple","The surface behind a purple thing on the dark ground."),
]

# ══ CHART COLOURS (2.0) ═══════════════════════════════════════════════════════════════
# From the chart-colours sandbox, second round (mockups/chart-colours-sandbox.html, approved
# by Christian 3 Oct 2026) and the platform's CHART COLOURS block, names and values exactly as
# the app has them, so the app can drop its block for these. Set in OKLCH and checked with
# the data-viz validator, light on white and dark on #202020. THE QUESTION PICKS THE FAMILY:
#   How much do we have?        your wealth: one green in six steps (darker is larger on white)
#   What are we invested in?    the asset classes, liquid green and illiquid blue
#   What sits inside a class?   five shades of that class, the largest first
#   How did we do?              one line rule, and gains and losses around a grey
# Words never wear a data colour; every fill has an foreground token for the words laid on it
# (--*-ink), measured below rather than chosen by eye. Bullion and Fiery are never a series.
WEALTH = [
 ("--map-1","#184537","Your wealth 1","The largest block of what you own: Records, Home's map, the statement. One green in six steps — the brand green's own steps, as before 3 Oct (REV 63) — darker is larger on white; lighter is larger in dark mode."),
 ("--map-2","#246853","Your wealth 2","The second step."),
 ("--map-3","#33735F","Your wealth 3","The third step."),
 ("--map-4","#619283","Your wealth 4","The fourth step. Black words from here on."),
 ("--map-5","#96B7AC","Your wealth 5","The fifth step."),
 ("--map-6","#CADBD6","Your wealth 6","The smallest block, and the +n block that folds the rest."),
]
CLASSES = [
 ("--c-cash","#BB9C4D","Cash","Liquid, ochre."),
 ("--c-bonds","#52819B","Bonds","Liquid, slate blue."),
 ("--c-eq","#1E6737","Listed equities","Liquid, pine green."),
 ("--c-hf","#38B4B3","Hedge funds","Illiquid, teal."),
 ("--c-re","#BD89CE","Real estate","Illiquid, heather violet."),
 ("--c-pc","#B65F32","Private credit","Illiquid, copper."),
 ("--c-pe","#3B4CA6","Private equity","Illiquid, indigo."),
 ("--fam-liquid","#298954","Liquid","The liquid family as one colour, when a chart shows only the two."),
 ("--fam-illiquid","#2B58B1","Illiquid","The illiquid family as one colour."),
 ("--other","#A6A6A6","Other","Valuables, vehicles, anything without a class. Never a colour of its own."),
]
_HOLD = [("cash","Cash",["#443300","#6C5304","#947623","#BB9C4D","#E4C475"]),
         ("bonds","Bonds",["#053A51","#2D5D75","#52819B","#77A7C2","#9DCFEB"]),
         ("eq","Listed equities",["#02411C","#1E6737","#468C59","#6CB37E","#94DBA4"]),
         ("hf","Hedge funds",["#023E3E","#046463","#088C8B","#38B4B3","#68DDDB"]),
         ("re","Real estate",["#4C1D5A","#70407F","#9663A5","#BD89CE","#E6B0F7"]),
         ("pc","Private credit",["#5A2201","#8D3A02","#B65F32","#E08559","#FFB38F"]),
         ("pe","Private equity",["#1E277E","#3B4CA6","#5B72CF","#7F99FA","#B3C5FF"])]
HOLDINGS = [(f"--h-{k}-{i+1}", hx, f"{nm} {i+1}",
             "The largest holding inside the class." if i == 0 else f"Holding {i+1} inside {nm.lower()}, by size.")
            for k, nm, ramp in _HOLD for i, hx in enumerate(ramp)]
CHART_LINES = [
 ("--you","#246853","You","Your line: the desk green, solid. The household is always the green line."),
 ("--ref-1","#A95F23","Reference","Copper: an index, the indicator in focus, a second scenario. Solid."),
 ("--ref-2","#9A9A9A","Second reference","Grey, dashed. A third line becomes small multiples, never a fourth colour."),
 ("--gain-1","#1F507C","Gain, strong","North Sea. Gains and losses: three equal steps each way around a grey, blue for gains."),
 ("--gain-2","#547EA8","Gain","Fjord Blue. The middle gain step."),
 ("--gain-3","#94B5D6","Gain, slight","Glacier Blue. The slightest gain."),
 ("--mid","#ECECEC","Neither","Snowfield. No change: the grey the two sides meet at."),
 ("--loss-3","#DA9FA3","Loss, slight","Frosted Rosehip. The slightest loss. Money called into a fund sits on the loss side."),
 ("--loss-2","#B25D65","Loss","Lingonberry. The middle loss step."),
 ("--loss-1","#812A37","Loss, strong","Use Iron Red for the strongest loss."),
 ("--owe-1","#485955","What you owe","Under what you own, to the same scale. The brand's grey, never red."),
 ("--owe-2","#687672","What you owe, second","The second band of what you owe; the smaller debts."),
]
# ── the dark twins, in the same order (dark mode, opt-in through data-mode) ──
_CHART_DARK = {
 "--map-1":"#CADBD6","--map-2":"#96B7AC","--map-3":"#619283","--map-4":"#33735F","--map-5":"#246853","--map-6":"#184537",
 "--c-cash":"#D0B062","--c-bonds":"#8BBCD7","--c-eq":"#589E6B","--c-hf":"#52C9C8","--c-re":"#D29DE3","--c-pc":"#CA7145","--c-pe":"#6C85E4",
 "--fam-liquid":"#46A16B","--fam-illiquid":"#4777D2","--other":"#6E6E6E",
 "--you":"#96B7AC","--ref-1":"#CB7B48","--ref-2":"#6E6E6E",
 "--gain-1":"#96C3F0","--gain-2":"#6697C7","--gain-3":"#3D6D9A","--mid":"#3A3A3A","--loss-3":"#A24852","--loss-2":"#CC757C","--loss-1":"#EDA9AD",
 "--owe-1":"#485955","--owe-2":"#687672",
}
_HOLD_DARK = {"cash":["#FBDA8B","#D0B062","#A78838","#7F6204","#543F00"],
              "bonds":["#B9E5FF","#8BBCD7","#6393AE","#3D6D85","#17485F"],
              "eq":["#AAF2BB","#81C892","#589E6B","#307746","#025124"],
              "hf":["#80F4F2","#52C9C8","#15A09F","#037575","#034D4C"],
              "re":["#F3CFFE","#D29DE3","#A975B9","#814F90","#5A2B68"],
              "pc":["#FFD3C0","#F6996C","#CA7145","#9F4A1B","#6E2B01"],
              "pe":["#D2DDFF","#99B0FF","#6C85E4","#495DB8","#29368E"]}
for _k, _r in _HOLD_DARK.items():
    for _i, _h in enumerate(_r): _CHART_DARK[f"--h-{_k}-{_i+1}"] = _h
def dark_of(tok):
    """A chart colour's dark twin — the page states both on every chip."""
    return _CHART_DARK.get(tok)

# ── THE INK ON EVERY FILL, MEASURED ──
# Black or white, whichever measures higher against the fill (WCAG relative luminance),
# so the words on a block are never a choice made by eye. Light and dark each get their own.
def _lum(hx):
    c = [int(hx.lstrip('#')[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def _ink(hx):
    L = _lum(hx)
    return "var(--white)" if (1.05 / (L + .05)) >= ((L + .05) / .05) else "var(--black)"
_INKED = WEALTH + CLASSES[:7] + HOLDINGS
CHART_INKS = [(f"{t}-ink" if not t.startswith("--map-") else t.replace("--map-", "--map-ink-"), _ink(hx), f"Words on {nm}", "Measured: black or white, whichever reads.")
              for t, hx, nm, _ in _INKED]
CHART_INKS_DARK = [(i[0], _ink(_CHART_DARK[t]), "") for i, (t, *_ ) in zip(CHART_INKS, _INKED)]

# ── OLD NAMES, NEW COLOURS ──
# The 1.x data names, pointed at their 2.0 colours, so a page moved onto 2.0 keeps drawing.
# Use current tokens for new work. These aliases keep existing charts working.
ALIASES = [
 ("--d-equities","var(--c-eq)","Equities (1.x name)","Now Listed equities, deep green."),
 ("--d-fixed","var(--c-bonds)","Fixed income (1.x name)","Now Bonds, slate blue."),
 ("--d-private","var(--c-pe)","Private markets (1.x name)","Now Private equity, indigo."),
 ("--d-real","var(--c-re)","Real assets (1.x name)","Now Real estate, heather violet."),
 ("--d-cash","var(--c-cash)","Cash (1.x name)","Now Cash, ochre."),
 ("--l-property","var(--map-1)","Property (1.x name)","Earth is retired: property is your wealth's green, like everything you own."),
 ("--l-owed","var(--owe-1)","What is owed (1.x name)","Now --owe-1."),
 ("--l-owed-2","var(--owe-2)","What is owed, second (1.x name)","Now --owe-2."),
 ("--chart-bg","var(--bg-raised)","Chart background","A chart sits on the raised card. The warm Birch White is retired."),
]
# kept as names so older code that imports them still runs
DATA = CLASSES
WEALTHMAP = WEALTH

# ── COLOUR ROLES — who is speaking (2.0) ──
#   voice · token · colour name · where it speaks · where it never does
ROLES = [
 ("The base", "--black", "Black and white", "The bars, the menus, the pages, type and lines. The key is foreground; the current place is black with white words.", "Never tinted. A grey is a tint of the foreground, not a colour."),
 ("Desk accent", "--desk", "Boreal Green", "Inside a desk: its keys, links and eyebrows, the chosen state, the opener's ground, your line in a chart.", "The same green as Learn. Never in Freya's voice."),
 ("Freya", "--black", "Black", "Her key, her bar, her summaries and every Ask Freya key. White in dark mode.", "She has no colour of her own, so she is never read as data."),
 ("Learn", "--learn", "Boreal Green", "Learn's pages, its card on Home, the tags, Opens next, the XP, the film's marks.", "Shared with the desks. Elsewhere green is only ever data."),
 ("Earned", "--gold", "Bullion", "A certificate once it is earned, and attention: the card that needs you.", "About 2% of a screen. Never a series."),
 ("Wrong", "--warning", "Fiery", "A field that is wrong, Freya's needs-you ring, her has-something dot.", "Never a loss, never decoration."),
]

DARK = [
 ("--bg","#161616","The page."),
 ("--bg-raised","#202020","A card lifts lighter than the page."),
 ("--bg-sunken","#292929","An inset goes lighter again."),
 ("--border","#333333","Hairlines."),
 ("--border-strong","#424242","The edge of an object."),
 ("--text","#FFFFFF","Body text."),
 ("--text-secondary","#A8A8A8","8.4:1 on the page."),
 ("--text-tertiary","#8C8C8C","5.4:1 on the page, 4.9:1 on a card."),
 ("--text-disabled","color-mix(in srgb,#A8A8A8 50%,#161616)","Half the secondary grey over the page; never carries information."),
 ("--heading","#FFFFFF","Headings are white."),
 ("--text-link","#FFFFFF","Links are white, underlined."),
 ("--text-selected","#FFFFFF","White on the selection."),
 ("--text-error","#D4A894","The dark-mode error text."),
 ("--bg-selected","#3B3B3B","White 16% into the page."),
 ("--bg-current","#FFFFFF","The current place turns white."),
 ("--text-current","#000000","With black words."),
 # the primary turns: a white key with black words on a grey shelf, as the brand's white key
 ("--primary","#FFFFFF","The foreground key is white on the dark ground."),
 ("--primary-hover","#ECECEC","A step down from white."),
 ("--primary-pressed","#A8A8A8","Its shelf and its pressed face: the secondary grey. Black words read 8.8:1 on it."),
 ("--primary-72","#BEBEBE","White 72% into the page."),
 ("--primary-48","#868686","White 48% into the page."),
 ("--primary-24","#4E4E4E","White 24% into the page."),
 ("--primary-12","#323232","White 12% into the page."),
 ("--primary-6","#242424","White 6% into the page."),
 ("--primary-ink","#000000","Black words on the white key."),
 # the role colours keep their faces; their words and tints re-mix over the dark page
 ("--desk-text","#96B7AC","Desk green 48%: 8.3:1 on the page."),
 ("--desk-24","#1C372E","Boreal Green 40% into the page."),
 ("--desk-12","#192A25","Boreal Green 24% into the page."),
 ("--desk-6","#18201D","Boreal Green 12% into the page."),
 ("--learn-text","#96B7AC","Learn green 48%: 8.3:1 on the page."),
 ("--learn-24","#1C372E","Boreal Green 40% into the page."),
 ("--learn-12","#192A25","Boreal Green 24% into the page."),
 ("--learn-6","#18201D","Boreal Green 12% into the page."),
] + [(t, v, "The dark twin.") for t, v in _CHART_DARK.items()] + CHART_INKS_DARK

TYPEFACES = [
 ("Lexend","sans","One face \u2014 Lexend",
  "The whole estate is set in Lexend: the name, headings, reading text, every number — including the "
  "digits, which a ten-glyph Inter subset drew from 12–13 Sep — the interface and "
  "the small print. Variable on weight, self-hosted, open licence. Weight and size do the work a second "
  "or third typeface used to do. The serif, the grotesk and the monospace are withdrawn (REV 31).",
  [("Display","--text-display","34–58px",400),("Heading","--text-heading","28–42px",600),
   ("Title","--text-title","24–32px",600),("Subhead","--text-subhead","19–21px",500),
   ("Reading","--text-reading","17px",400),("Label","--text-label","13px",500)]),
]

# ── the type ladder (12 Sep 2026) ──────────────────────────────────────────
# SIX sizes. The estate was running about thirty across the landing site, the brand page
# and the nav, because this ramp was drawn on the page as a specimen but never emitted as
# tokens — so nothing could be built from it. It is tokens now.
#
# Six, not sixteen. Every rung has a job no other rung does, and two rungs one pixel
# apart is not a ladder — the old ramp's Control 16 and Reading 17 are one rung, and its
# Label 13 and Data 13 were always one size wearing two weights.
#
# THE SMALLEST TOKEN IS 13px, so the house floor of 12 cannot be broken by using the
# ladder. Weight does the rest of the work: one face, and a rung plus a weight is a style.
#
# THE TOP FOUR ARE FLUID and the bottom two are fixed — the standard practice, and what
# the landing site was already doing by hand. Reading text must not shrink on a phone;
# a 58px headline must. Every clamp is (floor, viewport rate, ceiling).
#   token, value, when
TYPE = [
 ("--text-label",   "13px",
  "The smallest text there is: table headers, chips, figure captions, data, the small print. "
  "Weight 500 for a label, 400 for a number. Nothing on any surface goes below it."),
 ("--text-reading", "17px",
  "All reading text, and the interface with it \u2014 menu items, rows, the inside of a card. "
  "Fixed: body copy does not shrink on a phone."),
 ("--text-subhead", "clamp(19px,1.6vw,21px)",
  "The paragraph that opens a section, and the third-level heading. Weight 500."),
 ("--text-title",   "clamp(24px,2.6vw,32px)",
  "A pull quote, a card's heading, a figure's title \u2014 bigger than the text around it, "
  "but not the thing the section is called. Weight 600."),
 ("--text-heading", "clamp(28px,3.6vw,42px)",
  "A section's heading. Weight 600."),
 ("--text-display", "clamp(34px,4.6vw,58px)",
  "The one headline a page is built around. Once on a page, and never twice. Weight 400 \u2014 "
  "at this size 600 reads as heavy."),
]

# ── the type ladder (12 Sep 2026) ──────────────────────────────────────────
# SIX sizes. The estate was running about thirty across the landing site, the brand page
# and the nav, because this ramp was drawn on the page as a specimen but never emitted as
# tokens — so nothing could be built from it. It is tokens now.
#
# Six, not sixteen. Every rung has a job no other rung does, and two rungs one pixel
# apart is not a ladder — the old ramp's Control 16 and Reading 17 are one rung, and its
# Label 13 and Data 13 were always one size wearing two weights.
#
# THE SMALLEST TOKEN IS 13px, so the house floor of 12 cannot be broken by using the
# ladder. Weight does the rest of the work: one face, and a rung plus a weight is a style.
#
# THE TOP FOUR ARE FLUID and the bottom two are fixed — the standard practice, and what
# the landing site was already doing by hand. Reading text must not shrink on a phone;
# a 58px headline must. Every clamp is (floor, viewport rate, ceiling).
#   token, value, when
# the three line-heights that go with them: a rung and a line-height is a complete style
# ── the weights (12 Sep 2026) ──────────────────────────────────────────────
# THREE. The file offers nine and the estate was using seven — 100, 200, 300, 400, 500, 600
# and 700 — picked page by page because there was nothing to pick from. One face means
# weight carries every distinction a second face would have carried, so it has to be as
# written down as the sizes are.
#
# Under 400 dies: at reading size Lexend's light weights lose their stems, and on the dark
# ground they vanish. Over 600 blocks up: 700 is barely separable from 600 and reads heavy.
# A rung, a weight and a line-height is a complete style, and there are no others.
WEIGHT = [
 ("--weight-reading", "400", "Reading text, and the display headline — at 58px, 600 reads as heavy."),
 ("--weight-label",   "500", "Labels, the interface, subheads — anything small that must hold its own."),
 ("--weight-heading", "600", "Headings and titles. The estate's bold; there is no heavier one."),
]
# ── tracking ────────────────────────────────────────────────────────
# Lexend has ONE axis, weight. A face with an optical-size axis tightens itself as it grows;
# this one does not, so the tightening is ours to do — and it is a value, not a number
# retyped on every headline.
TRACKING = [
 ("--track-display", "-.03em", "The display rung. The face has no optical size axis; this is the compensation."),
 ("--track-heading", "-.02em", "Heading and title. Half as much, because they are half the size."),
]
LEADING = [
 ("--lh-display", "1.08", "Display and Heading. Tight — the words are the shape."),
 ("--lh-subhead", "1.3",  "Subhead, and anything set over two or three lines."),
 ("--lh-reading", "1.6",  "Reading text and labels. The comfortable measure."),
]

SPACE = [("--space-1","4px","Inside a chip."),("--space-2","8px","Between a label and its value."),
         ("--space-3","12px","Between cards in a grid."),("--space-4","16px","Inside a small card."),
         ("--space-5","24px","Inside a card."),("--space-6","32px","Between a heading and its body."),
         ("--space-7","56px","Between blocks."),("--space-8","88px","Between sections.")]
# COMPONENT SIZES (REV 54, 30 Sep 2026): three sizes the screen parts share, promoted from the app
# as it was handed over, so no part invents its own.
SIZES = [("--card-icon","24px","A card’s own icon, top right: a tile, a summary box. The line icon at the size it is drawn at."),
         ("--list-mark","32px","A list’s mark and a desk card’s plate: Learn’s path marks, the week’s leaves."),
         ("--sheet-w","560px","The detail sheet: a record’s detail and its forms, over the work.")]
MEASURE = [("Reading measure","66ch","Body copy never runs wider."),
           ("Note measure","64ch","Asides and captions."),
           ("Page","1240px","The widest anything gets."),
           ("Side column","280px","Where supporting evidence sits.")]

SHAPE = [("--r-none","0px","Tables, dividers, figures."),
         ("--r-chip","8px","Version tags and chips."),
         ("--r-card","14px","Cards, fields, panes."),
         ("--r-key","12px","Keys."),
         ("--r-tile","14px","Icon tiles."),
         ("--r-pill","999px","The switch, and the pill labels promoted from the site’s chip — the status label and the filter tag. Nothing else.")]
LINES = [("--line-hairline","1px","Row dividers, table lines. Uses the border colour."),
         ("--line-object","1px","Cards and figures. Uses the strong border."),
         ("--line-heavy","3px","Openings, closings, totals. Uses the text colour."),
         ("--line-figure","1.5px","Figure strokes, round caps."),
         # ── THE ICON STROKE LADDER (Rose, 13 Sep 2026) ───────────────────────────────
         # One stroke value cannot serve every icon size, because a stroke drawn in viewBox
         # units SCALES with the box. The roster is drawn at 1.4 on a 24 box, which renders
         # 0.93px at 16px and 2.68px at 46 — the same icon, nearly three times the weight,
         # which is why the plates in §08 read as heavy beside the line icons.
         #
         # So the ladder is stated in RENDERED pixels and the drawing is held to it with
         # vector-effect:non-scaling-stroke, which takes stroke-width as a device width and
         # ignores the scale. The number in the token is the number on the screen, at every
         # size. Three rungs, because the eye wants a little more weight as an icon grows —
         # not a constant, and not a free-for-all.
         ("--line-icon-s","1.5px","Icons below 24px \u2014 interface glyphs, inline arrows."),
         ("--line-icon","1.75px","Icons 24 to 40px. The ratified stroke, unchanged."),
         ("--line-icon-l","2px","Icons above 40px \u2014 the plates, the section marks.")]
# ── the button — "the hard key" (REV 30) ───────────────────────────────────────
# One button for the estate, chosen 3 Sep 2026 on Lab bench 06. Two parts: a FACE with a
# slight sheen (a fixed overlay of light and shade, identical in every state) and a solid
# OFFSET thrown straight down at 90°. No blur, ever. Hover SINKS the key halfway onto its offset
# (Rose, 27 Sep 2026 — it used to lift, the offset deepening); pressing sets the key all the way down onto it — offset 0, key moves the same distance — so the total height never
# changes and nothing below it shifts. Values are tokens; the variants recolour, never reshape.
KEY = [
 ("--key-touch-target", "48px", "Minimum mobile hit area, not visible face height."),
 ("--input-height", "48px", "Input desktop height, independent of compact buttons."),
 ("--button-white-text", "#000000", "White button label; aliases the black role."),
 ("--key-height",       "40px",  "Default button face. Mobile touch area is separately at least 48px."),
 ("--key-radius",       "12px",  "The key's corner."),
 ("--key-offset",       "2px",   "The solid offset under a key at rest — thrown straight down."),
 ("--key-offset-hover", "1px",   "The offset on hover: half the rest offset \u2014 the key sinks halfway (27 Sep 2026, it used to lift). The face lightens one step."),
 ("--key-offset-press", "0px",   "Pressed: the key sits down onto its offset and moves --key-offset."),
 ("--key-sheen",
  "linear-gradient(180deg,rgba(255,255,255,.16) 0%,rgba(255,255,255,0) 56%,rgba(0,0,0,.12) 100%)",
  "The face's light and shade. Fixed — it never changes between states, so hover animates."),
 ("--key-edge",         "inset 0 1px 0 rgba(255,255,255,.14)", "The lit top edge."),
]
# ── the size ladder (10 Sep 2026) ─────────────────────────────────────────────
# Compact visual ladder approved in Figma. Mobile keeps the face height; a separate
# 48px hit area surrounds compact faces. Padding remains half the face height.
#   name, desktop, mobile, label, radius, offset, icon, when
KEY_SIZES = [
 ("S",  32, 32, 14, 10, 2, 16, "Dense rows: a toolbar, a table row, the second action inside a card."),
 ("M",  40, 40, 15, 12, 2, 18, "The default. Every ordinary action, on every surface."),
 ("L",  48, 48, 16, 14, 3, 20, "The one action a page is built around."),
 ("XL", 56, 56, 18, 16, 4, 22, "A landing hero. Once on a page, and never twice."),
]
# the tokens, derived from the table above so the two cannot disagree
KEY += [(f"--key-height-{n.lower()}", f"{d}px", f"Size {n} — {w}") for n, d, m, l, r, o, i, w in KEY_SIZES]
KEY += [(f"--key-radius-{n.lower()}", f"{r}px", f"Size {n}'s corner.") for n, d, m, l, r, o, i, w in KEY_SIZES]
KEY += [(f"--key-offset-{n.lower()}", f"{o}px", f"Size {n}'s offset at rest. Hover halves it and the key sinks the same; pressed is 0.") for n, d, m, l, r, o, i, w in KEY_SIZES]
KEY += [(f"--key-label-{n.lower()}",  f"{l}px", f"Size {n}'s label.") for n, d, m, l, r, o, i, w in KEY_SIZES]
KEY += [(f"--key-icon-{n.lower()}",   f"{i}px", f"Size {n}'s icon. Never below the 16px floor.") for n, d, m, l, r, o, i, w in KEY_SIZES]

KEY_VARIANTS = [
 ("Primary",   "primary → primary-hover → primary-pressed; offset primary-pressed; primary-ink label — Polar Night on a black shelf with white words; in dark mode white with black words on a grey shelf",
               "The one action on a surface."),
 ("In a role's colour", "the same key inside a role scope: .on-desk and .on-learn take Boreal Green; Freya speaks in the foreground",
               "Colour says who is speaking: a desk's action and Learn's are green (REV 63). The key recolours and never reshapes, and a place has one role."),
 ("White / Black text", "white → 92% white → 88% white; white offset at 30%; black label",
               "On the dark ground and on an image. In dark mode the foreground key turns into this key."),
 ("Cream",     "bullion at 10% on white, offset bullion at 42% into that; text label",
               "The featured tier's action — earned, not loud."),
 ("Outline", "outlined in the primary (white on dark); offset alone, no face",
               "The second action beside a primary. On a coloured or tinted surface it is drawn in black (white on dark) \u2014 words, outline and shelf \u2014 so it holds on the tint and still reads as the second action; the link-coloured words and grey outline are for white backgrounds only. The surface carries .on-tint, or sets --key-secondary-text, -edge and -wash (Rose, 29 Sep 2026)."),
 ("Quiet",     "text only, primary-12 wash on hover; no offset",
               "A third action, or one inside a card."),
 ("Disabled",  "background-sunken face, text-secondary label; no offset, no motion",
               "The label is still information — it is never faded into the disabled colour."),
 # added 10 Sep 2026 — the family was five variants and a product needs these five more
 ("Destructive", "Fiery mixed with Night Bordeaux on the face and hover; Night Bordeaux when pressed and for the offset; white label",
               "Deleting or removing something that cannot be got back. Never a surface's default, and always beside a quiet way out."),
 ("With an icon", "any variant's colours; the icon takes the size's own icon value and leads the label",
               "When the icon says something the label cannot — a download, a link that leaves."),
 ("Icon only",  "any variant's colours, square: the width equals the height",
               "A toolbar or the corner of a card, where the symbol is unmistakable. It always carries a spoken label."),
 ("Pending",    "the label and button size stay in place; a spinner accompanies the label and repeat activation is blocked",
               "Announce saving, success and errors in nearby status text. Restore the action when the user can retry."),
 ("Full width", "any variant's colours, stretched to its container",
               "The phone, and the last row of a form."),
]

# ── the hero wash — the one gradient the estate owns ──────────────────────────
# Matched 3 Sep 2026 to the original design file by sampling it. It is TWO glows over a
# lifted field, not one hotspot: a soft glow with a little white in it in the top-left, a
# stronger primary glow rising out of the bottom-right, and a dark trough of nearly plain
# --bg-dark running through the top-right between them. Every stop is a stated mix of two
# file values (§21), so the wash moves if the green moves. It dresses the top of a page —
# the landing header today — and nothing else: the other dark bands stay flat --bg-dark.
# ── the hero wash — 2.0: MIDWINTER, LIT ───────────────────────────────────────
# The 1.x wash was the brand green glowing out of a dark green. The base is monochrome now, so
# the wash is light on Midwinter and nothing else: a soft glow with a little white in it top
# left, a stronger one rising out of the bottom right, a trough of plain Midwinter between them.
# Written in --white and --bg-dark, the two values that do NOT turn with the mode, so the wash
# looks the same on a page in dark mode. The colour specimens in Gradient run the same recipe
# on the role colours; they are specimens, not brand values.
WASH = [
 ("--wash-hero",
  "radial-gradient(95% 75% at 6% 4%,color-mix(in srgb,var(--white) 13%,var(--bg-dark)) 0%,transparent 60%),"
  "radial-gradient(105% 95% at 97% 104%,color-mix(in srgb,var(--white) 21%,var(--bg-dark)) 0%,transparent 72%),"
  "radial-gradient(70% 62% at 82% 6%,color-mix(in srgb,var(--white) 2%,var(--bg-dark)) 0%,transparent 70%),"
  "color-mix(in srgb,var(--white) 6%,var(--bg-dark))",
  "The header wash: Midwinter, lit. The top of a page, and nothing else."),
]

WASH_STOPS = [
 ("Top-left glow",     "white 13% into bg-dark",  "95% x 75% at 6% 4%, out to transparent at 60%."),
 ("Bottom-right glow", "white 21% into bg-dark",  "105% x 95% at 97% 104%, out to transparent at 72%."),
 ("Top-right trough",  "white 2% into bg-dark",   "70% x 62% at 82% 6%, out to transparent at 70%."),
 ("The field under it","white 6% into bg-dark",   "Flat. Everything above sits on it."),
]


MOTION = [("--t-state","140ms","Hover, press, focus. A state change."),
          ("--ease","cubic-bezier(.2,.8,.2,1)","The one easing curve — the site and the product already used it; now it has a home."),
          ("--t-move","240ms","Something entering or leaving.")]

# ── line icons — every icon below 20px, and every icon you operate ─────────────
# The illustrated icons (§09) are Finna's own drawings and stand at 20px and up. Everything
# else is a line icon, and line icons are not drawn here: they are pulled from one open set,
# vendored file-by-file, and restyled to the brand's stroke. If a name is not in
# ICONS it is not a brand icon — the same law as colour (§21).
ICON_SET = dict(
  name="Lucide", version="1.39.0", license="ISC", url="https://lucide.dev",
  grid=24, caps="round", stroke="--line-icon",            # 1.75 — the file's 2 is restyled
  vendored="Assets/Icons/lucide/",                         # the raw files + LICENSE, untouched
  emitted="brand-v4/icons.json",                              # the brand versions, generated
  floor="16px", why=("Consistent 24-grid, round caps, ~2,000 glyphs, permissive licence, "
                     "and a stroke we can set to ours. Finance-adjacent glyphs are covered; "
                     "the the icon set carries identity, so it never has to shout."),
)
ICONS = [
  # key · Lucide name · job — IN USE across the pages
  ("arrow",           "arrow-right",     "A link that goes somewhere on this site."),
  ("top",             "arrow-up",        "Back to the top of the page."),
  ("external",        "arrow-up-right",  "A link that leaves the site."),
  ("close",           "x",               "Dismiss."),
  ("menu",            "menu",            "The site nav on a phone."),
  ("download",        "download",        "A file you will receive."),
  ("sun",             "sun",             "Theme switch — light."),
  ("moon",            "moon",            "Theme switch — dark."),
  ("trend",           "trending-up",     "Allocation and performance notes."),
  ("shield",          "shield-check",    "Protection: what is covered."),
  ("statement",       "file-text",       "The record: what is on file."),
  ("build",           "asterisk",        "A build-only marker on internal pages."),
  ("tier-foundation", "layers",          "Service level — Foundation."),
  ("tier-office",     "crown",           "Service level — Family Office."),
  ("tier-pro",        "gem",             "Service level — Family Office Pro."),
  ("present",         "presentation",    "Show a deck full screen, to present it — the investor deck's top bar (REV 60)."),
  # key · Lucide name · job — RESERVED for the app: pulled, restyled, not yet placed
  ("check",           "check",           "Done, covered, confirmed."),
  ("chevron",         "chevron-down",    "Opens a list or a section."),
  ("next",            "chevron-right",   "The next step in a module — bottom of the screen, thumb reach."),
  ("info",            "info",            "Explanation on request."),
  ("alert",           "triangle-alert",  "Something needs the client. Uses the warning colour."),
  ("search",          "search",          "Find."),
  ("plus",            "plus",            "Add."),
  ("lock",            "lock",            "Locked until understanding is demonstrated."),
  ("calendar",        "calendar",        "A date."),
  ("eye",             "eye",             "Show / reveal."),
  ("settings",        "settings",        "Preferences."),
  ("user",            "user",            "One person."),
  ("users",           "users",           "The household."),
  ("home",            "house",           "Home."),
  ("chart",           "chart-line",      "A figure lives here."),
  ("wallet",          "wallet",          "What you own."),
  ("learn",           "graduation-cap",  "Learn."),
  ("bell",            "bell",            "Something happened."),
  ("sidebar",         "panel-left",      "Folds and opens the product's main bar and sub menu (REV 44)."),
  ("more",            "ellipsis",        "A page's own options, at the end of the phone's header — Edit view on a Suggested view (REV 44)."),
]

BANS = [
 ("Set an icon as a text glyph",
  "A ↓ or → typed as a character inherits the label's font size and weight — at 11px mono it "
  "lands around 10px and reads as dirt on the button. It also cannot take a stroke weight, "
  "cannot align to the cap height, and changes shape with the face.",
  "Draw it. Inline SVG, 16px minimum, 1.75 stroke, currentColor so it inherits the control's state."),
 ("Cream and italic serif","The private-bank pastiche. It signals heritage nobody has yet.",
  "White, black foreground, and the working shown."),
 ("Navy with neon data-glow","Fintech dashboard cosplay. Glow implies a machine deciding.",
  "Black foreground on white, one role colour, and a number with its method attached."),
 ("Gradient confetti","Neobank playfulness. This is a household's balance sheet.",
  "A flat background, one accent, and space."),
 ("A number in a badge","A figure with no working attached is decoration.",
  "Set the figure in Lexend, lining and tabular, next to what it was derived from \u2014 the serif is withdrawn (REV 31)."),
 ("A fourth hue","Every extra colour costs the reader a lookup. Outside a chart the roster is the foreground, "
  "the green of the desks and Learn, Bullion and Fiery — and the purple only ever for a thing being tried.",
  "Tints of the foreground, one role colour per place, and the chart colours inside chart marks."),
]

FIGURES = [
 ("F1","Lines only","Strokes at 1.5px, round caps, radius 10 on node cards. No fills, no shadows, no effects."),
 ("F2","One working part","Exactly one element per figure is in colour: the thing being explained, in the colour of whoever is speaking — Boreal Green in a desk or on Learn, the foreground elsewhere. Two coloured elements means two figures."),
 ("F3","Numbered and captioned","Every figure carries FIG. N and one caption stating what to see. If it needs the body text to be understood, it is not done."),
 ("F4","Labels are horizontal","Names, annotations and measurements are all Lexend \u2014 weight and size do the separating, never a second face. Corrected 7 Sep 2026: this rule still named the serif, the grotesk and the monospace, all three withdrawn in REV 31."),
 ("F5","Leader lines, not legends","Point at the thing rather than making the reader hold a key in their head."),
]

REVISIONS = [
 ("REV 76","17 Dec 2026","Added the 16 At Home page templates, responsive previews, page outlines and route-specific AI guidance."),
 ("REV 75","17 Dec 2026","Added website inputs and forms, interactive validation and retry, selection controls and button states. Separated app references and corrected foundation sample layouts."),
 ("REV 74","17 Dec 2026","Added Freya’s Sea Glass portrait, listening gesture, scripted questions, source records and weekly briefing. Updated AI guidance for the website and existing app."),
 ("REV 73","17 Dec 2026","Added the At Home wordmark, ten website icons, responsive photo examples and team portraits. Separated website artwork from app references in the guide and AI instructions."),
 ("REV 72","17 Dec 2026","Added eight working website examples, including desk controls, disclosures, Learn feedback, plan comparison and the captioned film. Updated AI guidance."),
 ("REV 71","17 Dec 2026","Linked the full Lexend prototype and added five responsive At Home layouts with matching AI guidance."),
 ("REV 70","17 Dec 2026","Added the At Home header, desktop and mobile menus, footer and local full-width preview."),
 ("REV 69","17 Dec 2026","Added At Home website colours, fluid type, responsive spacing and pill actions. Existing app controls are separate."),
 ("REV 68","17 Dec 2026","Started Brand System 4.0 from 3.0 revision 67 for the redesign. The visual rules are unchanged."),
 ("REV 67","14 Dec 2026","Simplified For AI by keeping review checks in the project instructions."),
 ("REV 66","14 Dec 2026","Added project instructions, a design checklist, structured rules and an offline reference in For AI."),
 ("REV 65","14 Dec 2026","Improved chart themes, label contrast, mobile controls and implementation guidance."),
 ("REV 64","10 Dec 2026","Brand System 3.0: a static header mark, simpler navigation and one shared implementation guide."),
 ("REV 63","23 Nov 2026","BACK TO GREEN (Rose, 23 Nov 2026: \u201cBlue was not suited for us\u201d). The desks take the brand green again: every --desk step is the Boreal Green ramp Learn already uses, light and dark, and the line rule\u2019s --you follows the desk. Your wealth\u2019s map, the desks\u2019 blue in six steps, is the brand green\u2019s six steps again, as it was before 3 Oct. Harbour, the blue 2.0 gave the desks, is retired. The token names stay, so pages and the app that read --desk-* turn green by themselves. Unchanged: the monochrome base, Freya\u2019s black, Bullion and Fiery, and the other chart colours for money (the asset classes, illiquid blue among them, and the gains), which are data, not a role."),
 ("REV 62","15 Oct 2026","BRAND SYSTEM 2.0 — THE MONOCHROME BASE (Christian, 15 Oct 2026: “the Black and white monochrome is the base of the app, implementing the blue and the green colors and the other colors”). A new version beside the old one: the 1.x document stays whole as the Old Brand System (brand/), and every other page of the estate reads it until it is moved. WHAT CHANGED: the primary is foreground — Polar Night on a black shelf, white with black words in dark mode, with --primary-ink for the words on it; the current place is black with white words (--bg-current, --text-current), as the app's menus and lenses already draw it; links are black and underlined in the base. COLOUR SAYS WHO IS SPEAKING: the desks are Harbour blue (--desk-*), Learn is Boreal Green and alone (--learn-*, the old primary ramp unchanged), Freya is black; components.css gains the role scopes .on-desk and .on-learn, which hand a role's colour to the primary family, the way the app's COLOUR ROLES block does. THE CHART COLOURS from the sandbox's second round are brand values, with the app's names: your wealth in six blues (--map-1…6), the asset classes in two families (liquid green, illiquid blue, --c-*), five shades inside each class (--h-*), the line rule (--you, --ref-1 copper, --ref-2 grey dashed), gains and losses around a grey, what you owe in the brand's grey, each with its dark twin and a measured foreground token. The 1.x data names point at their 2.0 colours. The one dark surface is Midwinter #161616, the closing ground Polar Night, the hero wash Midwinter lit. Bullion, Champagne, Fiery, Night Bordeaux and the purples keep their jobs."),
 ("REV 61","4 Oct 2026","Freya UI Identity (Rose, 4 Oct 2026: \u201cwe want to make an extended identity to Freya\u201d; \u201cwrite all this into the brand system under a section called Freya UI Identity\u201d). A new section after Freya: her own look beside the brand\u2019s, and only where she is, in her bar. Her mark flat and still (the 3D turning of 2 Oct left the app; the Lab bench stays). Soft keys: her key and the send key as discs of her glass, lit from the top left, hollow when pressed (the Freya Key Lab, B). The aurora: no line round her field, her four colours glowing behind it, turning and breathing (the Freya Glow Lab, E). Liquid glass for her bar (the Freya Glass Lab, E). Live in the app\u2019s frame.css; the values are written in the section and are not tokens yet."),
 ("REV 60","1 Oct 2026","A present icon (Rose, 1 Oct 2026: \u201cmake a present icon on \u2018present\u2019 also\u201d). The set had nothing for showing a document full screen, so the Present key in the investor deck\u2019s top bar was the only key there without an icon. Lucide\u2019s presentation (1.39.0, the version the rest of the set is pulled at) joins the roster as present, vendored untouched into Assets/Icons/lucide/ and restyled to the brand stroke like every other icon."),
 ("REV 59","30 Sep 2026","Home\u2019s cards take the desk colour (Rose, 30 Sep 2026: \u201cmake these green bg\u2019s same color as on the desks\u201d). The six cards under Your family office on Home \u2014 the five desks and Learn \u2014 were a green tint, and Learn a Mint Cream one, while the desks they open had one Earth tint since REV 57. Every card now takes that same desk colour: Earth at 13% into the raised background, 18% in dark mode. Home and the desks read as one family; the plain .scene keeps its green for Freya\u2019s summary."),
 ("REV 58","30 Sep 2026","The box for you (Rose, 30 Sep 2026: \u201cdo not use this kind of triangle warning \u2014 use something much more friendly, a notification; the chip should say something else and be a different notification style\u201d). Freya\u2019s first box was Needs you, under the warning triangle, with a Bullion chip on a Champagne card, so the chip disappeared into its own card and the triangle said danger about something that is only the household\u2019s to decide. It is now For you: the bell with Freya\u2019s has-something dot on its corner \u2014 Fiery, but a dot, so it reads as new rather than as an error \u2014 and a calm chip, the raised background with the heading colour (.status-label.notify). The card keeps its Champagne and its one bullion key. On every desk and on Home, in the app, on the brand page and in Figma."),
 ("REV 57","30 Sep 2026","One desk colour (Rose, 30 Sep 2026: \u201cwe have different color themes on DESKS \u2014 we just want one color, same as on Succession\u201d). Every desk\u2019s opener \u2014 Records, Policy, Investment, Protection and Succession \u2014 now takes the Succession tint: Earth at 13% into the raised background, 18% in dark mode. One rule replaces the four per-desk tints in each mode, and Records, which only the app had coloured, joins it. The desk classes stay on the markup as hooks. The plain .scene keeps its green for an opener that is not a desk, such as Home\u2019s summary."),
 ("REV 56","30 Sep 2026","Four key variants built (Rose, 30 Sep 2026: build the missing variants). The family was documented at eleven and shipped as four, so a product screen could not draw a delete, a third action or a form’s last key. brand/components.css gains QUIET — text only, no shelf, no lift, a Primary 12% wash on hover; on a coloured or tinted surface it reads the same --key-secondary-text and -wash that .on-tint sets, so a quiet key and the outlined key beside it always agree about the ground. DESTRUCTIVE — a Fiery face with white words on a Night Bordeaux shelf, which is that token’s own stated job and keeps the rule that a coloured key’s shelf is its face darkened; hover lightens the face a step, pressed sits on Night Bordeaux. Never a surface’s default, and always beside a quiet way out. FULL WIDTH — width only, so the height, radius, shelf and label stay the size’s. ICON ONLY — square, the width equal to the face’s height, always carrying a spoken label. “With an icon” needed no class: .key svg already takes the size’s own --kicon. All four are placed above the disabled rule, so disabled still wins over every variant. MEASURED, NOT ESTIMATED: white on Fiery is 3.9:1, under the 4.5:1 this estate holds itself to — built to the written spec and flagged rather than quietly redrawn; a --warning-dark face would read 11.9:1. PENDING is still only words: the turning ring is a motion decision, not a colour one. SYNCED TO FIGMA the same day: 03 Atoms gains FINNA / Button / Destructive / White text and FINNA / Button / Quiet / Green text, twenty variants each — four sizes by five states — cloned from the green and the outlined sets so every binding, size token and auto-layout rule carries over untouched. The destructive faces and shelves are rebound to warning and warning-dark, its focus ring to warning (the way Bullion’s is bound to gold), and a key-destructive-hover variable joins the 03 Hard keys collection holding the resolved color-mix, exactly as key-bullion-hover already does. Quiet is the outlined set with its border and shelf taken away on every state but disabled, which is shared and wins. FULL WIDTH and ICON ONLY are sizing rather than variants, so they are written into the green set’s description instead of built forty more times: an instance set to Fill container, and one resized square to the face’s own height."),
 ("REV 55","30 Sep 2026","Figma synced with the brand at REV 54 (Rose, 30 Sep 2026: sync the brand system and Figma with everything new up to the handover to Chris). In Finna Brand System 0.5, colour gets a Dark mode \u2014 01 Color \u2192 Light / Dark, the values of tokens.css :root[data-mode=\"dark\"] \u2014 with bg-raised, bg-selected, text-link, text-selected and text-error added and the screen parts\u2019 tints as variables; card-icon, list-mark and sheet-w join the sizes; the header wash is a paint style. 02 gains the full line icon set, the desk plates and both marks. 03 Atoms adds the Bullion key, the outline key on a tint, the link, checkbox, radio, switch, select, slider, status label and icon key, with a dark-mode preview. 04 Molecules and 05 Organisms, empty until now, hold every shared pattern \u2014 the data-screen parts of REV 36\u201337 and the screen parts of REV 54, in the app\u2019s own words. 06 Templates holds the app\u2019s frame as handed over \u2014 the main menu open and folded, the sub menu (grey, and Profile\u2019s green), the top pill and Freya\u2019s bar \u2014 composed into Home (light and dark) and Policy \u00b7 Drift at 1440. The live cards\u2019 demo words now match the app at handover."),
 ("REV 54","30 Sep 2026","The screen parts, promoted from the app as it was handed over (Rose, 30 Sep 2026: sync the brand with everything new up to the handover to Chris). brand/components.css gains PRODUCT \u00b7 SCREENS \u2014 batch 2: the scene (a page\u2019s opener in its desk\u2019s tint, and on the header wash at the very top of a page), the fact tiles, Freya\u2019s summary with its four boxes (Needs you, Noticed, Coming up, Opens next), the desk card with its six small pictures, the note, the boundary, the coming-next list and the detail sheet. The class names are the app\u2019s own, so its markup works with the brand unchanged. Three sizes become tokens: --card-icon 24px, --list-mark 32px and --sheet-w 560px. The status label takes its dark values from the app: the grey label a light wash, the green label the brand green at half with white words. Each part has a live card in Patterns. A new section, At handover, records everything else new in the app and the website as it was delivered \u2014 the app\u2019s frame, its charts, the what-if tools, Learn and the Financial Identity; the site\u2019s hero, the idea with Freya\u2019s light, the five desks, desk covers, pricing, the first week, the facts, the closing, the waitlist and the phone\u2019s navigation \u2014 a picture each, what it is and where it lives."),
 ("REV 53","29 Sep 2026","Pairs and records on a phone (Rose, 29 Sep 2026: the phone pass). LABEL/VALUE PAIRS: at 520px and under, a pair stays side by side while both fit on one line; when they don\u2019t, the value drops under its label and reads from the left, as a sentence \u2014 no more labels squeezed into a column of single words. A figure never drops: a row whose value is .num stays side by side on the right edge, the figure taking at most 60% so its note wraps under it. RECORD ROWS: at 520px and under, the title and the line under it wrap instead of ending in an ellipsis; the words keep at least half the row, and a trailing part wider than the rest (a long status label, a key) drops under them to the right; an address with no spaces breaks where it must. Wider screens are unchanged."),
 ("REV 52","29 Sep 2026","Four atoms built in Figma (Rose, 29 Sep 2026: \u201cdo the Figma stuff\u201d). In Finna Brand System 0.5, page 03 Atoms: FINNA / Info mark (Text 16 / Headline 20 \u00b7 Rest / Hover \u00b7 Light / Dark), FINNA / Tip (Name / Term / Hint / Tag \u00b7 Light / Dark, with editable text), FINNA / Card icon (Line 24 / Plate 32 \u00b7 Light / Dark) and FINNA / Count badge (hugs its number), with an \u201cin use\u201d frame in both modes. Added to the file: a heading colour variable (01 Color, var(--heading)), four tip text styles (FINNA/Tip/Title, Body, Name, Eyebrow), the tip shadow (FINNA/Shadow/Tip), and on 02 the two icons the card icon shows. The file has one colour mode, so dark variants bind white and Midnight Violet directly. Catalogued here as Info mark, Card icon and Count badge beside the Tip."),
 ("REV 51","29 Sep 2026","Icons, cards and tips, swept through the platform (Rose, 29 Sep 2026: \u201cdo not make icons green \u2014 they should stay black\u201d; \u201cway too small \u2014 they blur\u201d; \u201csweep for global changes\u201d). ICONS ARE BLACK OR WHITE: every interface icon takes the heading colour; green stays only where the colour means something \u2014 Learn\u2019s progress marks, the charts, the keys and links an icon is part of, and the marks\u2019 green hover. A CARD\u2019S ICON sits in its top-right corner at a sharp size: a line icon at 24px, the size it is drawn at, a desk plate at 32px. A ROW\u2019S PROGRESS MARK is 32px, and a card\u2019s link is set at a key\u2019s label size (15px), not the small print. EVERY TIP FOLLOWS THE POINTER \u2014 the \u201ci\u201d, the Learn tags, one-line hints and the points in a picture; never the browser\u2019s own title tooltip. Charts that step through their data keep their tip on the point. OVER AN \u201ci\u201d THE ARROW GROWS: no hand and no help cursor; a drawn arrow stands in for the system\u2019s and grows half as large again from its tip, and shrinks back on the way out (a mouse only; none with reduced motion)."),
 ("REV 50","29 Sep 2026","The \u201ci\u201d is a raised mark (Rose, 29 Sep 2026: \u201cnot just before a full stop, raise it a little, solid black or white, a little smaller\u201d). It goes after any full stop, comma or colon that touches its term, like a footnote mark \u2014 \u201cyour ceiling.\u24d8\u201d \u2014 raised so its top sits just over the capitals, a solid circle in the heading colour with the i cut out in the page colour (black with a white i; white with a black i on the dark ground). 16px in running text, 20px in a headline (was 20 and 26). Touch keeps its larger invisible hit area."),
 ("REV 49","29 Sep 2026","Freya\u2019s dot (Rose, 29 Sep 2026). Has something is a Fiery dot, larger (r 6, was 4.5, green), and the rings are cut back round it by a small gap so it reads as news on her mark, not a blob on a ring. It is Fiery wherever she appears, the black-and-white menus included."),
 ("REV 48","29 Sep 2026","Key details (Rose, 29 Sep 2026). A coloured key's shelf is its colour darkened: the attention key's Bullion shelf takes a quarter black \u2014 the bright shelf was too colourful. The secondary key's outline is a real border instead of an inset shadow, and its shelf is stacked, so its bottom corners no longer step or show a hairline where the outline meets the shelf. THE FOCUS RING HOLDS THE SHELF: it is drawn round the face and the shelf with the same 3px gap all round, instead of an outline that hugged the face and let the shelf crowd its bottom edge."),
 ("REV 47","29 Sep 2026","Secondary keys on a tint are drawn in black, not just their words (Rose, 29 Sep 2026: too weak in both modes). On a coloured or tinted surface the outlined key takes black words, a black outline and a black shelf \u2014 white on the dark ground \u2014 and a faint black wash on hover. A filled white/black key was tried and turned down: it must still read as the second action. .on-tint sets it; a surface can set --key-secondary-text, -edge and -wash itself."),
 ("REV 46","29 Sep 2026","Two rules written down (Rose, 29 Sep 2026). EVERY TIP FOLLOWS THE POINTER: on hover a tip sits beside the pointer and moves with it, fading in and out \u2014 the folded menu's names, the \u201ci\u201d tags, any icon; keyboard focus places it beside the control and a tap pins it. The Tip joins the catalogue. SECONDARY KEYS ON A TINT TAKE BLACK WORDS: on a coloured or tinted surface the outlined key's label is black (white on dark) instead of green \u2014 the green is for white backgrounds; a surface opts in with .on-tint or sets --key-secondary-text."),
 ("REV 45","28 Sep 2026","The product's frame leaves the brand system for the app (Rose, 28 Sep 2026: \"I need to make one push when working with the Finna app\"). The main bar, the sub menu, the page bar, the phone's header and section keys, Freya's dock, panel and page, and their size tokens (--mainbar-open, --mainbar-folded, --mainbar-icon, --submenu-w, --phone-head, --sheet-w, --r-bar) now live in the platform repo's frame.css; the website never used them. Gone from here: the Product frame pattern, its four catalogue entries and those tokens. What the app still takes from the brand is unchanged — colours, type, spacing, keys, inputs and the collections layer, through its refresh.py."),
 ("REV 44","26 Sep 2026","The product's frame is re-cut to the free-office build spec (skeleton, 26 Sep 2026). A main bar of six places — Home, Desks with the five desks listed under it, Learn and Freya at the top, the Family Vault and Profile at the foot — open on Home with the lockup and every name, folded to icons everywhere else, names on hover and focus, and opened by hand over the sub menu so the page never jumps. Beside it, the chosen place's sub menu: its pages, names only, a count where a page has one, folding away to leave a path (Desks › Records › Statement) beside the key that reopens it. On a phone the main bar is a sheet from the left and a section's pages become a row of keys across the top; on a tablet both start folded and open over the work. Freya's dock follows the frame and gains, on a phone, the round add key for a section's one primary action; her own page is the prompt alone. The mode key moves to the main bar's foot. The Selected key — the pressed face with no shelf — joins the shared key family for section keys and toggles. Retired: the black top bar, the rail, a desk's tabs and the phone's tab bar. Tokens: --mainbar-open, --mainbar-folded, --mainbar-icon, --submenu-w and --phone-head replace --bar-h and the three --rail-* sizes. The phone header ends in a more key (Lucide ellipsis) that holds a page's own options, such as Edit view."),
 ("REV 43","25 Sep 2026","The product's frame joins the component layer, promoted from the platform: the black top bar with its mode key, the rail of desks (open and folded to icons), a desk's tabs, the icon key, the stand-alone eyebrow, the phone's tab bar, and Freya's dock, panel and thread, drawn after the site's approved chat clip. Scoped under :where(.product) so only a product page (body class=\"product\") wears it. Five frame sizes become tokens (--bar-h, --rail-open, --rail-shut, --rail-icon, --sheet-w) and the easing curve the site and product shared becomes --ease."),
 ("REV 42","25 Sep 2026","Dark mode, opt-in. Six role tokens join the system so a mode can swap them — --bg-raised, --bg-selected, --heading, --text-link, --text-selected, --text-error — each equal on white to the colour it stood in for, so nothing changes in light. The dark set is the brand page's own monochrome ground (#161616 page, #202020 card, #292929 inset) with the text ramp from the same page, the brand green as Primary 48% where it is text, and the tints of primary re-mixed over the dark page. A product opts in with data-mode on <html> (auto, dark or light); the public site sets nothing and never changes."),
 ("REV 41","25 Sep 2026","Approved Figma button sync: compact 32/40/48/56px faces, 2/2/3/4px offsets, Lexend Medium 500, appearance-based family names, and a separate minimum 48px mobile hit area. Input heights remain 48px desktop and 56px mobile. The button section includes labelled state and size matrices."),
 ("REV 40","21 Sep 2026","The mobile pass, measured at 320, 375, 390 and 430. The page\u2019s sideways scroll came from the bare documentation tables \u2014 min-content near 460px \u2014 and on a phone each now scrolls inside its own box, never the page; the shared data table already did. Grids stop insisting on 300px columns (min(100%, 300px)), and the download card\u2019s text column yields. Touch: on a coarse pointer every named control clears the 48px rule without the artwork growing \u2014 choice and switch rows by padding, the filter tag, search clear, theme buttons, brand mark and section-number chip by an invisible halo, the section-rail links by taller padding. The estate bar\u2019s links used to VANISH under 820px; they now stay and scroll inside the bar, and both scrolling rows wear an edge fade that says there is more. Freya steps down to 64px on a phone \u2014 104px covered a third of a 320 screen \u2014 and she and back-to-top tuck to 16px and respect the safe area."),
 ("REV 39","21 Sep 2026","The controls go to work. Every card in \u00a7Controls now leads with TRY IT \u2014 the shared component, live, on a white inset \u2014 above its held drawings, which are labelled STATE REFERENCE: radios that choose one of a group, checkboxes that toggle from their labels, a switch that acts the moment it moves and says so, and the text input that shows its error when left empty and recovers as you type. The slider is CONSOLIDATED into the shared layer \u2014 .slider, a native range wearing the approved drawing (4px track, primary fill, the 22px ring handle), value in figures beside it, fill and figures kept in step by components.js. \u00a7Buttons gains the same: the shared primary, secondary and white keys, working, with demo feedback \u2014 each on its own ground \u2014 while the drawn state row is labelled the reference. Disabled examples stay disabled; nothing is saved anywhere. One departure for design review: the white Try-it insets inside the dark specimen cards."),
 ("REV 38","21 Sep 2026","Three page notes, from Esben. The Gradient section is stamped Experimental \u2014 work in progress, not ratified, nothing ships it. The button size ladder wears a short label \u2014 the long sample was wrapping inside the XL drawing \u2014 and the long label becomes its own stated edge case: the height is the drawing, so a key never wraps; shorten the words, not the type. And every section number is now a chip that carries the section\u2019s id \u2014 click it and #buttons is on the clipboard, ready to point at."),
 ("REV 37","19 Sep 2026","The composition model. The library adopts Atomic Design as its way of FITTING TOGETHER \u2014 atoms, molecules, organisms, templates, pages \u2014 while every Finna name and the page\u2019s own organisation stay exactly as they are: Elements are the atoms, the composed Patterns are molecules, and the larger assemblies are organisms. Every catalogue entry now states its tier, and each pattern card on this page wears it quietly beside its name. Three compositions are named and documented: the COLLECTION organism (the toolbar, a table or record list, the pager and the states, made one working thing by the data-collection attribute), the SCREEN template (.screen \u2014 the page container promoted from the asset-overview lab page, so screens stop re-declaring it), and RECORD DETAIL (a panel opening one record: introduction, label/value pairs, actions \u2014 composed entirely from existing parts, no new drawing). The guide gains \u2018How the parts fit\u2019; lab/asset-overview.html now stands on .screen; the asset overview is the model\u2019s worked example \u2014 a PAGE: the Screen template filled with the Rose household\u2019s data."),
 ("REV 36","19 Sep 2026","The first product batch, built for the household asset overview. Nine additions to the shared layer — the page head, the status label (the site’s chip, promoted), label/value pairs (the site’s record row, as a definition list), the record row, the data table in its scrolling card, the search-and-filter toolbar with removable tags and a live result count, the native select in the input’s clothes, the pager, and the collection states with the loading skeleton. Behaviour gets one maintained home, brand/components.js — Intl money and date formatting where an unknown value is an em dash and never a zero, the search clear, and the collection wiring that binds search, filters, tags, count and pager to one list. A component catalogue joins the source: every shared family’s code, states, dependencies and status, emitted into the style guide and system.json, so a session finds a component before it re-draws one. The working screen is lab/asset-overview.html — a demo, built only from the shared files. And --r-pill’s law widens by two words: the pill labels promoted from the site wear it too."),
 ("REV 35","18 Sep 2026","The hardening pass on the component layer, from the design team\u2019s audit. Boundaries you can see: the unchecked checkbox, radio, input and switch-off boundaries were --border-strong \u2014 #CCCCCC, 1.61:1 on white, under the 3:1 a control\u2019s boundary needs \u2014 and now rest on --text-tertiary (4.74:1), hover on --text-secondary; proposed to the design team with the measurements. Disabled is now disabled everywhere: one rule beats every variant\u2019s hover and press, the label keeps --text-secondary because the guide\u2019s own words say a disabled label is still information (the code had faded it), a disabled-and-checked control keeps a visible mark, and the switch gains the disabled state it never had. The components stand on a bare page: a scoped border-box baseline replaces the brand page\u2019s global reset, and the file now states what to load and in what order \u2014 fonts, tokens, components \u2014 and which theme hooks a dark scope takes. The household example\u2019s controls carry real names and values (cadence, include, notify) and saving stays simulated. The touch floor is stated as a touch rule \u2014 48px on touch screens, size S at 36px on desktop stands. The never-list stops recommending the withdrawn serif. The new documentation labels move onto the type ladder \u2014 nothing below --text-label. And Considering\u2019s two residents are told apart on their own cards: parked, and functional-but-not-standalone."),
 ("REV 34","18 Sep 2026","Two identity rulings, from Rose. The logo has TWO colours \u2014 true black #000000 on the light ground, true white #FFFFFF on the dark \u2014 and nothing else: the dark-green mark renderings on the logo page are re-cut to black, and the colour law now says black, not the text green. And Freya has no eye: her experimental wordmark takes the four rings with the shared centre left OPEN \u2014 the filled core is the company\u2019s mark, not hers. Her state drawings already did this; the wordmark now agrees."),
 ("REV 33","18 Sep 2026","The clarity pass on the v1.5 slice. The revision stamp — header chip, footer, tokens.css, style guide, system.json — is now DERIVED from the newest entry of this history, so they cannot drift apart; the page had gone on saying REV 31 while the history moved to 32. Colour status is printed where the colour is: a swatch parked in Considering says so on its own card in the palette, so Midnight Violet no longer reads as a working secondary colour in one section and as unused in another — the palette stays complete. Controls gains the shared text input at rest, focus, disabled and error — the same .input class the Example panel’s household-name field uses. Each pattern now says when to reach for it and hands over its markup, expandable and copyable. Every component section states its status plainly: shared code in components.css, or a drawn specimen not yet consolidated. And build.py verifies every output was rewritten by the run and names the step that failed when one does."),
 ("REV 32","18 Sep 2026","Brand Guide v1.5, first slice. The shared component layer — brand/components.css — arrives: the estate’s components written once, above the tokens: the key family, the link, the input, the selection controls, and the first composed patterns (section introduction, prose block, text with an action, the form row, the panel, the actions row). Hand-kept beside the generated files; every value in it is a token. Two sections join this page — Patterns, and Example: a working household settings panel built only from the shared classes, keyboard-operable, with real help and error states. Its rules: a switch acts the moment it is flipped, so a setting deferred behind Save and Cancel is a checkbox; the prose link treatment is proposed, not ratified. The Brand Guide v1.5 preview stays at lab/brand-guide-v15.html, and its provisional dark token swap stays preview-only."),
 ("REV 31","06 Sep 2026","A new identity. The F-and-dot frame mark is retired \u2014 Rose, 6 Sep: \u201cwe will not keep the F and the dot.\u201d The mark is now four rings of radius 16.5 at \u00b17 about the middle of a 128 box, wall 1.5, with the shape all four share filled. It is RESPONSIVE: one element, four drawings, chosen by the width the box is given, so the smaller it is asked to be the less it carries \u2014 full, thicker wall, one ring, then the core alone. The core with a hole struck from the same four circles is the fourth element, and it is the app icon and favicon. The name is set in Lexend 600 and nothing else; the logo wordmarks are outlines, so what is on screen is what downloads. The mark turns and draws itself on once every five seconds, then rests. Carried into nav.js, the landing site's bar, footer and hero figure, and a page of its own at logo2/index.html; brand/logo/ is re-cut. Still on the old drawing: Freya."),
 ("REV 30","03 Sep 2026","The button. One button for the estate — the hard key: a face with a slight sheen on a solid offset thrown straight down, no blur, ever. Chosen on Lab bench 06 from three candidates; the two it beat were deleted. Its values are tokens (--key-*), its six variants recolour and never reshape, and its hover animates because the sheen is a fixed overlay rather than a gradient redeclared per state. Applied across the landing page, the pricing cards and this page's own controls. Also this revision: the dark ground is a very dark green rather than grey-black; the Claude files are purple, at the top; section prose and the law boxes are gone; the estate bar is monochrome with the Lab in purple; logos download from their cards; Freya is marked as a placeholder."),
 ("REV 29","02 Sep 2026","Plain language. The print metaphor — canvas, foreground, the board, wells, rules, plates, the line cut, voices, the apparatus — is retired from tokens, roles, file names and prose, at Rose's request: “not a modern lingo for what we are doing.” Now: background / background-dark / background-sunken, text / text-secondary / -tertiary / -disabled, border / border-strong, primary (the brand green, formerly Gran) with hover / pressed / tints, gold and warning as the two accents, chart and wealth-map colours, serif / sans-serif / monospace, one icon set. Values, ratios and rules are unchanged; only the words. Old → new table in the style guide."),
 ("REV 28","02 Sep 2026","The official logo wordmark arrived: Assets/logos/Logo 2027.svg — the frame mark (geometry identical to the live site, rx 128.031) with “Finna” outlined. Its letters are a Figma export (fill + masked outside stroke), which seams at the edges and breaks in mask-less tools, so build/wordmark.py now derives the three inks from it with each letter flattened to one outline via Skia path ops — nothing redrawn. The Inter-outlined approximation from REV 27 is withdrawn; the live-text logo wordmarks on the pages stay as the site sets them."),
 ("REV 27","02 Sep 2026","The wordmark's face: Inter 600, as the live site sets it — Rose's call, knowing it is not the system's own face. Proportions measured from finnafamilyoffice.com (word 0.636× mark, gap 0.318×, -0.03em). Inter 600 latin is vendored into fonts/ for that one word; build/wordmark.py outlines it into Assets/logos/SVG/finna-logo-wordmark-{dark,white,currentcolor}.svg for use where no font is installed. The landing page's wordmark had been set in Source Serif 400 — corrected."),
 ("REV 26","02 Sep 2026","The mark's geometry was checked against the live site and corrected: the outline frame's inset rect takes rx 128.031, not 138.3 — 138.33 is the OUTER radius. Six drawings on the estate were a touch too round; all now match finnafamilyoffice.com exactly. The extracted file is Assets/logos/SVG/finna-mark-live-outline.svg."),
 ("REV 25","02 Sep 2026","The line cut got a set. Every icon below plate size is now pulled from Lucide 1.39 (ISC), vendored file by file into Assets/Icons/lucide/, and re-inked to the brand stroke — 1.75, round caps, currentColor — by generate.py into brand/icons.json. Hand-drawn UI glyphs on the landing page, the brand page and the theme switch were exchanged for roster icons; the twelve plates stay as they were ratified. A name not in ICONS is not a brand icon, the same law as colour."),
 ("REV 24","02 Sep 2026","The mark got its chapter: §3 carried verbatim — the frame mark in its two legal colours, Freya in the working foreground, and the laws. The files now live in brand/logo/. A Gran version of the company mark had been exported by mistake and was withdrawn: the mark never takes the spot colour."),
 ("REV 23","02 Sep 2026","The system page was rebuilt as something you can browse rather than read: twelve sections, live specimens, computed ratios, and a Claude skill generated from the same source. Card radius moved to 14px and the shape tokens were reopened — a founder call, overriding the earlier flat-as-print reading."),
 ("REV 22","02 Sep 2026","Typography self-hosted. All three voices moved into the repo as variable woff2, Source Serif keeping its optical-size axis. Google Fonts is no longer called."),
 ("REV 21","02 Sep 2026","#EBD3A0 retired from the landing page. It was never in the palette."),
 ("REV 20","30 Aug 2026","The Worked Example ratified, Blocks 1–6. Six laws, five figure laws, the plate ruling, the data inks."),
]

# ── the elevation stack, demonstrated by nesting rather than described ─────────
# The dark ground is a very dark GREEN, not a grey-black (Rose, 3 Sep 2026). The whole stack
# moved together, so a card still lifts off the page and an inset still goes lighter than its
# card. Measured on the new page ground: white 17.7:1, secondary text 7.2:1, accent 8.1:1.
ELEVATION = [
 ("--pg",     "#0A1C14", "#FFFFFF", "the page"),
 ("--card",   "#0F2A20", "#FFFFFF", "panels & cards"),
 ("--card-2", "#16362A", "#F2F6F5", "insets & hovers"),
 ("--ctl",    "#1E4534", "#E5EDEA", "controls & fields"),
]

# TWO_JOBS was retired on 10 Sep 2026 (Rose): the panel it fed is gone from §02.
# Where the green can write is stated on the --primary-24 swatch and in the style guide.


# ── THE STAMP IS DERIVED (REV 33) ──────────────────────────────────────────────
# rev and date come from the NEWEST entry of REVISIONS, so the header chip, the footer,
# tokens.css, the style guide and system.json can never disagree with the history panel.
# (They did: the hand-kept number sat at 31 while the history moved to 32.) To cut a
# revision, add the entry at the top of REVISIONS — never touch rev/date by hand.
META["rev"]  = int(REVISIONS[0][0].split()[1])
META["date"] = REVISIONS[0][1].upper()

# ── THE COMPONENT CATALOGUE (REV 36) ─────────────────────────────────────────────────────
# One entry per shared component family: what it is, where its code lives, what it needs,
# and how settled it is. Emitted into the style guide and system.json so any session (or
# Claude) can FIND a component before re-drawing one. Statuses: shared = take it and build;
# proposed = shared code awaiting design sign-off; specimen = a drawing on the brand page,
# not yet consolidated. The RECIPE: link tokens.css, then components.css, then components.js
# (defer); copy the canonical markup from the brand page’s Markup drawers; never re-draw a
# component that has an entry here.
# Exceptions to the shared component catalogue, also exported for AI consumers.
USAGE_STATUS = [
    ("At Home website", "Prototype", "Use website.css inside .sg for At Home foundations, navigation, footer, layouts, components, visual identity and Freya. See #identity for website artwork and #components for interactions. Use website.js for behaviour. Compare with brand/prototype.html. Other rules below apply to the existing app."),
    ("At Home page templates", "Prototype", "Start at #templates. Match the complete page to the original at the same width. Use the guide components for implementation. Preview actions and sample records stay in the guide."),
    ("At Home forms", "4.0 extension", "Use #forms with #buttons for fields, choices, validation and action states. The prototype contains no forms. Keep the demo script out of production."),
    ("Primary Gradient (--wash-hero)", "Approved", "Use on existing product screens only."),
    ("Boreal, Snowmelt and Fjord gradients", "Beta", "Examples for review only. Use the approved Primary Gradient for a hero."),
    ("At Home Freya", "Prototype", "Use the Sea Glass portrait and scripted Q&A at #freya. The sample household is illustrative."),
    ("App Freya states", "Alpha", "The existing app logo is pending. Confirm before implementation. Keep the website portrait separate."),
    ("App Freya UI effects", "Reference only", "Keep these effects specific to her bar. They are outside the shared token set."),
    ("Inline prose links (.prose a)", "Proposed", "Use the shared .link for standalone links. Ask before adopting the inline treatment."),
    ("New Lucide placements", "On hold", "Existing placements may stay. The icon list is a reference for maintenance."),
]

INFO_TIP_RULES = [
    ("Hover", "Show beside the mouse pointer and follow it without lag. Flip or clamp at the viewport edge. Keep open while the pointer is over the icon or tip."),
    ("Keyboard focus", "Show beside the button on Tab focus. Keep focus on the button. Escape dismisses it; Tab away closes it. Enter or Space toggles a pinned tip."),
    ("Tap or click", "Pin beside the button. Dismiss on the next tap or click on the button, outside press, Escape, scrolling, or if focus leaves the button."),
    ("Appearance", "Use black with white text in light mode and Midnight Violet with white text in dark mode. Use a solid heading-colour circle with the i cut out: 16px in text and 20px in a heading. Use a minimum 48px touch target (var(--key-touch-target)) without enlarging the glyph."),
    ("Implementation", "Use a named button with aria-describedby and a non-interactive role=tooltip. Keep the text short and use a disclosure for content with links or actions. Fade opacity only, and use the system cursor and no animation with reduced motion."),
]

COMPONENTS = [
 dict(name="Key", tier="atom", kind="element", css=".key · .key-secondary · .key-white · .key-bullion · .key-quiet · .key-destructive · .key-full · .key-icon-only · .key-s/-l/-xl · .key[aria-pressed=true] / [aria-current=page] (selected)",
      src="brand-v4/components.css", js=None, status="shared \u00b7 in Figma",
      states="rest · hover · pressed · focus · selected (REV 44) · disabled (wins over every variant)",
      deps="tokens.css", note="The one button. Other shelf variants are specimens — consolidate before use. .key-bullion (27 Sep 2026) is the attention key: Champagne face, a darkened Bullion shelf (Bullion with a quarter black, 29 Sep 2026: a coloured key's shelf is its colour darkened), black words — for the one action on a thing that needs you. The secondary's outline is a real border, so its corners stay clean against the shelf. REV 56 builds the four variants that were words only — quiet, destructive, full width and icon only; pending is still unbuilt."),
 dict(name="Tip", tier="atom", kind="element", css=".info-tip-trigger · .info-tip-panel[role=tooltip]",
      src="brand-v4/components.css", js="brand-v4/components.js", status="shared · working guide example",
      states="hidden · follows the mouse on hover · anchored to the control on focus · pinned by tap, click, Enter or Space",
      deps="tokens.css",
      note=" ".join(f"{label}. {rule}" for label, rule in INFO_TIP_RULES)),
 dict(name="Info mark", tier="atom", kind="element", css=".info-tip-trigger · .info-tip-inline",
      src="brand-v4/components.css", js="brand-v4/components.js", status="shared · working guide example",
      states="rest · hover · keyboard focus · pinned",
      deps="tokens.css, Tip",
      note="Place the icon after punctuation that touches the term. The icon is a solid circle in the heading colour with the i cut out, sized at 16px in text and 20px in headings. On fine-pointer hover the arrow grows 1.5×; retain the system cursor when reduced motion is enabled."),
 dict(name="Card icon", tier="atom", kind="element", css=".hl-k .ic (a tile) \u00b7 .br-k .ic (Freya\u2019s summary box) \u00b7 .hm-dh .ic-section (a desk card)",
      src="brand-v4/components.css (REV 54) \u00b7 --card-icon and --list-mark in tokens.css", js=None, status="shared (REV 54) \u00b7 in Figma",
      states="one", deps="tokens.css, the icon sets",
      note="A CARD\u2019S OWN ICON (REV 51). In the card\u2019s top-right corner, in the heading colour \u2014 never green. A line icon at 24px, the size it is drawn at, so its lines land on whole pixels; a desk plate at 32px. Never smaller: below that they blur."),
 dict(name="Count badge", tier="atom", kind="element", css=".sm-count", src="the platform: frame.css", js=None, status="rule \u00b7 in Figma",
      states="one digit (a 24px circle) \u00b7 more (a 24px pill)", deps="tokens.css",
      note="A COUNT ON A PAGE\u2019S NAME (29 Sep 2026): what the page will say \u2014 Drift \u00b7 1. A circle in the primary with a number in its foreground (black with white in the base, Boreal Green inside a desk), 24px, wider only when the number needs it; label size, label weight, tabular figures. An exception to the black-and-white menus, like Freya\u2019s Fiery dot: a count is news."),
 dict(name="Link", tier="atom", kind="element", css=".link (standalone) · .prose a (proposed)",
      src="brand-v4/components.css", js=None, status="shared / prose form proposed \u00b7 in Figma",
      states="rest · hover · focus", deps="tokens.css", note="The site’s rule, verbatim."),
 dict(name="Text input", tier="atom", kind="element", css=".input · textarea.input",
      src="brand-v4/components.css", js=None, status="shared \u00b7 in Figma",
      states="rest · hover · focus · invalid · disabled", deps="tokens.css",
      note="Pairs with the key ladder. Boundary colour proposed at --text-tertiary (REV 35)."),
 dict(name="Selection controls", tier="atom", kind="element", css=".choice (checkbox/radio) · .switch",
      src="brand-v4/components.css", js=None, status="shared \u00b7 in Figma",
      states="rest · chosen · focus · disabled · disabled+chosen", deps="tokens.css",
      note="A switch acts the moment it is flipped; a deferred setting is a checkbox."),
 dict(name="Select", tier="atom", kind="element", css="select.input", src="brand-v4/components.css", js=None,
      status="shared (REV 36) \u00b7 in Figma", states="rest · hover · focus · disabled", deps="tokens.css",
      note="Native select wearing the input’s clothes — for short fixed lists. A searchable combobox is NOT built yet."),
 dict(name="Slider", tier="atom", kind="element", css=".slider \u00b7 .slider-row (label + range + output)",
      src="brand-v4/components.css", js="brand-v4/components.js (fill + output follow the value)",
      status="shared (REV 39) \u2014 consolidated from the \u00a7Controls drawing \u00b7 in Figma",
      states="rest \u00b7 drag \u00b7 keyboard (native arrows) \u00b7 focus \u00b7 disabled",
      deps="tokens.css \u00b7 components.js",
      note="A number chosen by feel; the value always shows in figures beside it."),
 dict(name="Status label", tier="atom", kind="element", css=".status-label .ok/.attention/.neutral/.notify (REV 58: the calm chip in the box for you)",
      src="brand-v4/components.css", js=None, status="shared (REV 36) — promoted from the site’s .chip \u00b7 in Figma",
      states="ok · attention · neutral", deps="tokens.css",
      note="Text carries the meaning. Approved pairs only; never a financial figure in a label. Attention is Champagne with black words (27 Sep 2026), no longer Fiery."),
 dict(name="Section introduction", tier="molecule", kind="pattern", css=".intro (.eyebrow/.title/.lead)",
      src="brand-v4/components.css", js=None, status="shared \u00b7 in Figma", states="—", deps="tokens.css",
      note="One per opening; a long page may give each major section its own."),
 dict(name="Prose", tier="molecule", kind="pattern", css=".prose", src="brand-v4/components.css", js=None,
      status="shared \u00b7 in Figma", states="—", deps="tokens.css", note="Reading text at a measured width."),
 dict(name="Text with an action", tier="molecule", kind="pattern", css=".cta", src="brand-v4/components.css",
      js=None, status="shared \u00b7 in Figma", states="—", deps="tokens.css", note="One fact, one action."),
 dict(name="Form row", tier="molecule", kind="pattern", css=".form-row (.label/.help/.error) · fieldset form",
      src="brand-v4/components.css", js=None, status="shared \u00b7 in Figma",
      states="rest · data-invalid", deps="tokens.css", note="The error replaces the help."),
 dict(name="Panel", tier="molecule", kind="pattern", css=".panel · .panel-body", src="brand-v4/components.css",
      js=None, status="shared \u00b7 in Figma", states="—", deps="tokens.css", note="A card of rows."),
 dict(name="Actions row", tier="molecule", kind="pattern", css=".actions", src="brand-v4/components.css", js=None,
      status="shared \u00b7 in Figma", states="—", deps="tokens.css", note="Primary on the right; a phone stacks it, primary first."),
 dict(name="Page head", tier="organism", kind="pattern", css=".page-head · .page-head-actions",
      src="brand-v4/components.css", js=None, status="shared (REV 36) \u00b7 in Figma", states="—",
      deps="tokens.css · composes .intro and .key", note="The intro pattern with the page’s actions beside it."),
 dict(name="Label/value pairs", tier="molecule", kind="pattern", css="dl.pairs (.num/.pair-note/.unknown)",
      src="brand-v4/components.css", js="brand-v4/components.js (data-amount / data-date formatting)",
      status="shared (REV 36) — the site’s .rec drawing \u00b7 in Figma", states="value · unknown",
      deps="tokens.css", note="Unknown is an em dash, never a zero. .pair-note carries source / updated-at. On a phone a long value drops under its label; a figure row stays side by side (REV 53)."),
 dict(name="Record row", tier="molecule", kind="pattern", css=".record (-title/-sub/-meta) · .is-selected · .is-unavailable",
      src="brand-v4/components.css", js="brand-v4/components.js (formatting)", status="shared (REV 36) \u00b7 in Figma",
      states="rest · hover(link) · focus · selected · unavailable", deps="tokens.css",
      note="Long titles ellipsise on wider screens and wrap on a phone, where a wide trailing cell drops under the words (REV 53); the trailing cell holds the amount or the action."),
 dict(name="Data table", tier="organism", kind="pattern", css=".data-table (.num/.cell-sub)",
      src="brand-v4/components.css", js="brand-v4/components.js (collection wiring optional)",
      status="shared (REV 36) \u00b7 in Figma", states="populated · loading · empty · no-results · error",
      deps="tokens.css · wrapper takes tabindex=0 + aria-label for keyboard scroll",
      note="Semantic table in a scrolling card; numbers right and tabular; sorting is NOT built yet."),
 dict(name="Toolbar", tier="organism", kind="pattern",
      css=".toolbar · .search/.search-clear · select.input · .filter-tags/.filter-tag · .result-count",
      src="brand-v4/components.css", js="brand-v4/components.js ([data-collection] wiring)",
      status="shared (REV 36) \u00b7 in Figma", states="empty · filled search · active filters (tags)",
      deps="tokens.css · components.js", note="Results update as controls change; the count is aria-live."),
 dict(name="Pager", tier="molecule", kind="pattern", css=".pager · .pager-range",
      src="brand-v4/components.css", js="brand-v4/components.js ([data-pager])",
      status="shared (REV 36) \u00b7 in Figma", states="mid · first (prev disabled) · last (next disabled) · hidden when one page",
      deps="tokens.css · composes .key-s .key-secondary", note="Bound to the collection; the range is announced."),
 dict(name="Collection states", tier="molecule", kind="pattern", css=".collection-state · .skeleton",
      src="brand-v4/components.css", js=None, status="shared (REV 36) \u00b7 in Figma",
      states="loading (skeleton, aria-busy) · first-use empty · no-results · error+retry · unavailable",
      deps="tokens.css", note="Replaces the rows, never the card or the toolbar. Shimmer rests under reduced motion. The state tells no lies: empty counts zero, loading/failure state no total, and the pager is gone in all three."),
 dict(name="Collection", tier="organism", kind="composition",
      css="[data-collection] — no class of its own; it IS the toolbar + a data table or record list + the pager + the states",
      src="brand-v4/components.js", js="brand-v4/components.js ([data-collection] with data-page-size, data-noun)",
      status="shared (REV 36) — named as the organism in REV 37 \u00b7 in Figma",
      states="live · filtered · no-results · paged at either limit",
      deps="Toolbar · Data table or Record row list · Pager · Collection states",
      note="One attribute turns the parts into one working list. The live Assets example in the guide demonstrates this organism."),
 dict(name="Screen", tier="template", kind="composition", css=".screen",
      src="brand-v4/components.css", js=None, status="shared (REV 37) — promoted from the lab page's container \u00b7 drawn in Figma\u2019s templates",
      states="—", deps="tokens.css",
      note="The page container: measured width, the estate gutter, stacked flow. A list screen is .screen > Page head > Collection; a settings screen is .screen > Panel."),
 dict(name="Record detail", tier="organism", kind="composition",
      css="composition only — .panel > .intro + dl.pairs + .actions",
      src="brand-v4/components.css", js="brand-v4/components.js (formatting)",
      status="shared (REV 37) — composed entirely from existing parts, no new drawing \u00b7 in Figma",
      states="value · unknown", deps="Panel · Section introduction · Label/value pairs · Actions row",
      note="One record opened up: its name, its label/value pairs with source notes, and the actions that close it."),
 dict(name="Scene", tier="organism", kind="pattern", css=".scene (.scene-records/-policy/-investment/-protection/-succession: one desk colour) \u00b7 .sc-words .eyebrow/.sc-answer/.sc-sub \u00b7 .scene.on-wash",
      src="brand-v4/components.css (REV 54) \u2014 promoted from the app at handover", js=None, status="shared (REV 54) \u00b7 in Figma",
      states="one desk colour for every desk \u2014 Boreal Green 7% into the raised background with a Desk green 24% edge \u00b7 Learn's green ground on Learn \u00b7 on the wash (the very top of a page) \u00b7 light and dark", deps="tokens.css \u00b7 Fact tiles \u00b7 Status label",
      note="A page\u2019s opener: the one desk colour, an eyebrow in the desk's words, the page\u2019s answer in a few plain words, a line under it, up to three fact tiles and one picture, before the rows and tables. On the wash only at the very top of a page."),
 dict(name="Fact tiles", tier="molecule", kind="pattern", css=".sc-facts.hl > li (.hl-k/.hl-kt/.hl-v/.hl-l) \u00b7 li.att",
      src="brand-v4/components.css (REV 54)", js=None, status="shared (REV 54) \u00b7 in Figma",
      states="rest \u00b7 needs you (Champagne, a Bullion hairline, its status label)", deps="tokens.css \u00b7 Card icon \u00b7 Status label",
      note="The value large, what it is small, the name and a card icon on top. Never narrower than 200px; one to a row on a phone. At most one tile needs you."),
 dict(name="Freya\u2019s summary", tier="organism", kind="pattern", css=".scene.brief.on-tint \u00b7 .br-head/.br-who/.br-when/.br-ask \u00b7 .br-boxes > .br-box (.br-k/.br-v/.br-l/.br-act) \u00b7 .br-keys",
      src="brand-v4/components.css (REV 54)", js=None, status="shared (REV 54) \u00b7 in Figma",
      states="up to four boxes in order: For you (the bell and Freya\u2019s dot, REV 58) \u00b7 Noticed \u00b7 Coming up \u00b7 Opens next \u00b7 on the wash \u00b7 phone (one box a row, no Ask key)",
      deps="Scene \u00b7 Key \u00b7 Status label \u00b7 Card icon",
      note="A place opens on Freya\u2019s summary: the name \u201cFreya \u00b7 your AI chief of staff\u201d, the place and the day, the answer in a sentence, then the boxes, one of each kind, a figure, a line and one key each. One bullion key on a page."),
 dict(name="Desk card", tier="molecule", kind="pattern", css=".hm-grid > a.hm-desk (.hm-dh/.hm-st/.hm-v/.hm-l/.hm-vis/.hm-cap) \u00b7 .hm-bar/.hm-mix/.hm-band/.hm-year/.hm-will/.hm-path \u00b7 .hm-learn",
      src="brand-v4/components.css (REV 54)", js=None, status="shared (REV 54) \u00b7 in Figma",
      states="rest \u00b7 hover (a hairline) \u00b7 focus \u00b7 light and dark", deps="tokens.css \u00b7 Status label \u00b7 Card icon (the plate at 32)",
      note="One card a desk on an overview: its name and plate, a status label, one figure, one line and one small picture on the same 6px line. The whole card opens the desk. Three to a row on a desktop, one on a phone. Every card, Learn\u2019s too, is the one desk colour (REV 59)."),
 dict(name="Note", tier="atom", kind="element", css=".note", src="brand-v4/components.css (REV 54)", js=None, status="shared (REV 54) \u00b7 in Figma",
      states="one", deps="tokens.css", note="An aside in a hairline card."),
 dict(name="Boundary", tier="molecule", kind="pattern", css=".boundary (h3 + ul) \u00b7 .draft-tag", src="brand-v4/components.css (REV 54)", js=None, status="shared (REV 54) \u00b7 in Figma",
      states="drafted (with the tag) \u00b7 final", deps="tokens.css", note="What Finna does not do, on Mint Cream; a draft tag until counsel writes the words. On a phone the tag takes its own line."),
 dict(name="Coming next", tier="molecule", kind="pattern", css=".next-list > .next-item", src="brand-v4/components.css (REV 54)", js=None, status="shared (REV 54) \u00b7 in Figma",
      states="one", deps="tokens.css", note="Something promised, not built: a dashed card. Never a key on it."),
 dict(name="Detail sheet", tier="organism", kind="pattern", css=".scrim(.on) + .sheet(.on) (.sheet-head/.sheet-body)", src="brand-v4/components.css (REV 54)", js="the host page (open, close, focus)",
      status="shared (REV 54) \u00b7 in Figma", states="closed \u00b7 open \u00b7 phone (the full width)", deps="tokens.css \u00b7 Section introduction \u00b7 Label/value pairs \u00b7 Actions row",
      note="A record\u2019s detail or form, over the work from the right on a scrim, without leaving the page. --sheet-w wide; the full width on a phone; the body scrolls."),
]

