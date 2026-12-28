# Dev Team Orchestrator · 软件开发多角色编排

**一个任务，一支按需组建的开发团队。**

多角色软件开发 Skill：先意图分析判任务类型与规模，再组队
（产品/架构/前端/后端/测试/运维/安全/审查），每阶段自动匹配
已安装的对口 skill 执行，匹配不到用内置角色 skill 兜底，
全程产物交接、门禁推进，交付可验证结果。

新需求走完整链路：产品分析 → 架构契约 → 前后端并行 → 测试门禁
→ 代码审查 → 发布。Bug 修复走精简链路，不凑人数。

## 安装

一行命令（需要 Node.js 22.20+），9 个 skill 一并装好：

```bash
npx skills add xiyangsuna/dev-team-orchestrator
```

```bash
# 全局安装 / 指定 Agent 免交互
npx skills add xiyangsuna/dev-team-orchestrator -g
npx skills add xiyangsuna/dev-team-orchestrator -g -a claude-code -y
npx skills add xiyangsuna/dev-team-orchestrator -g -a codex -y
```

## 使用

```text
帮我做个新需求：给商城加优惠券功能
组队开发一个记账小程序
这个 Bug 帮我组队排查修复
新项目：做一个 AI 客服工作台，按完整链路来
```

## 核心机制

- **意图分析先行**：真任务/类型/规模（S/M/L/XL）/现状/风险点，
  开工简报亮给用户确认
- **按任务组队**：新项目 7–9 人全链路，小改动 1–2 人精简链路，
  任务类型 × 规模决定团队，不凑人数不缺席
- **身份量身定制**：每角色具体到本项目领域、技术栈、守护指标
- **Skill 路由**：盘点已装 skill → 匹配最对口的执行 →
  内置 8 个角色 skill 兜底 → 提议安装社区 skill（用户点头）
- **契约与门禁**：接口契约冻结、阶段产物交接、下游可打回、
  门禁可判定才推进
- **多模型派工**：用户有多个 AI 时按能力派工，冲突视角跨家族
- **交付文档**：每任务必出一份 Markdown 文档——团队×模型×skill 表、
  每角色意见与产物、门禁结果、推荐方案、后续行动

## 内置 Skill 一览

| Skill | 角色 | 核心产物 |
| --- | --- | --- |
| `dev-team-orchestrator` | 编排者/Tech Lead | 组队、路由表、任务拆解、交付报告 |
| `product-analyst` | 产品分析师 | 需求文档、验收标准 |
| `system-architect` | 架构师 | 技术方案、接口契约、数据模型 |
| `frontend-engineer` | 前端工程师 | 页面/组件、四态齐全、联调 |
| `backend-engineer` | 后端工程师 | API、业务逻辑、测试 |
| `qa-engineer` | 测试工程师 | 测试计划、缺陷报告、门禁结论 |
| `devops-engineer` | 运维工程师 | CI/CD、部署、监控、回滚 |
| `security-engineer` | 安全工程师 | 威胁建模、安全审查 |
| `code-reviewer` | 代码审查员 | 审查报告、合并结论 |

每个角色 skill 也可单独点名使用。

## 流程

```mermaid
flowchart LR
    A[意图分析<br/>类型/规模/风险] --> B[组队+Skill路由]
    B --> C[任务拆解<br/>依赖图]
    C --> D[分阶段执行<br/>产物交接]
    D --> E[集成联调]
    E --> F[测试门禁]
    F --> G[代码审查]
    G --> H[发布/交付报告]
```

## 仓库结构

```text
skills/
├── dev-team-orchestrator/   # 主编排 skill + 组队路由细则 + 模板
├── product-analyst/         # 产品分析师
├── system-architect/        # 架构师
├── frontend-engineer/       # 前端工程师
├── backend-engineer/        # 后端工程师
├── qa-engineer/             # 测试工程师
├── devops-engineer/         # 运维工程师
├── security-engineer/       # 安全工程师
└── code-reviewer/           # 代码审查员
examples/new-requirement.md  # 新需求全链路示例
scripts/validate.py          # 结构校验
tests/test_validate.py       # 校验器测试
```

## 校验

```bash
python3 scripts/validate.py
```

## License

MIT
