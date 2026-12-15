#!/usr/bin/env python3
"""Validate PR paths. Run only this trusted base-branch copy, never PR code."""
import pathlib
import re
import subprocess
import sys


def main():
    if len(sys.argv) != 4:
        raise SystemExit('Usage: validate_pr.py <checkout> <base_sha> <pr_author>')
    root = pathlib.Path(sys.argv[1]).resolve()
    base, author = sys.argv[2:]
    result = subprocess.run(
        ['git', '-C', str(root), 'diff', '--name-only', '--diff-filter=ACMR', f'{base}...HEAD'],
        capture_output=True, text=True, check=True)
    changed = [x for x in result.stdout.splitlines() if x]
    submission_changes = [x for x in changed if x.startswith('submissions/')]
    other_changes = [x for x in changed if not x.startswith('submissions/')]
    if not submission_changes:
        print('PASS: Contribution PR. Student submission rules do not apply.')
        return 0
    errors = []
    if other_changes:
        errors.append('Student submission PRs must not modify files outside submissions/: ' + ', '.join(other_changes))
    expected = f'submissions/{author}/lab-01/'
    if any(not p.startswith(expected) for p in submission_changes):
        errors.append(f'Submission must be in {expected}')
    folder = root / expected
    required = ['README.md', '01-first-query.png', '02-select.png']
    for name in required:
        p = folder / name
        if not p.is_file():
            errors.append('Missing: ' + expected + name)
            continue
        if name.endswith('.png'):
            b = p.read_bytes()
            if not b.startswith(b'\x89PNG\r\n\x1a\n') or len(b) < 24:
                errors.append('Invalid PNG: ' + name)
        elif len(p.read_text(encoding='utf-8').strip()) < 100:
            errors.append('README.md needs an explanation and queries (at least 100 characters).')
    if errors:
        for e in errors: print('FAIL:', e)
        return 1
    print('PASS: Lab 01 structure and required files are present.')
    print('Manual review still required for learning outcomes and privacy.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
