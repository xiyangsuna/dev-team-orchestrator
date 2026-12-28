# Changelog

## v0.2.0 — 2026-12-28

- 交付文档强制输出：团队×模型×skill 表、每角色意见与产物、
  门禁结果、推荐方案、后续行动，固定七节结构并落盘交付。

## v0.1.1 — 2026-12-28

- 修复 8 个角色 skill 的 frontmatter description 未加引号（含冒号导致
  YAML 解析失败、npx 安装器只发现 1 个 skill）；现已实测 Found 9 skills。
- 校验器新增 description 引号检查，防回归。

## v0.1.0 — 2026-12-28

- 首版：软件开发多角色编排 Skill 包（1 编排 + 8 角色 skill）。
- 意图分析判任务类型与规模 S/M/L/XL，按任务组队。
- Skill 路由：盘点已装 skill 匹配执行，内置角色 skill 兜底。
- 契约冻结、阶段门禁、打回机制、交付报告。
- 新需求全链路示例；npx 一行安装 9 个 skill。
