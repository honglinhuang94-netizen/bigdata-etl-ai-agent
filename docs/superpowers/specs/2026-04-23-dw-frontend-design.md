# 数仓智能建设系统 - 前端设计文档

> version: 0.2.0
> last_updated: 2026-04-23
> 状态: 设计中（UI 规范已更新）

---

## 一、项目概述

### 1.1 项目背景

为数仓智能建设系统（DW_AGENT_DEV）构建 Web 前端，补充 CLI 的交互方式，使非技术用户也能使用系统功能。

### 1.2 目标用户

- **数据工程师**：日常使用 CLI，希望有 Web 界面辅助查看/审批
- **业务分析师/产品经理**：通过 Web 提交和管理需求，不熟悉 CLI
- **团队 Lead/管理者**：查看进度、审批流程，不需要写 SQL

### 1.3 子项目分解

| 序号 | 子项目 | 分支 | 主要功能 |
|------|--------|------|----------|
| 1 | 基础平台 | `feature/dw-frontend-base` | 用户认证、工作空间、技能/Agent 配置管理 |
| 2 | 需求与文档管理 | `feature/dw-frontend-requirements` | 需求仪表板、文档可视化 |
| 3 | 审查工作流 | `feature/dw-frontend-review` | 审查流程、审批评论 |

---

## 二、技术架构

### 2.1 架构风格

**前后端分离架构**

```
┌─────────────────────────────────────────────────────────────┐
│                        前端 (React + Vite)                   │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────────┐     │
│  │ 认证模块 │  │ 工作空间 │  │技能/Agent│  │ 需求/文档/审查│     │
│  └────┬────┘  └────┬────┘  └────┬────┘  └──────┬──────┘     │
└───────┼────────────┼────────────┼──────────────┼─────────────┘
        │            │            │              │
        └────────────┴────────────┴──────────────┘
                         │ REST API
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    后端 (Node.js + Express)                  │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────────┐     │
│  │  认证   │  │ 工作空间 │  │  技能   │  │   业务API   │     │
│  │ 中间件  │  │  路由    │  │ 路由    │  │   路由      │     │
│  └─────────┘  └─────────┘  └─────────┘  └─────────────┘     │
└────────────────────────────┬───────────────────────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │     MySQL       │
                    │  (多租户/workspace) │
                    └─────────────────┘
```

### 2.2 技术栈

| 层级 | 技术 | 版本 | 说明 |
|------|------|------|------|
| 前端框架 | React | 18.x | 组件化开发 |
| 构建工具 | Vite | 5.x | 快速开发体验 |
| 前端路由 | React Router | 6.x | SPA 路由管理 |
| 状态管理 | Zustand | 4.x | 轻量级状态管理 |
| UI 组件库 | 待定 | - | 初期可先用 Tailwind CSS 自建 |
| 后端框架 | Node.js + Express | 20.x / 4.x | REST API |
| 数据库 | MySQL | 8.x | 本地开发/生产部署 |
| ORM | Prisma | 5.x | 类型安全的数据库访问 |
| 认证 | JWT | - | 无状态认证 |

### 2.3 目录结构（前端）

```
frontend/
├── public/
├── src/
│   ├── api/              # API 请求封装
│   ├── components/       # 公共组件
│   ├── layouts/          # 布局组件
│   ├── pages/            # 页面组件
│   │   ├── auth/         # 认证相关
│   │   ├── workspace/    # 工作空间
│   │   ├── skills/       # 技能管理
│   │   ├── agents/       # Agent 配置
│   │   ├── requirements/ # 需求管理
│   │   ├── documents/    # 文档中心
│   │   └── reviews/      # 审查工作流
│   ├── stores/           # Zustand stores
│   ├── hooks/            # 自定义 hooks
│   ├── utils/            # 工具函数
│   └── types/            # TypeScript 类型
├── package.json
└── vite.config.ts
```

### 2.4 目录结构（后端）

