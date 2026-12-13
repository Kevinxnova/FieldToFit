# 架构与兼容边界

当前实现、验收证据和网站状态见[项目总览](../../FieldToFit-PM.md#reading-123)。[目录清单](repository.md)列出兼容模块。[资料契约](../product/data-contract.md)和[平台指南](../guides/platform.md)说明已审资料的来源和公开边界。

```text
来源与官方材料
    ↓ 每日发现 / 原文读取 / 整理队列
backend/knowledge → 事实、证据、版本、关系、历史与验证
    ├── /api/v1 → React 工作台
    └── /api/mcp → HTTP 客户端 / stdio 桥接

旧 tools / 新资料 / 日维护原文 → /admin 每日审阅 → 私密草稿 → 共享已发布集合
```

## 代码导航

| 目录 / 文件 | 责任 |
| --- | --- |
| backend/api/main.py | Flask 入口、静态页面、健康检查，以及仍保留的旧 API |
| backend/knowledge/api.py、mcp.py、mcp_contract.py | HTTP 与只读 MCP 入口。工具定义同时用于公开清单和部署检查 |
| backend/knowledge/reading.py、home_preview.py、platform_news.py | 从同一份已审数据生成首页和栏目投影，复用本次读取的校验结果 |
| backend/seo/for_you.py、templates/ | 双语无脚本页面及 React 首次读取的数据 |
| backend/knowledge/content_workspace.py、workspace_transactions.py、frontend/src/pages/ContentManagement.tsx | 私密草稿、日审、同源发布、图表与反馈管理、迁移和备份 |
| backend/knowledge/store.py、schema.sql | 当前资料、证据、关系和历史存储 |
| backend/knowledge/sources.py、paging.py、materials.py | 来源发现、分页进度和原文获取 |
| backend/knowledge/processing.py、models.py、daily.py | 整理队列、生成适配、每日处理 |
| backend/knowledge/tasks.py、task_plans.py、export.py | 原任务资料与导出；退出新主线，代码兼容保留，案例 pending |
| backend/knowledge/editorial.py、verification.py | 审核及受维护者审核的运行检查 |
| backend/db、scrapers、dedup、config.py、security.py | 共享数据库、采集、身份归并、配置与权限辅助 |
| backend/scheduler.py、mcp_stdio.py | 本地日调度入口与 stdio 桥接 |
| frontend/src/App.tsx、components/workspace/readingSections.ts、readingGroups.ts | 共用八个通用栏目定义，组织首页四组入口和目录。日报、技术报告及大模型演进保留各自路径 |
| frontend/src/pages/ForYouHome.tsx、ForAI.tsx、components/workspace/UnifiedLookup.tsx | 两个入口共享检索、选取和打包。按地址恢复查询、语言及阅读位置 |
| frontend/src/components/workspace/ScienceHandoff.tsx、api/reading.ts | 交接前按语言和修订复核研究及前作，保留引文和 MCP 续读参数 |
| frontend/src/pages、components/workspace、api/knowledge.ts | 当前页面、共用组件与知识库请求 |
| frontend/src/legacy | 旧策展页面、组件、请求、语言文案和 hook |
| api、vercel.json | 部署平台函数、路由与定时配置，原路径保留 |
| scripts | 分组后的安装、运行和维护脚本，旧入口兼容 |
| examples、tests | 可显式导入的材料、技术验收脚本和自动行为检查 |

## 新旧边界

旧策展后台仍依赖 `tools`、`issues`、人工推荐和 Newsletter。`backend/api/main.py`、`backend/db/queries.py`、classifier、translate、ai_recommend、daily_news、email 和 cron_tasks 等模块仍承担这条流程；本版把日常审阅迁入 /admin；旧发送和兼容 API 保留，旧 /admin/curation 前端跳转新工作台。

新知识库与旧流程共用部分采集和数据库设施。来源配置中也包含旧采集器适配。`api/cron*.py` 及对应 Vercel 定时项不能仅凭名称判定无用；本轮保留它们，后续取消或迁移需验证生产用途。

前端 `/discover`、`/daily-news` 兼容路由继续跳转，`/community` 直接展示社区页面。`/admin/curation` 进入统一内容管理的日审栏目。

## 数据与权限

新旧表在同一配置指定的 SQLite/Turso 数据库中。`FIELDTOFIT_DATA_DIR` 决定本地路径，默认 `data/fieldtofit.db`；根目录同名文件不会被自动合并。本次整理保留用户数据、配置、日志、`.git`、`.vercel` 与本机依赖。

公开读取可选 `FIELDTOFIT_READ_TOKEN`；维护接口使用独立管理员凭证；定时接口使用 `CRON_SECRET`；公开账户当前关闭。模型服务凭证只保存在服务器。

beta.2 已加入显式事务与失败回滚，并有模拟远程传输检查；生产 Turso 公开读取已验；生产维护事务、超时恢复和完整备份恢复仍待实测。运行脚本有清单、临时目录和超时控制，没有完整 CPU/内存/网络隔离；通用运行沙箱不在新平台范围。原技术记录保留，新的部署边界见 [REQ-O-03](../../FieldToFit-PM.md#req-15)。

## 版本与更新

应用版本来自 `backend/__init__.py`，健康接口和 MCP 使用同一版本。公开 HTTP 路径保留 `/api/v1`，MCP 协议版本由 `mcp_contract.py` 维护。

按[发布指南](../guides/releasing.md)运行 `python scripts/maintenance/release_metadata.py --write` 同步前端版本、双语 README 与站内日志，再执行 `python scripts/maintenance/check_repository.py`。

仓库检查器校验主 REQ、子 REQ 的编号归属、历史锚点及文档链接。需求统计以[项目总览](../../FieldToFit-PM.md)为准。
