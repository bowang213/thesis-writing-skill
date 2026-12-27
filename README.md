# thesis-writing-skill 📝

> 工科本科毕业设计与课程论文的 AI Agent Skill：三段式工作流、文献核验铁律、GB/T 7714、四视角预审。
>
> *An AI agent skill for engineering undergraduate theses (Chinese): structured workflow, verified citations, GB/T 7714 formatting, and four-perspective pre-review.*

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-purple.svg)

---

## 它解决什么问题

写毕业论文时最常踩的坑不是「不会写字」，而是：

- **提纲散**：章节配比失衡，硬件软件写了一堆，测试章没数据；
- **文献编**：AI 凭记忆补作者、卷期、页码，答辩一查就穿帮；
- **引用乱**：正文 `[4]` 文末没有，文末列了正文没引，图表编号跳号；
- **格式返工**：学校模板、学院通知、通用规范互相打架，靠肉眼查漏项；
- **AI 味重**：「随着……的不断发展」套话连篇，导师一眼看穿；
- **送审没人排雷**：数据对不上、指标没回扣、答辩追问答不上。

这个 skill 把整条流水线写成 Agent 必须遵守的规矩，并附一个确定性
小脚本做引用闭环检查——能用代码查的，不靠模型肉眼猜。

## 核心特性

| 特性 | 说明 |
|---|---|
| 🚦 三段式工作流 | 询问要素 → 工作 → 复核。没问清不动笔，复核不过不交付 |
| 🧱 六章骨架 | 绪论 / 方案论证 / 硬件 / 软件 / 调试测试 / 结论，附字数配比与每章要点 |
| 🔍 文献核验铁律 | 先候选表确认再锁定，逐条溯源、联网核验，查不到就删，禁止幻觉文献 |
| 📚 GB/T 7714 | 顺序编码制七类条目格式示例（期刊/专著/学位论文/会议/标准/专利/电子资源） |
| 🧹 去 AI 味 | 正式学术语体下删套话、具体化、句式交错；轻/重双档，不口语化 |
| ✅ 格式体检 | Word 检查清单 + 冲突裁决顺序：学校模板 > 导师要求 > 学院通知 > 通用规范 |
| 🎓 四视角预审 | 导师 / 盲审 / 抽检 / 答辩评委，定稿前逐个排雷并预演追问 |
| 🚧 占位门禁 | 缺数据缺参数一律 `[待作者补充]`，交付时列清单，未清占位标注未定稿 |
| 🔗 引用闭环脚本 | `check_refs.py` 查引用双向闭环、重复编号、图表题注连续性、占位行号 |

## 快速开始

### 方式一：装进 Agent 的 skills 目录（推荐）

把本仓库的 `SKILL.md`（连同 `scripts/`）放进你的 Agent 技能目录，例如：

```bash
git clone https://github.com/bowang213/thesis-writing-skill.git
cp -r thesis-writing-skill ~/.your-agent/skills/thesis_writing
```

之后对 Agent 说「帮我写开题报告」「改一下摘要」「查参考文献格式」，
即可触发本 skill（触发词见 `SKILL.md` 的 description）。

### 方式二：直接把 SKILL.md 喂给任意 AI

没有 skills 机制的对话式 AI，把 `SKILL.md` 全文作为系统提示或首条
消息发给它，同样按三段式流程工作。

### 引用闭环检查脚本

```bash
python3 scripts/check_refs.py examples/sample-thesis.md
# 检查通过：引用闭环、图表编号连续、无占位。   （退出码 0）

python3 scripts/check_refs.py examples/sample-broken.md
# 检查未通过：
#   - 参考文献重复编号: [1]
#   - 正文引用但文末缺失的编号: [4]
#   - 文末列出但正文未引用的编号: [2]
#   - 图3- 题注编号不连续，缺: [2]（现有 [1, 3]）
#   - 存在未清占位，稿件未定稿                  （退出码 1）
```