```
backend/
├── src/
│   ├── controllers/       # 控制器
│   ├── middleware/       # 中间件（认证、错误处理）
│   ├── routes/           # 路由定义
│   ├── services/         # 业务逻辑
│   ├── models/           # Prisma models
│   ├── utils/            # 工具函数
│   └── types/            # 类型定义
├── prisma/
│   └── schema.prisma     # 数据库模型
├── package.json
└── tsconfig.json
```

---

## 三、数据模型

### 3.1 核心实体

```prisma
model User {
  id            String    @id @default(cuid())
  email         String    @unique
  password      String    # bcrypt 加密
  name          String
  role          Role      @default(MEMBER)
  createdAt     DateTime  @default(now())
  updatedAt     DateTime  @updatedAt

  memberships   WorkspaceMember[]
  createdRequirements  Requirement[]
  reviews       Review[]
  comments      ReviewComment[]
}

enum Role {
  ADMIN
  MEMBER
  VIEWER
}

model Workspace {
  id          String    @id @default(cuid())
  name        String
  description String?
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt

  members     WorkspaceMember[]
  requirements Requirement[]
  skills      Skill[]
  agents      Agent[]
}

model WorkspaceMember {
  id          String    @id @default(cuid())
  userId      String
  workspaceId String
  role        WorkspaceRole @default(DEVELOPER)
  joinedAt    DateTime  @default(now())

  user        User      @relation(fields: [userId], references: [id])
  workspace   Workspace @relation(fields: [workspaceId], references: [id])

  @@unique([userId, workspaceId])
}

enum WorkspaceRole {
  OWNER
  ADMIN
  DEVELOPER
  VIEWER
}

model Requirement {
  id          String    @id @default(cuid())
  workspaceId String
  name        String
  status      RequirementStatus @default(DRAFT)
  createdById String
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt

  workspace   Workspace @relation(fields: [workspaceId], references: [id])
  createdBy   User      @relation(fields: [createdById], references: [id])
  versions    RequirementVersion[]
  reviews     Review[]
}

enum RequirementStatus {
  DRAFT
  IN_REVIEW
  APPROVED
  REJECTED
  DEPRECATED
}

model RequirementVersion {
  id            String    @id @default(cuid())
  requirementId String
  version       Int
  content       Json      # 需求分析报告内容
  createdAt     DateTime  @default(now())

  requirement   Requirement @relation(fields: [requirementId], references: [id])

  @@unique([requirementId, version])
}

model Review {
  id            String    @id @default(cuid())
  requirementId String
  reviewerId    String
  type          ReviewType
  status        ReviewStatus @default(PENDING)
  result        Json?     # 审查结果（Blocker/Warning 列表）
  createdAt     DateTime  @default(now())
  updatedAt     DateTime  @updatedAt

  requirement   Requirement @relation(fields: [requirementId], references: [id])
  reviewer      User      @relation(fields: [reviewerId], references: [id])
  comments      ReviewComment[]
}

enum ReviewType {
  REQUIREMENT_ANALYSIS  # 需求分析审查
  DDL_DESIGN           # DDL设计审查
  ETL_QUERY            # ETL查询审查
}

enum ReviewStatus {
  PENDING
  IN_PROGRESS
  APPROVED
  REJECTED
  CHANGES_REQUESTED
}

model ReviewComment {
  id        String    @id @default(cuid())
  reviewId  String
  userId    String
  content   String
  createdAt DateTime  @default(now())

  review    Review    @relation(fields: [reviewId], references: [id])
  user      User      @relation(fields: [userId], references: [id])
}

model Skill {
  id          String    @id @default(cuid())
  workspaceId String
  name        String    # 技能名称，如 dw-requirement-analysis
  config      Json      # 技能配置参数
  enabled     Boolean   @default(true)
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt

  workspace   Workspace @relation(fields: [workspaceId], references: [id])

  @@unique([workspaceId, name])
}

model Agent {
  id          String    @id @default(cuid())
  workspaceId String
  name        String    # Agent 名称，如 dw-model, dw-dev
  type        String    # Agent 类型
  config      Json      # Agent 配置参数
  enabled     Boolean   @default(true)
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt

  workspace   Workspace @relation(fields: [workspaceId], references: [id])

  @@unique([workspaceId, name])
}
```

