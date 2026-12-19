#!/usr/bin/env python3
"""Offline structural checks for the Clean Engineering Hybrid GitHub profile README (stdlib only)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / 'README.md'

FLAGSHIP_REPOS = (
    'VietLex-Tech-Spec',
    'meterread-vn',
    'vaipe-medguard',
    'CV-Review-System',
    'antigravity-browser-use',
    'antigravity-computer-use',
)

ADDITIONAL_REPOS = (
    'finevent-nlp-finance',
    'End-to-End-Fraud-Detection-Pipeline',
    'NEU-Surface-Defect-Detection',
    'LLMGateway',
    'VoxPersona',
    'smart-pill-box',
)

FORBIDDEN_SUBSTRINGS = (
    'End-to-End-Real-Time-Fraud-Detection-Pipeline',
    'facebook.com',
    'YoutubeAgents',
    'readme-typing-svg',
)

ALLOWED_HTML_TAGS = {
    'a', 'b', 'br', 'code', 'details', 'div', 'h4', 'i', 'img',
    'kbd', 'li', 'p', 'picture', 'source', 'strong', 'sub', 'summary',
    'table', 'td', 'th', 'tr', 'ul',
}


def validate(text: str) -> list[str]:
    errors: list[str] = []
    if not text.startswith('# '):
        errors.append('README must begin with a Markdown H1 heading')

    for forbidden in FORBIDDEN_SUBSTRINGS:
        if forbidden in text:
            errors.append(f'Forbidden retired or personal reference found: {forbidden}')

    # Strip fenced code blocks before checking HTML tags
    non_code_lines: list[str] = []
    opening: tuple[str, int] | None = None
    for line in text.splitlines():
        match = re.match(r'^\s*(`{3,}|~{3,})', line)
        if match:
            marker = match.group(1)
            current = (marker[0], len(marker))
            if opening is None:
                opening = current
                continue
            elif current[0] == opening[0] and current[1] >= opening[1]:
                opening = None
                continue
        if opening is None:
            non_code_lines.append(line)

    if opening is not None:
        errors.append('Unclosed Markdown code fence')

    non_code_text = '\n'.join(non_code_lines)

    for tag in re.findall(r'</?([a-zA-Z][a-zA-Z0-9]*)\b[^>]*>', non_code_text):
        if tag.lower() not in ALLOWED_HTML_TAGS:
            errors.append(f'Disallowed HTML tag: <{tag}>')

    badge_links = re.findall(r'\[!\[[^\]\n]*\]\(([^)\n]+)\)\]\(([^)\n]+)\)', non_code_text)
    stripped_for_md = re.sub(r'\[!\[[^\]\n]*\]\([^)\n]+\)\]\([^)\n]+\)', '', non_code_text)
    md_links = re.findall(r'\[[^\]\n]+\]\(([^)\n]+)\)', stripped_for_md)
    if stripped_for_md.count('](') != len(md_links):
        errors.append('Potentially malformed Markdown link syntax')

    href_links = re.findall(r'href="([^"]+)"', non_code_text)
    badge_urls = [url for pair in badge_links for url in pair]
    all_links = md_links + href_links + badge_urls

    for link in all_links:
        if link.startswith(('https://', 'mailto:', '#')):
            continue
        if not link.startswith(('http://', 'javascript:')):
            if not (ROOT / link.split('#', 1)[0]).exists():
                errors.append(f'Missing local link target: {link}')
        else:
            errors.append(f'Non-HTTPS or unsupported link target: {link}')

    for name in FLAGSHIP_REPOS + ADDITIONAL_REPOS:
        expected = f'https://github.com/TanNguyen234/{name}'
        if expected not in all_links:
            errors.append(f'Missing expected project link: {expected}')

    if re.search(r'!\[[^\]]*\]\(http://', non_code_text):
        errors.append('Insecure HTTP image URL found')

    return errors


def main() -> int:
    if not README.exists():
        print('FAIL: README.md is missing')
        return 1
    text = README.read_text(encoding='utf-8')
    issues = validate(text)
    if issues:
        for issue in issues:
            print(f'FAIL: {issue}')
        return 1
    print('PASS: Clean Engineering Hybrid README structure, HTML tags, links, and all 12 repository references')
    print('NOTE: live URLs and GitHub rendered layout are verified separately in Phase 6')
    return 0


if __name__ == '__main__':
    sys.exit(main())
