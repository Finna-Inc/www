"""Run python brand-v4/build_ai.py after changing the guide. Use --check for a read-only check.
The latest entry in source.py sets the revision. Rebuild before pushing www.
"""
from pathlib import Path
import argparse
import base64
import hashlib
import html
import io
import json
import re
import runpy
import zipfile

HERE = Path(__file__).resolve().parent
PREVIOUS = '../../brand-system/brand/index.html'
LIVE_V3 = 'https://finnafamilyoffice.com/brand-system/brand/index.html'


def build(root):
    folder = root / 'brand-v4'
    source = runpy.run_path(str(folder / 'source.py'))
    meta = source['META']
    version, rev, date = meta['version'], meta['rev'], meta['date']
    version_info = dict(version=version, revision=rev)
    label = f'Version {version} · REV {rev}'
    out = {}

    def text(name):
        return (root / name).read_text(encoding='utf-8')

    def emit(name, value):
        out[name] = value.encode('utf-8') if isinstance(value, str) else value

    def dump(data, indent=2):
        return json.dumps(data, ensure_ascii=False, indent=indent)

    def replace(pattern, value, body):
        result, count = re.subn(pattern, lambda _: value, body)
        if count != 1:
            raise ValueError(f'Expected one revision field matching {pattern}, found {count}')
        return result

    # Update the existing guide and the offline copies embedded in the visual page.
    emit('brand-v4/version.json', dump(version_info, None) + '\n')
    guide = replace(r'Rev \d+ · \d+ [A-Z]+ \d{4}', f'Rev {rev} · {date}', text('brand-v4/FINNA-STYLE-GUIDE.md'))
    tokens = replace(r'rev \d+ · \d+ [A-Z]+ \d{4}', f'rev {rev} · {date}', text('brand-v4/tokens.css'))
    emit('brand-v4/FINNA-STYLE-GUIDE.md', guide)
    emit('brand-v4/tokens.css', tokens)
    prefix, data = text('brand-v4/system-data.js').split('window.FINNA_SOURCE = ', 1)
    payload = json.loads(data.strip().removesuffix(';'))
    system = payload['system']
    system['meta'] = meta
    system['revisions'] = [dict(rev=r, date=d, note=n) for r, d, n in source['REVISIONS']]
    system['implementationStatus'] = [dict(pattern=p, status=s, guidance=g) for p,s,g in source['USAGE_STATUS']]
    system['infoTips'] = dict(source['INFO_TIP_RULES'])
    templates = runpy.run_path(str(folder / 'build_templates.py'))
    pages, options = templates['build_templates'](root, tokens, rev, emit)
    system['website'] = {
        'templates': {
            'example': '../brand/index.html#templates',
            'scope': 'At Home website only. Full pages, scripted examples and simulated external links.',
            'menuMaxWidthPx': 920, 'stackMaxWidthPx': 760,
            'previewOnly': ['template-page.css', 'template-page.js', 'template-viewer.js'],
            'pages': pages,
        },
        'scope': 'At Home website only. Overrides app defaults for colours, type, spacing, actions, navigation, header, footer, layouts, components, visual identity, Freya and page templates.',
        'selector': '.sg', 'theme': 'light', 'example': '../brand/index.html#foundations',
        'css': text('brand-v4/website.css'),
        'navigation': '../brand-v4/website.js', 'preview': '../brand/at-home.html',
        'guidance': guide.split('## At Home website foundations', 1)[1].split('## Implementation status', 1)[0].strip(),
        'prototype': '../brand/prototype.html', 'layouts': '../brand/index.html#layouts',
        'components': '../brand/index.html#components',
        'forms': {
            'example': '../brand/index.html#forms', 'actions': '../brand/index.html#buttons',
            'status': '4.0 extension', 'scope': 'At Home website only',
            'demoOnly': ['forms-demo.js', 'data-demo-state', 'sample waitlist'],
            'selector': '.sg .sg-form', 'field': '.sg-field .sg-control',
            'minHeightPx': {'desktop': 52, 'mobile': 48}, 'stackMaxWidthPx': 760,
            'fieldStates': ['empty', 'hover', 'pressed', 'focus', 'filled', 'autofill', 'valid', 'invalid', 'read-only', 'disabled'],
            'selectionStates': ['checked', 'unchecked', 'indeterminate', 'selected', 'unavailable'],
            'actionStates': ['rest', 'hover', 'pressed', 'focus-visible', 'disabled', 'loading'],
            'submission': ['validate', 'first invalid focus', 'single pending request', 'retain entries on failure', 'retry', 'confirmed success', 'reset']
        },
        'freya': {
            'example': '../brand/index.html#freya', 'prototype': '../brand/prototype.html#/freya',
            'portrait': '../Assets/freya-sea-glass.webp', 'filmThumbnail': '../Assets/freya-small.webp',
            'variant': 'Sea Glass', 'scope': 'At Home website only', 'scripted': True,
            'initialQuestion': 1, 'maxOpenQuestions': 1, 'independentSource': True,
            'gesture': {'on': 'question open', 'durationMs': 1440, 'repeat': False, 'reducedMotion': 'static'},
            'stackMaxWidthPx': 760, 'compactRecordMaxWidthPx': 390
        },
        'identity': json.loads(text('brand-v4/website-identity.json')),
        'behaviour': '../brand-v4/website.js',
        'wordmark': '../Assets/at-home-wordmark.svg',
    }
    payload.update(styleGuide=guide, tokensCss=tokens)
    emit('brand-v4/system-data.js', prefix + 'window.FINNA_SOURCE = ' + dump(payload, 1) + ';\n')

    page = text('brand/index.html')
    picker = '<select id="pt-page" aria-label="Page template">'
    page = replace(re.escape(picker) + r'[\s\S]*?</select>', picker + options + '</select>', page)
    # Inline the original portrait for canvas pixel access when opening the HTML via file://.
    portrait = base64.b64encode((root / 'Assets/freya-sea-glass.webp').read_bytes()).decode('ascii')
    page, portraits = re.subn(r'(<img class="sg-character"[^>]*?src=")[^"]*"',
                               lambda m: m[1] + 'data:image/webp;base64,' + portrait + '"', page)
    if portraits != 2:
        raise ValueError('Expected Freya on the homepage and the dedicated page')
    page = replace(r'data-brand-version="[^"]+" data-brand-revision="\d+"',
                   f'data-brand-version="{version}" data-brand-revision="{rev}"', page)
    page = replace(r'Version [\d.]+ · Revision \d+ · \d+ [A-Z]+ \d{4}',
                   f'Version {version} · Revision {rev} · {date}', page)
    page = replace(r'(?<=id="ai-version">)[^<]+', label, page)
    page = replace(r'(?<=id="ai-edition">)[^<]+', date, page)
    hashes = {}
    for name in ('tokens.css', 'system-data.js', 'website.css', 'website.js', 'forms-demo.js', 'template-viewer.js', 'components.css', 'components.js'):
        path = 'brand-v4/' + name
        content = out[path] if path in out else text(path).encode('utf-8')
        digest = hashlib.sha256(content).hexdigest()[:12]
        hashes[name] = digest
        page = re.sub(re.escape('../' + path) + r'\?v=[0-9a-f]+', '../' + path + '?v=' + digest, page)
    emit('brand/index.html', page)

    # Reuse the guide specimen exactly. The standalone preview has no guide chrome.
    sample = page.split('<!-- At Home preview starts -->', 1)[1].split('<!-- At Home preview ends -->', 1)[0].strip()
    if sample.count('class="sg-header"') != 1 or sample.count('class="sg-footer"') != 1:
        raise ValueError('Missing At Home header or footer')
    # Give the standalone page its own main landmark, skip target and level-one title.
    sample = sample.replace('<header class="sg-header">',
                            '<a class="sg-skip" href="#site-content">Skip to content</a>\n  <header class="sg-header">')
    sample = sample.replace('</header>', '</header>\n  <main id="site-content" tabindex="-1">')
    sample = sample.replace('<footer class="sg-footer"', '</main>\n  <footer class="sg-footer"')
    sample = re.sub(r'<h3 class="sg-h1">(.+?)</h3>', r'<h1 class="sg-h1">\1</h1>', sample, count=1)
    emit('brand/at-home.html', f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>At Home · Finna {version} preview · REV {rev}</title>
<link rel="icon" href="../Assets/at-home-favicon.svg">
<link rel="stylesheet" href="../chrome/fonts.css">
<link rel="stylesheet" href="../brand-v4/tokens.css?v={hashes['tokens.css']}">
<link rel="stylesheet" href="../brand-v4/website.css?v={hashes['website.css']}">
<style>body{{margin:0}}</style>
<script src="../brand-v4/website.js?v={hashes['website.js']}" defer></script>
</head>
<body>
{sample}
</body>
</html>
""")

    # Export active rules only. Historical notes can contradict the current guide.
    prompt = html.unescape(page.split('class="ai-prompt" spellcheck="false">', 1)[1].split('</textarea>', 1)[0])
    resources = {
        'version': 'brand-v4/version.json', 'guide': 'brand-v4/FINNA-STYLE-GUIDE.md',
        'prototype': 'brand/prototype.html', 'layouts': 'brand/index.html#layouts',
        'websiteTemplates': 'brand/index.html#templates',
        'websiteForms': 'brand/index.html#forms', 'websiteActions': 'brand/index.html#buttons',
        'websiteFreya': 'brand/index.html#freya', 'freyaPortrait': 'Assets/freya-sea-glass.webp',
        'websiteIdentity': 'brand/index.html#identity',
        'websiteArtwork': 'brand-v4/website-identity.json',
        'websiteComponents': 'brand/index.html#components',
        'websitePreview': 'brand/at-home.html', 'navigation': 'brand-v4/website.js',
        'website': 'brand-v4/website.css', 'visualGuide': 'brand/index.html', 'example': 'brand/index.html#example',
        'tokens': 'brand-v4/tokens.css', 'components': 'brand-v4/components.css',
        'behaviour': 'brand-v4/components.js', 'icons': 'brand-v4/icons.json',
        'fonts': 'chrome/fonts.css'
    }
    parts = re.split(r'^## (.+)$', guide, flags=re.MULTILINE)
    rules = {
        **version_info, 'date': date, 'links': {k: '../' + p for k,p in resources.items()},
        'projectInstructions': prompt,
        'implementationStatus': system['implementationStatus'],
        'usage': 'Implementation status takes priority over examples. Use tokens.css with website.css for At Home. Other designSystem defaults are for the existing app.',
        'guideSections': {k: body.strip() for k,body in zip(parts[1::2], parts[2::2])},
        'designSystem': {k:v for k,v in system.items() if k not in ('revisions','implementationStatus','meta')},
        'tokensCss': tokens
    }
    emit('brand-v4/brand-system.json', dump(rules) + '\n')

    # Only public brand assets. No repository files, 2.0 archive or nested ZIP.
    offline = page.replace(PREVIOUS, LIVE_V3)
    files = {**out, 'brand/index.html': offline.encode('utf-8')}
    files['brand-v4/FINNA-STYLE-GUIDE.md'] = guide.replace(PREVIOUS, LIVE_V3).encode('utf-8')
    for name in ('brand/prototype.html', 'brand-v4/website-identity.json',
                 'Assets/at-home-favicon.svg',
                 'Assets/at-home-album.webp',
                 'Assets/at-home-christian-lindekilde.jpg',
                 'Assets/at-home-tanushree-mukherjee.jpg',
                 'Assets/at-home-krishna-pinnamaneni.jpg',
                 'Assets/at-home-kitchen.webp',
                 'Assets/at-home-welcome.jpg',
                 'Assets/at-home-welcome.mp4',
                 'Assets/at-home-keys.webp',
                 'Assets/at-home-dusk.webp',
                 'Assets/at-home-film-1.jpg',
                 'Assets/at-home-film-2.jpg',
                 'Assets/at-home-film-3.jpg',
                 'brand-v4/website.js', 'brand-v4/forms-demo.js', 'brand-v4/template-viewer.js', 'Assets/at-home-wordmark.svg',
                 'brand-v4/website.css', 'Assets/at-home-wide.webp', 'Assets/at-home-mobile.webp',
                 'Assets/freya-sea-glass.webp', 'Assets/freya-small.webp', 'Assets/holiday-bells.wav', 'apple-touch-icon.png', 'brand-v4/favicon.svg', 'brand-v4/icons.json',
                 'brand-v4/components.css', 'brand-v4/components.js', 'brand-v4/source.py',
                 'chrome/fonts.css', 'chrome/theme.js', 'chrome/nav.css', 'chrome/nav.js',
                 'vendor/lenis.css', 'vendor/lenis.min.js', 'vendor/smooth-scroll.js', 'vendor/cipher.js',
                 'fonts/lexend-latin-wght-normal.woff2', 'fonts/lexend-latin-ext-wght-normal.woff2',
                 'fonts/LEXEND-LICENSE.txt'):
        files[name] = (root / name).read_bytes()
    for icon in (root / 'Assets/Icons/lucide').glob('*'):
        if icon.suffix in ('.svg', '.txt', '.md') or icon.name == 'LICENSE':
            files[icon.relative_to(root).as_posix()] = icon.read_bytes()
    files['START-HERE.txt'] = (
        f'Finna Brand System · {label} · {date}\n\n'
        'Open brand/index.html in your browser. The guide works offline.\n'
        'Give your AI brand-v4/brand-system.json and brand-v4/FINNA-STYLE-GUIDE.md.\n'
        'For complete At Home pages start at brand/index.html#templates or brand/templates/index.html. Compare with brand/prototype.html. See brand/index.html#forms, brand/index.html#layouts, brand/index.html#components, brand/index.html#identity, brand/index.html#freya and the header and footer preview in brand/at-home.html. Use chrome/fonts.css and brand-v4/tokens.css, website.css and website.js.\n'
        'For existing product work use brand-v4/tokens.css, components.css and components.js.\n'
        'Use the local files together. The link to version 3.0 needs internet access.\n\n'
        'Project instructions\n\n' + prompt + '\n'
    ).encode('utf-8')
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w') as package:
        for name, content in sorted(files.items()):
            package.writestr(zipfile.ZipInfo(name), content, compress_type=zipfile.ZIP_DEFLATED)
    emit('brand-v4/finna-ai.zip', buffer.getvalue())
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    outputs = build(HERE.parent)
    for name, content in outputs.items():
        path = HERE.parent / name
        if not path.exists() or path.read_bytes() != content:
            if args.check:
                raise SystemExit('Rebuild needed for ' + name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
            print('Updated', name)
