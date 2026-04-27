# 文档精简优化 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 删除文档冗余，精简 agent-dw-*.md、skills/*/skill.md、rules/*.md、templates/*.md 中的重复内容和废话

**Architecture:** 先优化主控 agent-dw-orchestrator.md 确定精简规范，再批量应用到其他 agent 文件，然后是 skill、rules、templates

**Tech Stack:** 纯文档修改，无代码改动

---

## 文件改动概览

| 文件 | 改动 |
|------|------|
| `.claude/agents/agent-dw-orchestrator.md` | 删除「必读链接」整节，简化为「详见 dw-canonical.md」 |
| `.claude/agents/agent-dw-requirement.md` | 同上精简 |
| `.claude/agents/agent-dw-model.md` | 同上精简 |
| `.claude/agents/agent-dw-dev.md` | 同上精简 |
| `.claude/agents/agent-dw-review.md` | 同上精简 |
| `.claude/agents/agent-dw-test.md` | 同上精简 |
| `.claude/skills/*/skill.md`（7个） | 删除与 agent 文件重复的定位说明 |
| `.claude/rules/*.md`（6+） | 删除交叉重复 |
| `.claude/templates/*.md`（8+） | 精简模板注释 |

---

## Task 1: 优化 agent-dw-orchestrator.md（确定精简规范）

**Files:**
- Modify: `.claude/agents/agent-dw-orchestrator.md`

- [ ] **Step 1: 读取当前文件，定位冗余段落**

读取文件，定位：
- 「必读链接」章节（约最后几行）
- 重复的「前置校验公共样板」说明段落
- 常识性废话文字

- [ ] **Step 2: 删除「必读链接」整节**

将「必读链接」整节（约最后几行）替换为：
```markdown
## 必读

- [dw-canonical.md](../rules/dw-canonical.md)
- [dw-workflow.md](../rules/dw-workflow.md)
```

- [ ] **Step 3: 简化「前置校验公共样板」引用**

将详细样板说明简化为一句话：
```markdown
> 校验失败时：输出固定话术「前置产物缺失：{路径}，请补充后重试」，并更新 task_plan.md 状态为 `[阻塞]`。详见 agent-dw-orchestrator.md §前置校验公共样板。
```

- [ ] **Step 4: 提交**

```bash
git add .claude/agents/agent-dw-orchestrator.md
git commit -m "refactor(orchestrator): 精简必读链接与前置校验说明"
```

---

## Task 2: 优化 agent-dw-requirement.md

**Files:**
- Modify: `.claude/agents/agent-dw-requirement.md`

- [ ] **Step 1: 读取文件，定位冗余**

- [ ] **Step 2: 删除「必读链接」整节**，改为「详见 dw-canonical.md」

- [ ] **Step 3: 简化「前置校验」段落**，删除详细样板文字

- [ ] **Step 4: 删除常识性废话**（如「本 agent 不重复列规则」等不证自明的说明）

- [ ] **Step 5: 提交**

```bash
git add .claude/agents/agent-dw-requirement.md
git commit -m "refactor(agent-requirement): 精简冗余说明"
```

---

## Task 3: 优化 agent-dw-model.md

**Files:**
- Modify: `.claude/agents/agent-dw-model.md`

- [ ] **Step 1-5: 同 Task 2 模式处理**
- 删除「必读链接」→ 简化引用
- 简化「前置校验」说明
- 删除废话
- 提交

```bash
git add .claude/agents/agent-dw-model.md
git commit -m "refactor(agent-model): 精简冗余说明"
```

---

## Task 4: 优化 agent-dw-dev.md

**Files:**
- Modify: `.claude/agents/agent-dw-dev.md`

- [ ] **Step 1-5: 同 Task 2 模式处理**

```bash
git add .claude/agents/agent-dw-dev.md
git commit -m "refactor(agent-dev): 精简冗余说明"
```

---

## Task 5: 优化 agent-dw-review.md

**Files:**
- Modify: `.claude/agents/agent-dw-review.md`

- [ ] **Step 1-5: 同 Task 2 模式处理**

```bash
git add .claude/agents/agent-dw-review.md
git commit -m "refactor(agent-review): 精简冗余说明"
```

