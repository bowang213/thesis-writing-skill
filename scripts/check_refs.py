#!/usr/bin/env python3
"""论文引用与图表编号闭环检查（Markdown/纯文本）。

检查项：
1. 正文引用编号 [n]（含 [n-m]、[n,m] 形式）与文末“参考文献”列表条目双向闭环：
   - 正文引用了但文末没有的编号；
   - 文末列了但正文从未引用的编号；
   - 文末重复编号。
2. 图/表题注编号连续性：支持“图3-2”“表5-1”分章编号与“图1”“表2”连续编号，
   检查每组内是否从 1 开始连续、有无重复。
3. 占位门禁：统计 [待作者补充] 出现次数并列出行号。

用法：python3 check_refs.py <稿件.md>
退出码：0 = 全部通过；1 = 存在问题；2 = 用法错误。
"""
import re
import sys
from collections import Counter, defaultdict

REF_HEADING = re.compile(r"^\s{0,3}#{0,6}\s*参考文献\s*$")
REF_ENTRY = re.compile(r"^\s*\[(\d+)\]\s*\S")
CITE = re.compile(r"\[(\d+(?:\s*[-,，]\s*\d+)*)\]")
CAPTION = re.compile(r"^\s*(图|表)\s*(\d+)(?:\s*[-–.]\s*(\d+))?\s+\S")
PLACEHOLDER = "[待作者补充"


def expand_cite(spec: str):
    nums = []
    for part in re.split(r"[,，]", spec):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            a, b = int(a), int(b)
            nums.extend(range(min(a, b), max(a, b) + 1))
        elif part:
            nums.append(int(part))
    return nums


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    # 分割正文与参考文献区（取最后一个“参考文献”标题）
    ref_start = None
    for i, line in enumerate(lines):
        if REF_HEADING.match(line):
            ref_start = i
    body = lines if ref_start is None else lines[:ref_start]
    ref_lines = [] if ref_start is None else lines[ref_start + 1:]

    problems = []

    # 文末条目
    entries = []
    for line in ref_lines:
        m = REF_ENTRY.match(line)
        if m:
            entries.append(int(m.group(1)))
    dup = [n for n, c in Counter(entries).items() if c > 1]
    if dup:
        problems.append(f"参考文献重复编号: {sorted(dup)}")
    if ref_start is None:
        problems.append("未找到“参考文献”标题，无法核对文末列表")

    # 正文引用（排除图表题注行中的方括号误报：题注行不含 [n] 引用，天然无冲突）
    cited = set()
    for line in body:
        for m in CITE.finditer(line):
            cited.update(expand_cite(m.group(1)))

    entry_set = set(entries)
    missing = sorted(cited - entry_set)
    unused = sorted(entry_set - cited)
    if missing:
        problems.append(f"正文引用但文末缺失的编号: {missing}")
    if unused:
        problems.append(f"文末列出但正文未引用的编号: {unused}")

    # 图表题注连续性
    groups = defaultdict(list)
    for line in lines:
        m = CAPTION.match(line)
        if m:
            kind, a, b = m.group(1), int(m.group(2)), m.group(3)
            if b is not None:
                groups[(kind, a)].append(int(b))       # 分章编号 图3-1, 图3-2
            else:
                groups[(kind, None)].append(a)          # 连续编号 图1, 图2
    for (kind, chapter), seq in sorted(groups.items(), key=lambda kv: str(kv[0])):
        label = f"{kind}{chapter}-" if chapter is not None else kind
        dups = [n for n, c in Counter(seq).items() if c > 1]
        if dups:
            problems.append(f"{label} 题注重复编号: {sorted(dups)}")
        expected = list(range(1, max(seq) + 1))
        gaps = sorted(set(expected) - set(seq))
        if gaps:
            problems.append(f"{label} 题注编号不连续，缺: {gaps}（现有 {sorted(set(seq))}）")

    # 占位门禁
    placeholders = [i + 1 for i, line in enumerate(lines) if PLACEHOLDER in line]

    print(f"正文引用编号: {sorted(cited) if cited else '无'}")
    print(f"文末参考文献条目: {sorted(entry_set) if entry_set else '无'}（共 {len(entries)} 条）")
    cap_summary = {f"{k}{c}-" if c is not None else k: sorted(set(v))
                   for (k, c), v in groups.items()}
    print(f"图表题注: {cap_summary if cap_summary else '无'}")
    if placeholders:
        print(f"占位 [待作者补充] 共 {len(placeholders)} 处，行号: {placeholders}")
        problems.append("存在未清占位，稿件未定稿")

    if problems:
        print("检查未通过：")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("检查通过：引用闭环、图表编号连续、无占位。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
