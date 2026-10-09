"""Read-only checks for the GPT review; run from any directory."""
from pathlib import Path
import hashlib
import json
import math
import re

folder = Path(__file__).resolve().parent
root = folder.parent
manifest = json.loads((folder / 'input-manifest.json').read_text())
for relative, expected in manifest['sources'].items():
    path = root / relative
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, f'Source changed: {relative}'
for relative, expected in manifest['reviews'].items():
    path = root / relative
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, f'Review changed: {relative}'
    counterpart = 'claude-summary-review.md' if path.name == 'README.md' else path.relative_to(root / 'claude-review')
    assert (folder / counterpart).exists(), relative

# Ensure every numbered action has a corresponding decision.
units = list((root / 'claude-review').glob('*/*-*.md'))
units = [p for p in units if re.match(r'\d\d-\d\d-', p.name)]
assert len(units) == 96
for path in units:
    actions = re.search(r'## \d+\. Action items[^\n]*\n(.*)', path.read_text(), re.S)[1]
    count = len(re.findall(r'^\d+\.\s', actions, re.M))
    report = folder / path.relative_to(root / 'claude-review')
    assert len(re.findall(r'^### \d+\.', report.read_text(), re.M)) == count, str(path)

# Independent recomputation of disputed textbook examples.
assert math.isclose(2 * 14.01 + 8 * 1.008 + 32.06 + 4 * 16, 132.144)
assert math.isclose(8 - 0.0500 * 100.1, 2.995)
assert round(2 * 55.8 / (6.02214076e23 * (287e-10) ** 3), 2) == 7.84
assert round(4 * 107.9 / (6.022e23 * (4.08e-8) ** 3), 1) == 10.6
assert round(8.314 * math.log(5) / (1 / 300 - 1 / 330) / 1000, 1) == 44.2
for ka, concentration, expected in [(1.8e-5, .1, 2.875), (.001, .1, 2.022)]:
    h = (-ka + math.sqrt(ka * ka + 4 * ka * concentration)) / 2
    assert round(-math.log10(h), 3) == expected

# These are source-level checks, not a MathJax render test.
missing_braces = []
for path in (root / 'content').rglob('*.md'):
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if r'non\text{-}PV' in line and line.count('{') != line.count('}'):
            missing_braces.append((str(path.relative_to(root)), number))
assert len(missing_braces) == 4, missing_braces

links = 0
for path in folder.rglob('*.md'):
    for target in re.findall(r'\]\(([^\n)]+)\)', path.read_text()):
        if target.startswith(('http:', 'https:', '#')):
            continue
        target = target.split('#', 1)[0]
        assert (path.parent / target).resolve().exists(), (str(path), target)
        links += 1
current = {str(p.relative_to(root)) for p in (root / 'claude-review').rglob('*.md')}
new = sorted(current - set(manifest['reviews']))
print(f'PASS: {len(manifest["sources"])} source hashes; {len(manifest["reviews"])} review counterparts; {links} local links; numeric recomputations; 4 source brace defects located.')
print(f'Additional Claude files outside this snapshot: {len(new)} (not a failure; not automatically reviewed).')
for name in new:
    print('  ' + name)
