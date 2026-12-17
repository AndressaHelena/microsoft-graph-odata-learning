#!/usr/bin/env python3
"""Validate fork PR submissions without executing untrusted code.

Usage: python3 trusted/scripts/validate_pr.py proposed BASE_SHA PR_AUTHOR
"""
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

REQUIRED = {
    'lab-01': ('README.md', '01-first-query.png', '02-select.png'),
    'lab-02': ('README.md', '01-select.png', '02-filter.png'),
    'lab-03': ('README.md', '01-site.png', '02-lists.png', '03-items-fields.png'),
    'lab-04': ('README.md', '01-profile-permissions.png', '02-users-permissions.png', '03-sites-permissions.png'),
    'lab-05': ('README.md', '01-sorted-page.png', '02-next-page.png', '03-count.png', '04-combined-query.png'),
}


def validate(root, base, author):
    result = subprocess.run(['git', '-C', str(root), 'diff', '--name-only', '-z', f'{base}...HEAD'], check=True, capture_output=True)
    changed = [b.decode('utf-8', 'replace') for b in result.stdout.split(b'\0') if b]
    student = [p for p in changed if p.startswith('submissions/')]
    if not student:
        print('PASS: Contribution PR; no student submission validation required.')
        return 0
    errors = []
    other = [p for p in changed if not p.startswith('submissions/')]
    if other: errors.append('Student PR must only change submissions/: ' + ', '.join(other))
    if not re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?', author):
        errors.append('Invalid GitHub author name.')
        return fail(errors)
    labs = set()
    folders = {}
    for path in student:
        parts = PurePosixPath(path).parts
        if len(parts) != 4 or parts[0] != 'submissions' or parts[1].casefold() != author.casefold():
            errors.append('Invalid submission path: ' + path)
            continue
        lab = parts[2]
        if lab not in REQUIRED:
            errors.append('Unknown lab: ' + lab)
            continue
        labs.add(lab)
        folders[lab] = parts[1]
        if parts[3] not in REQUIRED[lab]:
            errors.append('Unexpected file: ' + path)
    if len(labs) != 1:
        errors.append('Submit exactly one lab per Pull Request.')
    for lab in labs:
        folder = root / 'submissions' / folders[lab] / lab
        for name in REQUIRED[lab]:
            file = folder / name
            if not file.is_file() or file.is_symlink():
                errors.append('Missing file: ' + str(file.relative_to(root)))
                continue
            if name.endswith('.png'):
                content = file.read_bytes()
                if len(content) < 24 or content[:8] != b'\x89PNG\r\n\x1a\n' or content[12:16] != b'IHDR':
                    errors.append('Invalid PNG header: ' + name)
                if len(content) > 5 * 1024 * 1024:
                    errors.append('PNG exceeds 5 MiB: ' + name)
            else:
                try: text = file.read_text(encoding='utf-8')
                except UnicodeError:
                    errors.append('README must be UTF-8 text.')
                    continue
                if len(text.strip()) < 100:
                    errors.append('README needs at least 100 characters of explanation and queries.')
                if len(text.encode('utf-8')) > 100 * 1024:
                    errors.append('README exceeds 100 KiB.')
    if errors: return fail(errors)
    print('PASS: ' + next(iter(labs)) + ' submission structure is valid.')
    print('Manual review still required for learning, screenshot authenticity and privacy.')
    return 0


def fail(errors):
    for error in errors: print('FAIL:', error)
    return 1


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit('Usage: validate_pr.py <checkout> <base_sha> <pr_author>')
    sys.exit(validate(Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3]))
