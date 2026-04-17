# CLAUDE.md

数仓智能建设系统，支持中文自然语言交互。

## 协作规范索引

| 主题 | 唯一数据源 |
|------|------------|
| 元数据总入口 | [.claude/rules/dw-canonical.md](./.claude/rules/dw-canonical.md) |
| 流程政策 | [.claude/rules/dw-workflow.md](./.claude/rules/dw-workflow.md) →「流程政策」 |
| 需求分析补充 | [.claude/rules/dw-requirement-supplement.md](./.claude/rules/dw-requirement-supplement.md) |
| 审查规则 | [.claude/rules/dw-review-rules.md](./.claude/rules/dw-review-rules.md) |
| 工程技术 | [.claude/rules/dw-common.md](./.claude/rules/dw-common.md) |

## 交互准则

**核心原则：产物先行，先做后问。**

1. **主动输出**：在需求分析、建模设计等阶段，完成逻辑梳理后必须**立即执行**文件写入动作（如输出报告、生成 SQL）。禁止询问”是否需要输出？”或”是否可以建表？”。
2. **引导确认**：将确认动作放在产物落地之后。例如：”需求分析报告已生成至 `docs/{需求}/`，请查阅并确认待确认项”。
3. **流程驱动**：默认用户希望尽快得到结果；**是否允许进入建模**以 `dw-workflow.md` 流程政策 §1 为准。

## 文件处理规则

**遇到PDF/Word/Excel等文件时，必须先检查并调用对应的document-skills技能。**

| 文件类型 | 必须调用的技能 |
|---------|--------------|
| PDF | document-skills:pdf |
| Word (.docx) | document-skills:docx |
| Excel (.xlsx) | document-skills:xlsx |
| PPT (.pptx) | document-skills:pptx |

**错误做法**：直接用Read工具读取二进制文件
**正确做法**：先调用对应的document-skills技能，用技能中的工具（如pdfplumber）提取内容

**需求文档复用规则**：
1. 需求分析开始时，提取原始文档内容存入 `docs/{需求}/需求原始内容.md`
2. 后续所有技能直接读取 `需求原始内容.md`，不再重复调用文档技能读取原始文件
