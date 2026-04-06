#!/usr/bin/env python3
"""
Claude-OS 토큰 카운터
파일 또는 디렉토리의 토큰 수를 추정한다.

사용법:
  python count_tokens.py <파일 또는 디렉토리 경로>
  python count_tokens.py <경로> --detailed    # 계층별 상세 분석
  python count_tokens.py <경로> --compare <원본파일>  # 전후 비교

토큰 추정 방식:
  - 한글 1글자 ≈ 2.5토큰 (평균)
  - 영문 1단어 ≈ 1.3토큰 (평균)
  - 마크다운 기호, 공백 등 ≈ 1토큰
"""

import os
import sys
import re
import json
from pathlib import Path


def estimate_tokens(text: str) -> int:
    """텍스트의 토큰 수를 추정한다."""
    if not text:
        return 0

    token_count = 0

    # 한글 문자 수 (각 2.5토큰)
    korean_chars = len(re.findall(r'[가-힣]', text))
    token_count += int(korean_chars * 2.5)

    # 영문 단어 수 (각 1.3토큰)
    # 한글 제거 후 영문 단어 카운트
    text_no_korean = re.sub(r'[가-힣]', '', text)
    english_words = len(re.findall(r'[a-zA-Z]+', text_no_korean))
    token_count += int(english_words * 1.3)

    # 숫자 (각 1토큰)
    numbers = len(re.findall(r'\d+', text_no_korean))
    token_count += numbers

    # 특수문자/기호 (마크다운 등, 2-3개당 1토큰)
    special_chars = len(re.findall(r'[^\w\s가-힣]', text))
    token_count += max(1, special_chars // 3)

    # 줄바꿈 (각 1토큰)
    newlines = text.count('\n')
    token_count += newlines

    return max(1, token_count)


def classify_layer(filepath: str) -> str:
    """파일 경로로 계층을 판단한다."""
    path = filepath.lower()
    if path.endswith('claude.md') and 'index' not in path and 'specs' not in path:
        return 'L1 (레지스터)'
    elif '/index/' in path or '\\index\\' in path:
        return 'L2 (캐시)'
    elif '/specs/' in path or '\\specs\\' in path:
        return 'L3 (RAM)'
    elif '/store/' in path or '\\store\\' in path:
        return 'Disk'
    else:
        return '미분류'


def analyze_file(filepath: str) -> dict:
    """단일 파일을 분석한다."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    lines = content.split('\n')
    tokens = estimate_tokens(content)
    layer = classify_layer(filepath)

    # 핵심 규칙 수 (리스트 아이템 카운트)
    rules = len(re.findall(r'^[-*]\s', content, re.MULTILINE))

    # 코드 블록 줄 수
    in_code = False
    code_lines = 0
    for line in lines:
        if line.strip().startswith('```'):
            in_code = not in_code
        elif in_code:
            code_lines += 1

    return {
        'path': filepath,
        'layer': layer,
        'lines': len(lines),
        'tokens': tokens,
        'rules': rules,
        'code_lines': code_lines,
    }


def analyze_directory(dirpath: str) -> dict:
    """디렉토리의 모든 md 파일을 분석한다."""
    results = {
        'L1 (레지스터)': [],
        'L2 (캐시)': [],
        'L3 (RAM)': [],
        'Disk': [],
        '미분류': [],
    }

    for root, dirs, files in os.walk(dirpath):
        for f in files:
            if f.endswith('.md'):
                filepath = os.path.join(root, f)
                info = analyze_file(filepath)
                results[info['layer']].append(info)

    return results


def print_report(results: dict, original_tokens: int = None):
    """최적화 리포트를 출력한다."""
    total_tokens = 0
    total_files = 0

    for layer, files in results.items():
        for f in files:
            total_tokens += f['tokens']
            total_files += 1

    l1_tokens = sum(f['tokens'] for f in results.get('L1 (레지스터)', []))
    l2_tokens = sum(f['tokens'] for f in results.get('L2 (캐시)', []))
    l3_tokens = sum(f['tokens'] for f in results.get('L3 (RAM)', []))
    disk_tokens = sum(f['tokens'] for f in results.get('Disk', []))

    l2_count = len(results.get('L2 (캐시)', []))
    l3_count = len(results.get('L3 (RAM)', []))
    disk_count = len(results.get('Disk', []))

    if original_tokens:
        saving = round((1 - l1_tokens / original_tokens) * 100, 1)
    else:
        saving = round((1 - l1_tokens / total_tokens) * 100, 1) if total_tokens > 0 else 0

    base = original_tokens or total_tokens
    l1_rules = sum(f['rules'] for f in results.get('L1 (레지스터)', []))
    total_rules = sum(f['rules'] for files in results.values() for f in files)

    # 예산 체크
    l1_status = "정상" if l1_tokens <= 250 else "⚠ 초과"
    l2_over = [f for f in results.get('L2 (캐시)', []) if f['tokens'] > 500]
    l3_over = [f for f in results.get('L3 (RAM)', []) if f['tokens'] > 2000]

    print(f"""
📊 Claude-OS 최적화 리포트
════════════════════════════

[토큰 효율성]
  기존 컨텍스트 크기:  {base}토큰
  최적화 후 L1 크기:   {l1_tokens}토큰
  토큰 절감률:         회당 약 {saving}% 절감
  컨텍스트 밀도:       핵심 규칙 {l1_rules}개 / {l1_tokens}토큰

[계층 구성]
  L1 레지스터:  {l1_tokens}토큰 — {l1_status}
  L2 캐시:      {l2_count}개 파일, 총 {l2_tokens}토큰
  L3 RAM:       {l3_count}개 파일, 총 {l3_tokens}토큰
  Disk:         {disk_count}개 파일, 총 {disk_tokens}토큰

[예산 초과 경고]""")

    if l2_over:
        for f in l2_over:
            print(f"  ⚠ {os.path.basename(f['path'])}: {f['tokens']}토큰 (L2 예산 500 초과)")
    if l3_over:
        for f in l3_over:
            print(f"  ⚠ {os.path.basename(f['path'])}: {f['tokens']}토큰 (L3 예산 2000 초과)")
    if not l2_over and not l3_over:
        print("  ✓ 모든 파일이 예산 내")

    # 상세 파일 목록
    print("\n[파일 상세]")
    for layer in ['L1 (레지스터)', 'L2 (캐시)', 'L3 (RAM)', 'Disk']:
        files = results.get(layer, [])
        if files:
            print(f"\n  {layer}:")
            for f in files:
                name = os.path.basename(f['path'])
                status = "✓" if (
                    (layer == 'L1 (레지스터)' and f['tokens'] <= 250) or
                    (layer == 'L2 (캐시)' and f['tokens'] <= 500) or
                    (layer == 'L3 (RAM)' and f['tokens'] <= 2000) or
                    layer == 'Disk'
                ) else "⚠"
                print(f"    {status} {name}: {f['lines']}줄 / {f['tokens']}토큰")

    # JSON 출력 (프로그래밍적 활용)
    report_data = {
        'total_tokens': total_tokens,
        'l1_tokens': l1_tokens,
        'saving_rate': saving,
        'l1_status': l1_status,
        'layers': {
            'L1': {'files': len(results.get('L1 (레지스터)', [])), 'tokens': l1_tokens},
            'L2': {'files': l2_count, 'tokens': l2_tokens},
            'L3': {'files': l3_count, 'tokens': l3_tokens},
            'Disk': {'files': disk_count, 'tokens': disk_tokens},
        },
        'budget_violations': len(l2_over) + len(l3_over) + (1 if l1_tokens > 250 else 0),
    }
    return report_data


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("사용법: python count_tokens.py <파일 또는 디렉토리>")
        print("옵션: --compare <원본파일>")
        sys.exit(1)

    target = sys.argv[1]
    original_tokens = None

    if '--compare' in sys.argv:
        idx = sys.argv.index('--compare')
        if idx + 1 < len(sys.argv):
            orig_file = sys.argv[idx + 1]
            orig_info = analyze_file(orig_file)
            original_tokens = orig_info['tokens']

    if os.path.isfile(target):
        info = analyze_file(target)
        print(f"파일: {target}")
        print(f"계층: {info['layer']}")
        print(f"줄 수: {info['lines']}")
        print(f"토큰 추정: {info['tokens']}")
        print(f"규칙 수: {info['rules']}")
        print(f"코드 블록: {info['code_lines']}줄")
    elif os.path.isdir(target):
        results = analyze_directory(target)
        report = print_report(results, original_tokens)
        # JSON도 저장
        json_path = os.path.join(target, '.claude-os-report.json')
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        print(f"\n리포트 JSON 저장: {json_path}")
    else:
        print(f"경로를 찾을 수 없습니다: {target}")
        sys.exit(1)