---

## 四、API 设计

### 4.1 认证模块 `/api/auth`

| 端点 | 方法 | 说明 | 请求体 |
|------|------|------|--------|
| `/api/auth/register` | POST | 注册 | `{email, password, name}` |
| `/api/auth/login` | POST | 登录 | `{email, password}` |
| `/api/auth/logout` | POST | 登出 | - |
| `/api/auth/me` | GET | 当前用户信息 | - |
| `/api/auth/refresh` | POST | 刷新 Token | `{refreshToken}` |

### 4.2 工作空间 `/api/workspaces`

| 端点 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/workspaces` | GET | 列表 | 登录用户 |
| `/api/workspaces` | POST | 创建 | 登录用户 |
| `/api/workspaces/:id` | GET | 详情 | 成员 |
| `/api/workspaces/:id` | PUT | 更新 | OWNER/ADMIN |
| `/api/workspaces/:id` | DELETE | 删除 | OWNER |
| `/api/workspaces/:id/members` | GET | 成员列表 | 成员 |
| `/api/workspaces/:id/members` | POST | 添加成员 | ADMIN |
| `/api/workspaces/:id/members/:userId` | DELETE | 移除成员 | ADMIN |

### 4.3 需求 `/api/workspaces/:workspaceId/requirements`

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/workspaces/:workspaceId/requirements` | GET | 列表（支持搜索/过滤） |
| `/api/workspaces/:workspaceId/requirements` | POST | 创建 |
| `/api/workspaces/:workspaceId/requirements/:id` | GET | 详情（含版本历史） |
| `/api/workspaces/:workspaceId/requirements/:id` | PUT | 更新 |
| `/api/workspaces/:workspaceId/requirements/:id/versions` | GET | 版本列表 |
| `/api/workspaces/:workspaceId/requirements/:id/versions/:version` | GET | 特定版本 |

### 4.4 审查 `/api/workspaces/:workspaceId/requirements/:requirementId/reviews`

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/workspaces/:workspaceId/requirements/:requirementId/reviews` | GET | 列表 |
| `/api/workspaces/:workspaceId/requirements/:requirementId/reviews` | POST | 创建审查 |
| `/api/workspaces/:workspaceId/requirements/:requirementId/reviews/:id` | GET | 详情 |
| `/api/workspaces/:workspaceId/requirements/:requirementId/reviews/:id/comments` | GET | 评论列表 |
| `/api/workspaces/:workspaceId/requirements/:requirementId/reviews/:id/comments` | POST | 添加评论 |
| `/api/workspaces/:workspaceId/requirements/:requirementId/reviews/:id/decide` | POST | 审批（通过/拒绝） |

### 4.5 技能配置 `/api/workspaces/:workspaceId/skills`

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/workspaces/:workspaceId/skills` | GET | 列表 |
| `/api/workspaces/:workspaceId/skills/:name` | GET | 详情 |
| `/api/workspaces/:workspaceId/skills/:name` | PUT | 更新配置 |

