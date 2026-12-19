"""Build the sixteen standalone page specimens from the approved Lexend prototype.
The route order and short section labels are guide navigation, never page copy.
"""
import base64
import hashlib
import html
import re

PAGES = {
    'Explore': {
        'index': ['Hero', 'Statement', 'Freya', 'Five desks', 'Steps', 'Security'],
        'office': ['Photo introduction', 'Five desks', 'Around the desks'],
        'freya': ['Freya and questions', 'Weekly briefing'],
        'how-it-works': ['Page title', 'Steps', 'First week'],
        'plans': ['Photo introduction', 'Plan comparison'],
    },
    'Desks': {key: ['Desk navigation', 'Desk overview', 'Record and explanation']
              for key in ('records', 'governance', 'investment', 'protection', 'succession')},
    'Resources': {
        'resources': ['Photo introduction', 'Film grid'],
        'learn': ['Photo introduction', 'Sample question'],
        'security': ['Photo introduction', 'Household decisions'],
        'help': ['Page title', 'Help and FAQs'],
    },
    'Company': {
        'about': ['Photo introduction', 'Founding story', 'Team'],
        'contact': ['Page title', 'Privacy and contact'],
    },
}


def digest(data):
    return hashlib.sha256(data).hexdigest()[:12]


def build_templates(root, tokens, rev, emit):
    original = (root / 'brand/prototype.html').read_text(encoding='utf-8')
    # Reuse the exact artwork already in the guide. Keep the captions and the
    # canvas portrait inline so that a local file needs no origin or server.
    images = {digest(f.read_bytes()): f.name for f in (root / 'Assets').glob('at-home-*')}
    images[digest((root / 'Assets/freya-small.webp').read_bytes())] = 'freya-small.webp'

    def asset(match):
        if match[1] == 'text/vtt':
            return match[0]
        binary = base64.b64decode(match[2], validate=True)
        if binary == portrait:
            return match[0]
        path = images[digest(binary)]
        if (root / 'Assets' / path).read_bytes() != binary:
            raise ValueError(f'Unmatched prototype asset {path}')
        return '../../Assets/' + path

    portrait = (root / 'Assets/freya-sea-glass.webp').read_bytes()
    # The first style block contains the prototype's historical app tokens.
    # Take the website rules only. The guide supplies current tokens and Lexend.
    _, styles = re.findall(r'<style>(.*?)</style>', original, re.S)
    encoded_font = re.search(r'data:font/woff2;base64,([\w+/=]+)', styles)[1]
    if base64.b64decode(encoded_font) != (root / 'fonts/lexend-latin-wght-normal.woff2').read_bytes():
        raise ValueError('The prototype no longer uses the guide’s Lexend font')
    styles = re.sub(r'@font-face\{[^}]+\}', '', styles, count=1).strip()
    body = original.split('<body>', 1)[1].split('<script>', 1)[0]
    body = re.sub(r'data:([\w+/-]+);base64,([\w+/=]+)', asset, body)
    media = dict(re.findall(r'<template data-media="([^"]+)">([^<]+)</template>', body))
    before, rest = body.split('<main id="main" tabindex="-1">', 1)
    home, rest = rest.split('</main>', 1)
    footer, film = rest.split('<template data-page=', 1)[0].split('<dialog ', 1)
    pages = {'index': (re.search(r'<title>(.*?)</title>', original)[1], home)}
    for key, title, content in re.findall(r'<template data-page="([^"]+)" data-title="([^"]+)">(.*?)</template>', body, re.S):
        pages[key] = (title, content)
    if set(pages) != {key for group in PAGES.values() for key in group}:
        raise ValueError('Update page templates to match the prototype routes')

    # Use the same click handlers and motion. Ordinary HTML links replace the
    # prototype's hash router. External destinations stay inside this preview.
    script = original.split('<script>', 1)[1].split('const host=document.querySelector', 1)[0].strip()
    script += """
// Preview behaviour only. The parent ignores messages from other frames.
if (window.parent !== window) {
  window.addEventListener('pageshow', () => {
    window.parent.postMessage({type:'finna-template', page:document.body.dataset.template}, '*');
  });
}
let feedbackTimer;
document.addEventListener('click', event => {
  const link = event.target.closest('a[data-preview-link]');
  if (!link) return;
  event.preventDefault();
  const status = document.querySelector('.sg-feedback');
  status.textContent = 'Preview only · ' + link.textContent.trim();
  clearTimeout(feedbackTimer);
  feedbackTimer = setTimeout(() => { status.textContent = ''; }, 2500);
});
"""
    js = 'brand-v4/template-page.js'
    css = 'brand-v4/template-page.css'
    generated = '/* Standalone templates only. Generated from brand/prototype.html by build_ai.py. */\n'
    script, styles = generated + script, generated + styles + '\n'
    # Keep centring immediate when the viewport crosses the mobile breakpoint.
    # Only the press scale should animate. Leave the input prototype intact.
    styles = styles.replace('.hero .watch{left:50%;right:auto;transform:translateX(-50%);',
                            '.hero .watch{left:50%;right:auto;translate:-50% 0;')
    # Keep the prototype intact. The website uses the browser's own focus indicator.
    styles = styles.replace(
        'button:focus-visible,summary:focus-visible,a:focus-visible,[tabindex="0"]:focus-visible'
        '{outline:3px solid var(--primary-pressed);outline-offset:4px;box-shadow:0 0 0 4px var(--bg)}\n', '')
    styles = styles.replace('.closing .key:focus-visible{outline-color:var(--bg)}',
                            '.closing .key,.closing .textlink{color-scheme:dark}')
    if 'box-shadow:0 0 0 4px var(--bg)' in styles:
        raise ValueError('Check prototype focus styles before rebuilding the website templates')
    emit(css, styles)
    emit(js, script)
    website = (root / 'brand-v4/website.css').read_bytes()
    result = {}
    groups = []
    for group, items in PAGES.items():
        options = []
        for key, labels in items.items():
            title, main = pages[key]
            name = 'Home' if key == 'index' else html.unescape(title.removesuffix(' · Finna'))
            blocks = re.findall(r'<(?:section|nav) class="([^"]+)"', main)
            if len(blocks) != len(labels) + 1 or blocks[-1] != 'closing':
                raise ValueError(f'Check section order for {key}')
            heading = re.search(r'<h1\b[^>]*>(.*?)</h1>', main, re.S)[1]
            heading = ' '.join(html.unescape(re.sub('<[^>]+>', ' ', heading)).split())
            order = ['Header', *labels, 'Closing', 'Footer']
            result[key] = dict(name=name, group=group, heading=heading, order=order,
                               template=f'../brand/templates/{key}.html',
                               prototype=f'../brand/prototype.html#/{key}')
            options.append(f'<option value="{key}">{html.escape(name)}</option>')
            content = before + '<main id="main" tabindex="-1">' + main + '</main>' + footer
            if 'data-open="film"' in main:
                content += '<dialog ' + film
            content = re.sub(r'data-img="([^"]+)"', lambda m: f'src="{media[m[1]]}"', content)
            content = re.sub(r'href="#/([\w-]+)"', lambda m: f'href="{m[1]}.html"', content)
            content = re.sub(r'href="((?:https:|mailto:)[^"]+)"', r'href="#preview" data-preview-link="\1"', content)
            emit(f'brand/templates/{key}.html', f"""<!doctype html>
<html lang="en-US" class="sg" data-brand-revision="{rev}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{title}</title>
<link rel="icon" href="../../Assets/at-home-favicon.svg">
<link rel="stylesheet" href="../../chrome/fonts.css">
<link rel="stylesheet" href="../../brand-v4/tokens.css?v={digest(tokens.encode())}">
<link rel="stylesheet" href="../../brand-v4/website.css?v={digest(website)}">
<link rel="stylesheet" href="../../{css}?v={digest(styles.encode())}">
<script src="../../{js}?v={digest(script.encode())}" defer></script>
</head>
<body data-template="{key}">{content}
<div id="preview" class="sg-feedback" role="status"></div>
</body>
</html>
""")
        groups.append(f'<optgroup label="{group}">' + ''.join(options) + '</optgroup>')
    return result, '\n'.join(groups)