---

## Task 6: 优化 agent-dw-test.md

**Files:**
- Modify: `.claude/agents/agent-dw-test.md`

- [ ] **Step 1-5: 同 Task 2 模式处理**

```bash
git add .claude/agents/agent-dw-test.md
git commit -m "refactor(agent-test): 精简冗余说明"
```

---

## Task 7: 优化 skills/*/skill.md 文件

**Files:**
- Modify: `.claude/skills/dw-requirement-analysis/skill.md`
- Modify: `.claude/skills/dw-requirement-review/skill.md`
- Modify: `.claude/skills/dw-model/skill.md`
- Modify: `.claude/skills/dw-dev/skill.md`
- Modify: `.claude/skills/dw-review/skill.md`
- Modify: `.claude/skills/dw-test/skill.md`
- Modify: `.claude/skills/data-asset-search/skill.md`

- [ ] **Step 1: 处理每个 skill 文件**

对每个 skill.md：
- 删除与对应 agent 文件重复的「定位」「禁止/允许」说明
- 只保留步骤索引和要点
- 删除过度展开的操作细节

- [ ] **Step 2: 批量提交**

```bash
git add .claude/skills/dw-requirement-analysis/skill.md .claude/skills/dw-requirement-review/skill.md .claude/skills/dw-model/skill.md .claude/skills/dw-dev/skill.md .claude/skills/dw-review/skill.md .claude/skills/dw-test/skill.md .claude/skills/data-asset-search/skill.md
git commit -m "refactor(skills): 精简 skill.md 重复定位说明"
```

---

## Task 8: 优化 rules/*.md 文件

**Files:**
- Modify: `.claude/rules/dw-workflow.md`
- Modify: `.claude/rules/dw-canonical.md`
- Modify: `.claude/rules/dw-common.md`
- Modify: `.claude/rules/dw-review-rules.md`
- Modify: `.claude/rules/dw-requirement-supplement.md`
- Modify: `.claude/rules/dw-requirement-confirmation.md`
- Modify: `.claude/rules/dw-requirement-review-rules.md`

- [ ] **Step 1: 处理每个 rules 文件**

对每个 rules.md：
- 删除与其他 rules 文件重复的「本文定位」「适用范围」说明
- 精简冗长的定义性文字

- [ ] **Step 2: 批量提交**

```bash
git add .claude/rules/dw-workflow.md .claude/rules/dw-canonical.md .claude/rules/dw-common.md .claude/rules/dw-review-rules.md .claude/rules/dw-requirement-supplement.md .claude/rules/dw-requirement-confirmation.md .claude/rules/dw-requirement-review-rules.md
git commit -m "refactor(rules): 精简 rules 文件交叉重复"
```

---

## Task 9: 优化 templates/*.md 文件

**Files:**
- Modify: `.claude/templates/requirement-report.md`
- Modify: `.claude/templates/requirement-review-report.md`
- Modify: `.claude/templates/modeling-report.md`
- Modify: `.claude/templates/modeling-review-report.md`
- Modify: `.claude/templates/test-report.md`
- Modify: `.claude/templates/hive-ddl-header.md`
- Modify: `.claude/templates/mc-ddl-header.md`
- Modify: `.claude/templates/sr-ddl-header.md`
- Modify: `.claude/templates/holo-ddl-header.md`
- Modify: `.claude/templates/checklist-modeling.md`
- Modify: `.claude/templates/task_plan.md`
- Modify: `.claude/templates/orchestrator-pipeline-prompt.md`

- [ ] **Step 1: 处理每个 template 文件**

对每个模板.md：
- 删除过长的使用说明
- 精简注释

- [ ] **Step 2: 批量提交**

```bash
git add .claude/templates/*.md
git commit -m "refactor(templates): 精简模板注释说明"
```

---

## Task 10: 最终验证

- [ ] **Step 1: 随机抽查 3-5 个修改后的文件**

确认：
- 无「必读链接」整节重复
- 无常识性废话
- 引用关系清晰

- [ ] **Step 2: git log 确认提交**

```bash
git log --oneline -12
```

预期输出 10+ 条 commit，反映各文件精简完成
