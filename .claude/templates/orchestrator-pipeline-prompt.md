# 主控子代理链 — 可复用提示模板

> 用途：多份需求仅文档不同、流程相同时，每次只改【需求目录名】与【附件或说明】

---

## 主控职责

1. 维护 task_plan.md（T0-T7 状态）
2. 按顺序调用子 Agent
3. 在固定停顿点触发确认（T2、T4、T6、T7）
4. 更新 task_plan.md 状态

---

## 停顿点确认话术

=== 【节点{N}】{节点名称} ===

当前节点：{节点名称}
可退回节点：
  1. {节点A}（{该节点能修正的内容}）

{关键信息摘要}

请确认：
1. 以上信息是否准确？
2. 有没有要补充或调整的？

回复"继续"则进入下一步。

---

## 子任务委派表

| 任务 | Agent type | 前置产物 | 产物 |
|------|------------|----------|------|
| T0 | agent_dw_requirement | - | 需求原始内容.md |
| T1 | agent_dw_requirement | T0 | 需求分析报告.md |
| T2 | agent_dw_requirement | T1(0 Blocker) | 需求分析审查.md |
| T3 | agent_dw_model | T2(0 Blocker) | 数仓设计.md + DDL |
| T4 | agent_dw_review | T3 | 审查报告.md |
| T5 | agent_dw_dev | T4(0 Blocker) | ETL.sql + 查询.sql |
| T6 | agent_dw_review | T5 | 审查报告.md |
| T7 | agent_dw_test | T6(0 Blocker) | 测试文档.md |