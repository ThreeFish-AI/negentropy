---
sidebar_position: 2
title: "Negentropy Wiki 运维指引"
---
# Negentropy Wiki 运维指引

> **适用对象**: 负责部署、监控和维护 Negentropy Wiki 知识库发布站点的运维工程师
>
> **相关文档**: [架构设计](../../concepts/framework.md) | [知识库设计](../../concepts/subsystems/035-the-knowledge-base.md)

---

## 1. 概述

> `negentropy-wiki` 是**纯静态站点**（`output: export`）。内容来自文件：一个文章目录（`WIKI_LIBRARY_DIR`）加本仓库的 `docs/`，生成到 `apps/negentropy-wiki/content/` 后构建。构建只读本地文件，运行时**无 Node 服务端、无后端、无数据库依赖**，可由任意静态托管提供服务。
>
> 📦 **部署与发布的权威指引见 [`deployment.md`](./deployment.md)**。下文 §2.3/§3.1/§8/§11 里的 ISR / `WIKI_API_BASE` / `start-production.mjs` / `rewrites` 等**已作废**，故障排除先看 [`deployment.md` §5](./deployment.md#5-验证与故障排除)，镜像形态见 [`docker/wiki/Dockerfile`](../../../docker/wiki/Dockerfile)。
>
> §12（Catalog/发布版本运维）管的是主站数据库，跟线上站点的内容无关。

### 1.1 定位

Negentropy Wiki 是 Negentropy 平台的文档发布站点，把文章目录和本仓库 `docs/` 里的内容以静态网站形式对外展示。

| 组件                | 角色                   | 技术栈           |
| ------------------- | ---------------------- | ---------------- |
| **negentropy**      | 后端引擎（知识库管理） | Python + FastAPI |
| **negentropy-ui**   | 用户交互界面           | Next.js + React  |
| **negentropy-wiki** | 文档发布站点（本组件） | Next.js + SSG    |

### 1.2 核心特性

- **纯静态导出（`output: export`）**：构建期预渲染所有页面，运行时**无 Node 服务端、无后端、无数据库依赖**
- **静态内容包**：[`sync-wiki-content.sh`](../../../scripts/sync-wiki-content.sh) 从文件生成 `content/`，不连数据库；内容更新 = 重建
- **客户端全文搜索（Pagefind）** + **静态知识图谱**：构建期索引/烘焙，浏览器端运行
- **主题系统**：3 套预设主题 + 深色模式自动适配
- **轻量依赖**：仅 Next.js + React 核心库

---

## 2. 架构

### 2.1 系统架构

![Wiki 发布链路分三条。从文件发布能上线：文章目录和 docs/ 经检查后生成 content/，构建出 out/，演练后由 publish-wiki-pages.sh 推到 GitHub Pages。主站的「发布」按钮推不上线：它只写数据库，拉起的脚本因为没有 WIKI_LIBRARY_DIR 停在第一步。CI 从数据库导出也到不了站点：content/ 被 gitignore，提交是空的。](../../assets/architecture/wiki/ops--publish-flows-dark.png)

> 图源（可 diff 文本）：[`ops--publish-flows.mmd`](../../assets/mermaid/wiki/ops--publish-flows.mmd) · 交互版（下载到本地打开）：[`ops--publish-flows.html`](../../assets/architecture/wiki/ops--publish-flows.html)

### 2.2 路由结构

| 路由                   | 页面文件                                 | 功能                                                            |
| ---------------------- | ---------------------------------------- | --------------------------------------------------------------- |
| `/`                    | `src/app/page.tsx`                       | 首页：列出所有已发布的 Publication                              |
| `/:pubSlug`            | `src/app/[pubSlug]/page.tsx`             | Publication 首页：导航树 + 文档索引                             |
| `/:pubSlug/:entrySlug` | `src/app/[pubSlug]/[entrySlug]/page.tsx` | 文档详情页：Markdown 渲染                                       |
| `/:pubSlug/graph`      | `src/app/[pubSlug]/graph/page.tsx`       | 知识图谱页：按 Publication 切片的实体/关系可视化（Sigma WebGL） |

> 知识图谱页设计详见 [Wiki 知识图谱（按 Publication 切片发布）](./design/knowledge-graph.md)；数据流与 Markdown 页面同构，仅构建期 `fetch` + 重建（运行时 ISR 已退役，见 [§5](#5-构建部署与内容刷新)），无新增持久化或部署形态。

### 2.3 数据流

```
用户访问 → CDN/Node 缓存命中?
    ├─ 是 → 返回静态 HTML
    └─ 否/过期 → 触发 ISR
                    ↓
               调用后端 Wiki API
                    ↓
               重新生成 HTML
                    ↓
               返回新内容（后台异步）
```

---

## 3. 环境配置

### 3.1 环境变量

| 变量名          | 默认值                  | 说明                                                     |
| --------------- | ----------------------- | -------------------------------------------------------- |
| `WIKI_API_BASE` | `http://localhost:3292` | 后端 negentropy 引擎地址（与 `cli.py` 默认监听端口对齐） |

### 3.2 依赖版本

| 依赖         | 版本    | 用途            |
| ------------ | ------- | --------------- |
| `next`       | ^15.2.0 | Next.js 框架    |
| `react`      | ^19.0.0 | UI 库           |
| `typescript` | ^5.7.0  | 类型检查        |
| `vitest`     | ^4.1.3  | 单元测试（dev） |

---

## 4. 开发环境

### 4.1 前置条件

- Node.js >= 18.x
- pnpm >= 8.x（项目包管理器规范）

### 4.2 本地启动

```bash
# 1. 进入项目目录
cd apps/negentropy-wiki

# 2. 安装依赖
pnpm install

# 3. 启动开发服务器（默认端口 3092）
pnpm dev
```

### 4.3 后端联调

开发模式下，API 请求通过 `next.config.ts` 中的 `rewrites` 配置自动代理到后端：

```typescript
// next.config.ts
async rewrites() {
  return [{
    source: "/api/:path*",
    destination: `${API_BASE}/knowledge/wiki/:path*`,
  }];
}
```

确保后端服务运行在 `WIKI_API_BASE` 指定的地址（默认 `localhost:3292`，与 `apps/negentropy/src/negentropy/cli.py` 默认监听端口同源）。

---

## 5. 构建、部署与内容刷新

> 纯静态化后，本节由 [`deployment.md`](./deployment.md) 权威承载，此处仅列要点。

- **构建**：`pnpm --filter negentropy-wiki build`（`output: export` → `apps/negentropy-wiki/out/`，含 `out/pagefind/` 搜索索引）；内容来自 `apps/negentropy-wiki/content/` 静态内容包。
- **部署**：Docker（[`docker/wiki/Dockerfile`](../../../docker/wiki/Dockerfile)，`static-web-server` 托管，无 Node 运行时）或任意静态托管（nginx/CDN/GitHub Pages 直接托管 `out/`）。详见 [`deployment.md` §2](./deployment.md#2-独立部署-negentropy-wiki)。
- **内容刷新**：**纯静态 = 必须重建才更新**。改了文章或 `docs/` 后跑 [`publish-wiki-pages.sh`](../../../scripts/publish-wiki-pages.sh)：先演练，再推演练过的那一份。主站的「发布」按钮和 `wiki-content-export.yml` 都推不上线。详见 [`deployment.md` §3](./deployment.md#3-内容同步与发布)。

> ⚠️ 下方历史章节（§6 ISR 缓存策略）描述的 `revalidate: 300` / 运行时回源**已作废**，保留目录仅为锚点兼容；实际机制见上。

---

## 6. ISR 缓存策略（已作废）

> 纯静态化（`output: export`）后**不再有 ISR**。内容更新统一走「生成 + 重建」，见 [§5](#5-构建部署与内容刷新) 与 [`deployment.md` §3.6](./deployment.md#36-内容刷新语义)。

---

## 7. 主题系统

### 7.1 可用主题

| 主题名    | 风格          | 侧边栏宽度 | 内容区宽度 |
| --------- | ------------- | ---------- | ---------- |
| `default` | Notion/Vercel | 280px      | 800px      |
| `book`    | GitBook       | 300px      | 900px      |
| `docs`    | Docusaurus    | 260px      | 1024px     |

### 7.2 主题切换

主题由后端 Publication 数据中的 `theme` 字段决定。当前实现在 `layout.tsx` 中硬编码为 `default`：

```tsx
// src/app/layout.tsx
<html lang="zh-CN" data-theme="default">
```

> **后续增强**：未来可根据 Publication 配置动态切换主题。

### 7.3 深色模式

通过 CSS `prefers-color-scheme` 媒体查询自动适配：

```css
@media (prefers-color-scheme: dark) {
  :root {
    --wiki-bg: #1a1a1a;
    --wiki-text: #e5e5e5;
    /* ... */
  }
}
```

---

## 8. 故障排除

### 8.1 常见问题

| 问题 | 可能原因 | 解决方案 |
| --- | --- | --- |
| 构建期告警 "Failed to fetch publications" | `content/` 里的 `publications.json` 缺失或读不出来（构建不访问后端，WARN 级，不阻断） | 重新跑 `sync-wiki-content.sh` 再构建，否则首页是空的 |
| 首页没有内容卡片 | 构建时用的内容包里一个 Publication 都没有 | 看 `apps/negentropy-wiki/content/publications.json` 的 `items`，为空就重新生成 |
| 在主站点了「发布」，站点没变化 | 按钮推不上线：`cli.sh` 启动的后端没有 `WIKI_LIBRARY_DIR`，脚本停在第一步，界面仍提示成功 | 按 [`deployment.md` §3.5b](./deployment.md#35b-发布到-github-pages) 手动发布；停在哪看 `.temp/wiki-pages-publish.log` |
| 页面显示 "Wiki 未找到" | 网址里的 slug 写错，或内容包里没有这个 Publication | 对照 `content/publications.json` 里的 `slug` |
| 页面内容不更新 | 改了文件但没有重新生成、构建、推送（纯静态站，没有运行时刷新） | 按 [`deployment.md` §3.5b](./deployment.md#35b-发布到-github-pages) 发布一次 |
| 深色模式样式异常 | 浏览器未启用深色模式 | 检查系统深色模式设置 |
| Markdown 渲染异常 | 不支持的语法 | 检查 markdown.ts 支持的语法子集 |

### 8.2 日志查看

```bash
# 查看 Next.js 服务日志
docker logs <container-id>

# 或直接运行时
pnpm start 2>&1 | tee wiki.log
```

### 8.3 健康检查

```bash
# 检查 API 连通性
curl ${WIKI_API_BASE}/knowledge/wiki/publications?status=published

# 预期返回
{"items": [...], "total": N}
```

---

## 9. 安全注意事项

- **XSS 防护**: Markdown 渲染器已内置 HTML 转义，但建议后续升级为 `react-markdown` + `DOMPurify`
- **无认证**: Wiki 站点为公开访问，不实现用户认证
- **API 鉴权**: 当前后端 Wiki API 不需要鉴权，生产环境应评估是否需要 IP 白名单

---

## 10. 关键文件速查

| 文件                                     | 用途                     |
| ---------------------------------------- | ------------------------ |
| `src/app/layout.tsx`                     | 根布局、元数据、主题设置 |
| `src/app/page.tsx`                       | 首页组件                 |
| `src/app/[pubSlug]/page.tsx`             | Publication 页面         |
| `src/app/[pubSlug]/[entrySlug]/page.tsx` | 文档详情页               |
| `src/lib/wiki-api.ts`                    | API 客户端               |
| `src/lib/markdown.ts`                    | Markdown 渲染器          |
| `src/app/globals.css`                    | 全局样式、主题变量       |
| `next.config.ts`                         | Next.js 配置、API 代理   |
| `vitest.config.ts`                       | 测试配置                 |

---

## 11. 相关链接

- [Next.js SSG 文档](https://nextjs.org/docs/app/building-your-application/rendering/static-site-generation)
- [Next.js ISR 文档](https://nextjs.org/docs/app/building-your-application/data-fetching/incremental-static-regeneration)

---

## 12. 单实例 Catalog 与 Wiki 发布版本管理运维

> **架构依据**：[`035-the-knowledge-base.md` §15 单实例 Catalog 收敛（Phase 4）](../../concepts/subsystems/035-the-knowledge-base.md#15-单实例-catalog-收敛phase-4在-nm-之上叠加聚合根不变量)
> **关联 Issue**：[`issue.md` I-015](../../.agents/issue.md#I-015)
> **适用版本**：Phase 4（Migration 0007/0008）落地后
> **适用范围**：只管主站数据库里的 Catalog 与发布版本。线上站点的内容来自文件，不受本节操作影响，见 [`deployment.md` §3](./deployment.md#3-内容同步与发布)

### 12.1 不变量与日常巡检

每个 `app_name` 应当**至多** 1 个 active Catalog、每个 Catalog 应当**至多** 1 个 LIVE WikiPublication。任何破坏该不变量的写入应被 partial unique index 阻断。

**日常巡检 SQL**（建议加入 Grafana 或周报）：

```sql
-- 1. 检查 active Catalog 单例
SELECT app_name, COUNT(*) AS active_count
  FROM doc_catalogs
 WHERE is_archived = false
 GROUP BY app_name
HAVING COUNT(*) > 1;
-- 期望：0 行

-- 2. 检查 LIVE Publication 单例
SELECT catalog_id, COUNT(*) AS live_count
  FROM wiki_publications
 WHERE status = 'LIVE'
 GROUP BY catalog_id
HAVING COUNT(*) > 1;
-- 期望：0 行

-- 3. tombstone 溯源完整性
SELECT id, app_name, slug, merged_into_id
  FROM doc_catalogs
 WHERE is_archived = true
   AND merged_into_id IS NULL;
-- 期望：0 行（所有 tombstone 必须有溯源指针）

-- 4. tombstone 链不应自引用
SELECT id FROM doc_catalogs WHERE merged_into_id = id;
-- 期望：0 行
```

异常告警阈值：以上任一查询返回 > 0 行，应立刻冻结 catalog 写入并人工核查。

### 12.2 Phase B Merge Runbook

> **风险等级**：高（涉及多 Catalog 子树嫁接、WikiPublication 重指向、JSONB rewrite）
> **回退性**：Phase B 声明 `DESTRUCTIVE_DOWNGRADE = true`，downgrade 不会反向拆分子树
> **执行窗口**：低峰窗口（建议工作日 02:00–04:00 UTC+8）

#### 12.2.1 前置检查（执行前）

```bash
# 1. 进入数据库
uv run python -c "from negentropy.db import get_engine; print(get_engine().url)"

# 2. 扫描嫁接后是否会超过 MAX_TREE_DEPTH=6
psql ${DATABASE_URL} -c "
WITH RECURSIVE tree(id, depth) AS (
  SELECT id, 1 FROM doc_catalog_entries WHERE parent_entry_id IS NULL
  UNION ALL
  SELECT c.id, t.depth + 1
    FROM doc_catalog_entries c JOIN tree t ON c.parent_entry_id = t.id
)
SELECT catalog_id, MAX(depth) AS max_depth
  FROM tree JOIN doc_catalog_entries USING (id)
 GROUP BY catalog_id;
"
# 任一 catalog max_depth >= 6 → 嫁接后 ≥ 7 → 中止迁移，人工降阶后再执行

# 3. 当前 active catalog 数量
psql ${DATABASE_URL} -c "
SELECT app_name, COUNT(*) FROM doc_catalogs
 WHERE is_archived = false GROUP BY app_name;
"

# 4. 文档总量基线（守恒断言用）
psql ${DATABASE_URL} -c "
SELECT
  (SELECT COUNT(*) FROM doc_catalog_entries) AS entries,
  (SELECT COUNT(DISTINCT document_id) FROM doc_catalog_documents) AS docs;
"
```

#### 12.2.2 强制备份（**严禁跳过**）

```bash
# 全库快照（与 AGENTS.md「数据迁移严禁删除现有数据」要求一致）
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
pg_dump ${DATABASE_URL} \
  --format=custom \
  --file=/backup/negentropy_pre_phase_b_${TIMESTAMP}.dump

# 校验快照可读
pg_restore --list /backup/negentropy_pre_phase_b_${TIMESTAMP}.dump | head -20
```

**RPO**: 0（迁移前零数据丢失容忍）
**RTO**: ≤ 30 分钟（按 100k 文档规模估算）

#### 12.2.3 执行迁移

```bash
# Phase A（仅加索引/列，幂等可重试）
uv run alembic upgrade 0007

# Phase B（数据合并，单次执行）
uv run alembic upgrade 0008
```

#### 12.2.4 守恒断言（迁移后立即执行）

```sql
-- 1. entries 总数守恒
SELECT COUNT(*) FROM doc_catalog_entries;
-- 与 12.2.1 步骤 4 entries 数值相等

-- 2. 不重复 document 数守恒
SELECT COUNT(DISTINCT document_id) FROM doc_catalog_documents;
-- 与 12.2.1 步骤 4 docs 数值相等

-- 3. partial unique index 生效
SELECT app_name, COUNT(*) FROM doc_catalogs
 WHERE is_archived = false GROUP BY app_name;
-- 每行 count 必须 = 1

-- 4. tombstone 溯源
SELECT id, app_name, merged_into_id FROM doc_catalogs
 WHERE is_archived = true AND merged_into_id IS NOT NULL;
```

任一断言失败 → **立刻 ROLLBACK 并从 12.2.2 快照恢复**：

```bash
pg_restore --clean --if-exists --dbname=${DATABASE_URL} \
  /backup/negentropy_pre_phase_b_${TIMESTAMP}.dump
```

#### 12.2.5 灰度与监控

| 阶段                 | 时间窗      | 观测指标                                                                    |
| -------------------- | ----------- | --------------------------------------------------------------------------- |
| Phase A 上线后       | T+0 ~ T+7d  | `catalog_create_total` 写入趋势；partial unique index 不应触发              |
| Phase B 执行后       | T+0 ~ T+24h | 守恒断言 4 项；前端 `/knowledge/catalog` 错误率；WikiPublication 渲染成功率 |
| Phase C 前端切换后   | T+0 ~ T+14d | `catalog_create_rejected_total`（防御 409）；`useAppCatalog` SWR 命中率     |
| Phase D 清理（可选） | T+30d 后    | 无新告警则可考虑 drop 6 周宽限期内未触发的 deprecated API                   |

### 12.3 WikiPublication 多版本与回退

Phase 4 仅约束 `status='LIVE'` 的 WikiPublication 单例化，**`ARCHIVED` 与 `SNAPSHOT` 不受限**——同 catalog 可保留任意多历史版本用于回退。

#### 12.3.1 查询历史版本

```sql
SELECT id, slug, version, status, published_at, archived_at
  FROM wiki_publications
 WHERE catalog_id = '<CATALOG_ID>'
 ORDER BY version DESC;
```

#### 12.3.2 回退操作（业务低峰执行）

```sql
BEGIN;

-- 1. 当前 LIVE 降级为 ARCHIVED
UPDATE wiki_publications
   SET status = 'ARCHIVED', archived_at = NOW()
 WHERE catalog_id = '<CATALOG_ID>' AND status = 'LIVE';

-- 2. 目标历史版本提升为 LIVE
UPDATE wiki_publications
   SET status = 'LIVE', archived_at = NULL
 WHERE id = '<TARGET_VERSION_ID>';

-- 3. 校验仍满足单例
SELECT COUNT(*) FROM wiki_publications
 WHERE catalog_id = '<CATALOG_ID>' AND status = 'LIVE';
-- 必须 = 1，否则 ROLLBACK

COMMIT;
```

这只改主站数据库里的状态，线上站点不会跟着变。要回滚线上站点，用推送前自动建的备份分支，见 [`deployment.md` §3.6](./deployment.md#36-内容刷新语义)。

### 12.4 故障应对

| 现象                          | 排查                    | 处置                                                                |
| ----------------------------- | ----------------------- | ------------------------------------------------------------------- |
| `POST /catalogs` 持续返回 409 | 旧客户端未升级          | 引导调用方迁移至 `POST /catalogs/ensure` 幂等接口；6 周宽限期后下线 |
| 守恒断言失败                  | Phase B 中途异常        | 立即从 12.2.2 快照 `pg_restore` 完整恢复                            |
| `useAppCatalog` 404           | active catalog 被误归档 | 临时 `UPDATE doc_catalogs SET is_archived=false WHERE id=?` + 复盘  |
| WikiPublication 无 LIVE       | 发布操作未提升新版本    | 按 12.3.2 回退到最近 ARCHIVED                                       |

---
