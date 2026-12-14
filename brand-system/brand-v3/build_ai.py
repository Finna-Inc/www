"""Run python brand-v3/build_ai.py after changing the guide. Use --check for a read-only check.
The latest entry in source.py sets the revision. Rebuild before pushing www.
"""
from pathlib import Path
import argparse
import hashlib
import html
import io
import json
import re
import runpy
import zipfile

HERE = Path(__file__).resolve().parent
BASE = 'https://finnafamilyoffice.com/brand-system/'


def build(root):
    folder = root / 'brand-v3'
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
    emit('brand-v3/version.json', dump(version_info, None) + '\n')
    guide = replace(r'Rev \d+ · \d+ [A-Z]+ \d{4}', f'Rev {rev} · {date}', text('brand-v3/FINNA-STYLE-GUIDE.md'))
    tokens = replace(r'rev \d+ · \d+ [A-Z]+ \d{4}', f'rev {rev} · {date}', text('brand-v3/tokens.css'))
    emit('brand-v3/FINNA-STYLE-GUIDE.md', guide)
    emit('brand-v3/tokens.css', tokens)
    prefix, data = text('brand-v3/system-data.js').split('window.FINNA_SOURCE = ', 1)
    payload = json.loads(data.strip().removesuffix(';'))
    system = payload['system']
    system['meta'] = meta
    system['revisions'] = [dict(rev=r, date=d, note=n) for r, d, n in source['REVISIONS']]
    system['implementationStatus'] = [dict(pattern=p, status=s, guidance=g) for p,s,g in source['USAGE_STATUS']]
    system['infoTips'] = dict(source['INFO_TIP_RULES'])
    payload.update(styleGuide=guide, tokensCss=tokens)
    emit('brand-v3/system-data.js', prefix + 'window.FINNA_SOURCE = ' + dump(payload, 1) + ';\n')

    page = text('brand/index.html')
    page = replace(r'data-brand-version="[^"]+" data-brand-revision="\d+"',
                   f'data-brand-version="{version}" data-brand-revision="{rev}"', page)
    page = replace(r'Version [\d.]+ · Revision \d+ · \d+ [A-Z]+ \d{4}',
                   f'Version {version} · Revision {rev} · {date}', page)
    page = replace(r'(?<=id="ai-version">)[^<]+', label, page)
    page = replace(r'(?<=id="ai-edition">)[^<]+', date, page)
    for name in ('tokens.css', 'system-data.js', 'components.css', 'components.js'):
        path = 'brand-v3/' + name
        content = out[path] if path in out else text(path).encode('utf-8')
        digest = hashlib.sha256(content).hexdigest()[:12]
        page = re.sub(re.escape('../' + path) + r'\?v=[0-9a-f]+', '../' + path + '?v=' + digest, page)
    for name in ('finna-ai.zip', 'brand-system.json'):
        link = 'href="../brand-v3/' + name
        page = replace(re.escape(link) + r'(?:\?rev=\d+)?"', f'{link}?rev={rev}"', page)
    emit('brand/index.html', page)

    # Export active rules only. Historical notes can contradict the current guide.
    prompt = html.unescape(page.split('class="ai-prompt" spellcheck="false">', 1)[1].split('</textarea>', 1)[0])
    checks = re.findall(r'<input type="checkbox"><span>([^<]+)</span>', page.split('class="ai-checks"', 1)[1].split('</div>', 1)[0])
    if not checks:
        raise ValueError('Missing AI checklist')
    resources = {
        'version': 'brand-v3/version.json', 'guide': 'brand-v3/FINNA-STYLE-GUIDE.md',
        'visualGuide': 'brand/index.html', 'example': 'brand/index.html#example',
        'tokens': 'brand-v3/tokens.css', 'components': 'brand-v3/components.css',
        'behaviour': 'brand-v3/components.js', 'icons': 'brand-v3/icons.json',
        'fonts': 'chrome/fonts.css'
    }
    parts = re.split(r'^## (.+)$', guide, flags=re.MULTILINE)
    rules = {
        **version_info, 'date': date, 'links': {k: BASE + p for k,p in resources.items()},
        'projectInstructions': prompt, 'designChecklist': checks,
        'implementationStatus': system['implementationStatus'],
        'usage': 'Implementation status takes priority over examples. Use tokens.css for exact values.',
        'guideSections': {k: body.strip() for k,body in zip(parts[1::2], parts[2::2])},
        'designSystem': {k:v for k,v in system.items() if k not in ('revisions','implementationStatus','meta')},
        'tokensCss': tokens
    }
    emit('brand-v3/brand-system.json', dump(rules) + '\n')

    # Only public brand assets. No repository files, 2.0 archive or nested ZIP.
    offline = page.replace('../_archive/', BASE + '_archive/')
    offline = replace(r'<div class="ai-card ai-file" id="ai-offline">[\s\S]+?</a>\s*</div>',
                      '<p class="ai-caption">Offline package · Open START-HERE.txt for instructions.</p>', offline)
    files = {**out, 'brand/index.html': offline.encode('utf-8')}
    files['brand-v3/FINNA-STYLE-GUIDE.md'] = guide.replace('../_archive/', BASE + '_archive/').encode('utf-8')
    for name in ('apple-touch-icon.png', 'brand-v3/favicon.svg', 'brand-v3/icons.json',
                 'brand-v3/components.css', 'brand-v3/components.js', 'brand-v3/source.py',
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
        'Give your AI brand-v3/brand-system.json and brand-v3/FINNA-STYLE-GUIDE.md.\n'
        'For implementation, include tokens.css, components.css and components.js from brand-v3.\n'
        'Use the local files together. Links to the live guide and archive need internet access.\n\n'
        'Project instructions\n\n' + prompt + '\n\nDesign checklist\n' +
        ''.join('\n[ ] ' + c for c in checks) + '\n'
    ).encode('utf-8')
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w') as package:
        for name, content in sorted(files.items()):
            package.writestr(zipfile.ZipInfo(name), content, compress_type=zipfile.ZIP_DEFLATED)
    emit('brand-v3/finna-ai.zip', buffer.getvalue())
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
            path.write_bytes(content)
            print('Updated', name)