脚本只依赖 Python 3.10+ 标准库，处理 Markdown / 纯文本稿；
Word 稿先另存为文本再查，或把检查清单交给 Agent 逐项过。

## 使用示例

**① 开题**

> 你：帮我写开题报告，课题是基于 STM32 的校园无人送货小车，循迹加避障。
>
> Agent：先确认几个要素——学校开题模板有吗？主控和传感器选型定了吗？
> 任务书指标是什么？……（问清后按「背景→现状→内容与技术路线→进度→
> 预期成果」骨架产出，技术路线落到具体器件与算法）

**② 改摘要**

> 你：这是我的中文摘要，帮我改并配英文摘要。
>
> Agent：按「背景一句→方法→系统构成→实测结果→结论」重组，删套话，
> 关键指标与测试章逐处核对；英文摘要与中文逐句对应、术语统一；
> 没有实测数据的地方标 `[待作者补充]`，不用形容词填空。

**③ 参考文献体检**

> 你：帮我查一下这稿的参考文献对不对得上。
>
> Agent：跑 `check_refs.py` 查闭环与题注编号，再逐条联网核验题名、
> 作者、年份、卷期页码；核验不过的标 `[文献待核验]` 并给出处理建议，
> 最后按 GB/T 7714 顺序编码重排。

## 项目结构

```
thesis-writing-skill/
├── SKILL.md                  # skill 本体（流程、骨架、铁律、清单）
├── scripts/
│   └── check_refs.py         # 引用闭环 / 题注连续性 / 占位检查
├── examples/
│   ├── sample-thesis.md      # 合格样例（引用闭环、编号连续）
│   └── sample-broken.md      # 问题样例（故意埋错，演示报错）
├── tests/
│   └── test_check_refs.py    # 标准库 unittest
├── .github/workflows/ci.yml  # Python 3.10 / 3.12 跑测试
├── CHANGELOG.md
├── LICENSE                   # MIT
└── README.md
```

## 借鉴来源与致谢

本项目为原创编写，方法与结构上借鉴了以下 GitHub 项目，
**未整段复制任何项目文本**；各项目许可证以其仓库为准：

| 项目 | 借鉴了什么 | 许可证 |
|---|---|---|
| [Emberveil-12138/thesis-copilot-skills](https://github.com/Emberveil-12138/thesis-copilot-skills) | 模板提取与 Word 格式体检、正式语体降 AI 味、参考文献双层核验、四视角盲审 | MIT |
| [buhuikongpan/chinese-academic-paper-writing](https://github.com/buhuikongpan/chinese-academic-paper-writing) | GB/T 7714 与知网文献工作流、去 AI 味双档、三段式工作流 | 以仓库为准 |
| [AlterLab-IEU/AlterLab-Academic-Skills](https://github.com/AlterLab-IEU/AlterLab-Academic-Skills) | 分阶段流水线、双语摘要逐句对应、引用格式分工（仅流程思想） | CC-BY-NC-4.0 |
| [arrect/Gemini-CLI-Academic-Research-Skills](https://github.com/arrect/Gemini-CLI-Academic-Research-Skills) | 引用必须联网核验、禁止幻觉文献的铁律 | 以仓库为准 |
| [zhabei-luxiaohong/thesis-master](https://github.com/zhabei-luxiaohong/thesis-master) | 提纲先行、文献综述矩阵、质量控制清单 | MIT |

## 学术诚信声明

本 skill 是**写作与审查助手，不是代写工具**：

- 不编造实验数据、测试结果、文献、专利、标准号与器件参数，
  缺失处强制 `[待作者补充]` 占位；
- 不代写诚信声明页、授权页与致谢的个人内容；
- 去 AI 味只做语言与结构层面的重写，不承诺通过任何检测；
- 使用者须遵守所在学校学术规范与 AIGC 使用披露要求，
  并对论文内容独立承担全部学术责任。作者必须能讲清每一章在做什么。

## 许可证

[MIT](LICENSE) © 2026 bowang213