### 4.6 Agent 配置 `/api/workspaces/:workspaceId/agents`

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/workspaces/:workspaceId/agents` | GET | 列表 |
| `/api/workspaces/:workspaceId/agents/:name` | GET | 详情 |
| `/api/workspaces/:workspaceId/agents/:name` | PUT | 更新配置 |

---

## 五、前端页面规划

### 5.1 页面列表

| 页面 | 路由 | 说明 |
|------|------|------|
| 登录 | `/login` | 登录页 |
| 注册 | `/register` | 注册页 |
| 工作空间列表 | `/workspaces` | 选择/创建工作空间 |
| 工作空间仪表板 | `/workspace/:id` | 工作空间首页 |
| 需求列表 | `/workspace/:id/requirements` | 需求仪表板 |
| 需求详情 | `/workspace/:id/requirements/:id` | 需求详情+文档 |
| 审查列表 | `/workspace/:id/reviews` | 审查工作流 |
| 审查详情 | `/workspace/:id/reviews/:id` | 审查详情+评论 |
| 技能管理 | `/workspace/:id/skills` | 技能配置 |
| Agent 管理 | `/workspace/:id/agents` | Agent 配置 |
| 设置 | `/workspace/:id/settings` | 工作空间设置 |

### 5.2 布局结构

```
┌─────────────────────────────────────────────────────────────┐
│  Header: Logo | 工作空间切换 | 搜索 | 通知 | 用户菜单        │
├────────────┬──────────────────────────────────────────────┤
│            │                                               │
│  Sidebar   │              Main Content                     │
│  (可折叠)   │                                               │
│            │                                               │
│  - 概览    │                                               │
│  - 需求    │                                               │
│  - 审查    │                                               │
│  - 文档    │                                               │
│  - 技能    │                                               │
│  - Agent   │                                               │
│  - 设置    │                                               │
│            │                                               │
└────────────┴──────────────────────────────────────────────┘
```

---

## 六、安全设计

### 6.1 认证

- JWT 无状态认证
- Access Token（短期，15min）+ Refresh Token（长期，7d）
- 密码 bcrypt 加密（cost factor 12）
- 失败登录锁定（5次失败后锁定15分钟）

### 6.2 授权

- 工作空间级别的访问控制（OWNER/ADMIN/DEVELOPER/VIEWER）
- API 级别的权限检查中间件
- 资源拥有者或更高角色才能修改/删除

### 6.3 数据安全

- SQL 注入防护（Prisma 参数化查询）
- XSS 防护（前端转义）
- CORS 配置（仅允许指定域名）

---

## 七、UI 设计规范

### 7.1 设计理念

**简约大方、科技感、紫色黑色渐变**

- 简约克制：去除多余装饰，强调内容本身
- 科技质感：通过渐变、光影、几何线条营造未来感
- 紫色主调：深邃的紫黑渐变，配合霓虹紫点缀
- 精致细节：动效、间距、圆角都经过仔细推敲

### 7.2 色彩系统

```css
:root {
  /* 深色主题（默认） */
  --bg-primary: #0a0a0f;
  --bg-secondary: #12121a;
  --bg-tertiary: #1a1a25;
  --bg-elevated: #22222f;

  --text-primary: #f0f0f5;
  --text-secondary: #a0a0b0;
  --text-muted: #606070;

  --accent-primary: #8b5cf6;      /* 紫色 */
  --accent-secondary: #a78bfa;    /* 浅紫 */
  --accent-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #8b5cf6 100%);
  --accent-glow: 0 0 20px rgba(139, 92, 246, 0.4);

  --border-subtle: rgba(255, 255, 255, 0.06);
  --border-default: rgba(255, 255, 255, 0.1);
  --border-hover: rgba(255, 255, 255, 0.15);

  --success: #10b981;
  --warning: #f59e0b;
  --error: #ef4444;
  --info: #3b82f6;
}

[data-theme="light"] {
  --bg-primary: #fafafa;
  --bg-secondary: #ffffff;
  --bg-tertiary: #f5f5f7;
  --bg-elevated: #ffffff;

  --text-primary: #1a1a1f;
  --text-secondary: #6b6b7b;
  --text-muted: #9b9bab;

  --accent-primary: #7c3aed;
  --accent-secondary: #8b5cf6;
  --accent-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #7c3aed 100%);
  --accent-glow: 0 4px 20px rgba(124, 58, 237, 0.2);

  --border-subtle: rgba(0, 0, 0, 0.04);
  --border-default: rgba(0, 0, 0, 0.08);
  --border-hover: rgba(0, 0, 0, 0.12);
}
```

### 7.3 字体系统

```css
/* 标题字体 - 有科技感的几何无衬线 */
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400..800&display=swap');

/* 正文字体 - 清晰易读 */
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&display=swap');

/* 代码字体 */
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
  --font-display: 'Syne', system-ui, sans-serif;
  --font-body: 'DM Sans', system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', 'Fira Code', monospace;

  /* 字号阶梯 */
  --text-xs: 0.75rem;    /* 12px */
  --text-sm: 0.875rem;   /* 14px */
  --text-base: 1rem;     /* 16px */
  --text-lg: 1.125rem;   /* 18px */
  --text-xl: 1.25rem;    /* 20px */
  --text-2xl: 1.5rem;    /* 24px */
  --text-3xl: 1.875rem;  /* 30px */
  --text-4xl: 2.25rem;   /* 36px */
}
```

### 7.4 间距与圆角

```css
:root {
  /* 间距 */
  --space-1: 0.25rem;   /* 4px */
  --space-2: 0.5rem;    /* 8px */
  --space-3: 0.75rem;   /* 12px */
  --space-4: 1rem;      /* 16px */
  --space-5: 1.25rem;   /* 20px */
  --space-6: 1.5rem;    /* 24px */
  --space-8: 2rem;      /* 32px */
  --space-10: 2.5rem;   /* 40px */
  --space-12: 3rem;     /* 48px */

  /* 圆角 */
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 16px;
  --radius-xl: 24px;
  --radius-full: 9999px;
}
```

### 7.5 动效规范

```css
:root {
  /* 缓动函数 */
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);

  /* 动画时长 */
  --duration-fast: 150ms;
  --duration-normal: 250ms;
  --duration-slow: 400ms;
}

/* 通用过渡 */
* {
  transition: all var(--duration-normal) var(--ease-out);
}

/* 页面加载动画示例 */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.page-enter {
  animation: fadeInUp var(--duration-slow) var(--ease-out) forwards;
}

/* 悬停光效 */
.hover-glow:hover {
  box-shadow: var(--accent-glow);
}

/* 渐变边框动画 */
.gradient-border {
  position: relative;
  background: var(--bg-secondary);
}

.gradient-border::before {
  content: '';
  position: absolute;
  inset: 0;
  padding: 1px;
  border-radius: inherit;
  background: var(--accent-gradient);
  -webkit-mask:
    linear-gradient(#fff 0 0) content-box,
    linear-gradient(#fff 0 0);
  mask:
    linear-gradient(#fff 0 0) content-box,
    linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
}
```

### 7.6 组件设计

#### 按钮

```css
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-2);
  padding: var(--space-3) var(--space-5);
  font-family: var(--font-body);
  font-size: var(--text-sm);
  font-weight: 500;
  border-radius: var(--radius-md);
  border: none;
  cursor: pointer;
  transition: all var(--duration-normal) var(--ease-out);
}

.btn-primary {
  background: var(--accent-gradient);
  color: white;
  box-shadow: 0 4px 15px rgba(139, 92, 246, 0.3);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 25px rgba(139, 92, 246, 0.4);
}

.btn-secondary {
  background: var(--bg-tertiary);
  color: var(--text-primary);
  border: 1px solid var(--border-default);
}

.btn-secondary:hover {
  background: var(--bg-elevated);
  border-color: var(--border-hover);
}
```

#### 卡片

```css
.card {
  background: var(--bg-secondary);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
  transition: all var(--duration-normal) var(--ease-out);
}

.card:hover {
  border-color: var(--border-default);
  transform: translateY(-2px);
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.3);
}
```

#### 输入框

```css
.input {
  width: 100%;
  padding: var(--space-3) var(--space-4);
  background: var(--bg-tertiary);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  color: var(--text-primary);
  font-family: var(--font-body);
  font-size: var(--text-sm);
  transition: all var(--duration-fast) var(--ease-out);
}

.input:focus {
  outline: none;
  border-color: var(--accent-primary);
  box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.15);
}
```

### 7.7 布局视觉规范

#### 侧边栏

```
┌──────────────────────────────────────────────────────┐
│  工作空间切换器 (workspace selector)                  │
├──────────────────────────────────────────────────────┤
│  🔍 搜索                                            │
├──────────────────────────────────────────────────────┤
│                                                      │
│  📊 概览                                            │
│                                                      │
│  📋 需求 ─────────────────────────────────           │
│     · 全部需求                                       │
│     · 我创建的                                       │
│     · 待审核                                         │
│                                                      │
│  ✅ 审查                                            │
│                                                      │
│  📄 文档                                            │
│                                                      │
│  ⚙️  设置                                           │
│     · 技能配置                                       │
│     · Agent                                        │
│     · 工作空间设置                                   │
│                                                      │
└──────────────────────────────────────────────────────┘
```

#### 页面布局

```
┌──────────────────────────────────────────────────────────────┐
│ Header: Logo | 面包屑 | 搜索框 | 主题切换 | 通知 | 用户头像   │
├────────────┬─────────────────────────────────────────────────┤
│            │  Page Header                                    │
│  Sidebar   │  ─────────────────────────────────────────────  │
│            │                                                 │
│  (可折叠)   │  Content Area                                  │
│            │  (卡片式布局 / 列表 / 表格)                       │
│            │                                                 │
│            │                                                 │
│            │                                                 │
└────────────┴─────────────────────────────────────────────────┘
```

### 7.8 登录页设计

**视觉特点：**
- 全屏渐变背景（紫色→黑色对角渐变）
- 居中卡片式登录框，带玻璃拟态效果（backdrop-filter: blur）
- 动画粒子/光点背景效果
- 简洁的表单，带输入框聚焦光效

```css
.login-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #0a0a0f 0%, #1a0a20 50%, #0a0a0f 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
}

/* 背景光效 */
.login-page::before {
  content: '';
  position: absolute;
  width: 600px;
  height: 600px;
  background: radial-gradient(circle, rgba(139, 92, 246, 0.15) 0%, transparent 70%);
  top: -200px;
  right: -200px;
  animation: pulse 8s ease-in-out infinite;
}

.login-card {
  background: rgba(18, 18, 26, 0.8);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: var(--radius-xl);
  padding: var(--space-10);
  width: 100%;
  max-width: 400px;
  position: relative;
  z-index: 1;
}
```

### 7.9 Markdown 编辑器设计

**编辑模式：**
- 左右分栏：编辑 | 预览
- 顶部工具栏（格式化按钮）
- 支持代码高亮
- 紫色主题的代码块背景

**预览模式：**
- 干净的阅读体验
- 标题锚点导航
- 表格/列表/代码块的精致样式

---

## 八、子项目执行计划

### 子项目 1：基础平台（`feature/dw-frontend-base`）

1. 项目脚手架（前端 Vite + React，后端 Express + Prisma）
2. 数据库设计与迁移
3. 用户认证（注册/登录/JWT）
4. 工作空间管理（CRUD + 成员管理）
5. 技能/Agent 配置管理界面

### 子项目 2：需求与文档管理（`feature/dw-frontend-requirements`）

1. 需求列表仪表板（搜索/过滤/状态看板）
2. 需求详情页（报告查看）
3. 文档编辑器集成（Markdown 渲染 + 编辑）
4. 版本历史对比

### 子项目 3：审查工作流（`feature/dw-frontend-review`）

1. 审查列表与状态看板
2. 审查详情页（含 Blocker/Warning 列表）
3. 评论功能
4. 审批流程（通过/拒绝/要求修改）

---

## 九、后续扩展点

- 实时协作编辑（WebSocket）
- 统一认证对接（LDAP/SSO）
- 移动端适配
- 通知系统（邮件/飞书）
- 审计日志

---

> **变更历史**：
> - 0.2.0 (2026-04-23): 添加 UI 设计规范（色彩/字体/动效/组件/布局）
