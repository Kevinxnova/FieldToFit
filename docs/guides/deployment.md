# 部署与升级

正式站点为 https://fieldtofit.top，运行版本以 `/api/health` 为准。[2026-12-13 的部署记录](../validation/2026-12-13-model-landscape.md)采用香港 ECS 和 Caddy。下文保留 Vercel 与 Turso 的兼容配置。实际部署和验收状态见[项目总览](../../FieldToFit-PM.md#req-15)。

## 本地 SQLite 与单服务部署

按 [本地开发](local-development.md) 安装依赖，运行 `cd frontend && npm run build` 生成静态页面。Flask 会提供 `frontend/dist` 中的页面，默认地址为 `127.0.0.1:8000`。回到根目录，把实际浏览地址加入配置后启动：

```dotenv
FRONTEND_URL=http://127.0.0.1:8000
ALLOWED_ORIGINS=http://127.0.0.1:8000,http://localhost:5173
```

```bash
./scripts/start-backend.sh
```

默认允许的是开发前端的 5173 端口；直接浏览后端静态页面或改变端口时，也要同步 `ALLOWED_ORIGINS`。否则对比等带 Origin 的 POST 请求会被拒绝，页面能打开并不表示所有操作都可用。

运行所用数据库由配置决定：同时有 `TURSO_DATABASE_URL` 和 `TURSO_AUTH_TOKEN` 时使用远程 Turso；否则使用 `${FIELDTOFIT_DATA_DIR}/fieldtofit.db`，未指定目录时为仓库 `data/fieldtofit.db`。不会自动使用或合并根目录的同名数据库。

对外提供服务时配置 HTTPS 反向代理、`ALLOWED_ORIGINS` 和 `FRONTEND_URL`。管理访问使用 `ADMIN_PASSWORD`，定时 API 使用不同的 `CRON_SECRET`，可选的 `FIELDTOFIT_READ_TOKEN` 用于限制资料读取。

### 首页资源缓存与切换

发布包要包含同次构建的 `frontend/dist/index.html`、`backend/seo/client.html`、`frontend/dist/.vite/manifest.json`（隐藏目录）及清单内资源。Flask 只对清单中带内容指纹的 JS／CSS 返回一年 `immutable`。代理应透传响应头。旧构建没有清单时继续重新验证。固定名图片、HTML、接口和错误响应不使用此策略。

采用独立版本目录时，在仓库根目录执行以下操作。两个参数分别指向已核验的上一版和待切换版 `frontend/dist`，仅向待切换目录补齐缺少的文件。

```bash
python3 -m scripts.maintenance.retain_frontend_assets "$PREVIOUS_DIST" "$STAGED_DIST"
```

该[工具](../../scripts/maintenance/retain_frontend_assets.py)不覆盖同名文件。如果文件内容冲突应先核对构建。没有旧清单时只复制旧公开资源目录下符合打包命名的 JS／CSS。保留上一版完整目录供回退。切换后从旧标签页打开此前未访问的栏目，核对旧包可读，再用新浏览器检查新入口及缓存头。回退后核对原入口及脚本，保留已有数据库和内容撤回记录。

## 每日采集

```bash
source .venv/bin/activate
python -m backend.scheduler
```

上面执行一次；`--daemon` 会每 1 天再次执行。`scripts/scrape.sh` 是原路径兼容入口，具体实现位于 `scripts/runtime/collect.sh`。只安排一种本地调度方式，避免重复启动同一任务。

macOS 的 `scripts/setup-mac.sh` 会安装依赖、初始化配置指定的数据库，并写入 `~/Library/LaunchAgents` 服务定义。只有需要安装这些本机服务时才运行它；本次仓库整理没有安装或重装用户的系统服务。

## 容器配置

仓库保留 Dockerfile 与 compose.yaml，可通过 `docker compose up --build` 启动 web 和每日 collector，共用持久化卷。当前环境尚未实际构建容器，不能把配置存在当作容器验收通过。可选的技术验证依赖不在默认运行镜像内。

## Vercel 与 Turso 兼容配置

保留仓库根目录为部署入口。`vercel.json` 构建前端并映射 Python API，远程数据库和管理凭证放在平台环境变量中。前后端同源时留空 `VITE_API_URL`；分开时填写 API origin，不附加 `/api`，并允许对应的前端 origin。

v1.2.0 的 `vercel.json` 只登记 `/api/cron/platform` 一个每日定时任务，按新部署配置每天 UTC 22:30（北京时间次日 06:30）运行。旧 knowledge、scrape、daily-news、classify、digest 路由保留兼容，但没有登记为当前 Vercel 自动调度。部署前按 [兼容边界](../architecture/README.md) 核对需要的流程，再检查平台当前支持的时长和调度限制。

所有定时 API 都检查 `CRON_SECRET`；检查 `GET /api/health`、资料直达页面、来源状态和管理登录。新表会在初始化时创建。beta.2 已增加显式事务及失败回滚，并通过模拟远程传输的检查；v1.1.0 管理写入使用单次服务端原子事务并核对读集，已完成真实 Turso 草稿保存和原样图表发布；完整灾难恢复仍需独立演练。详见 [beta.2 验证](../archive/metis/validation/v1.1.0-beta.2-acceptance.md)。

## 从旧版本升级

1. 记录所用提交、配置的数据库类型/目录，以及现有调度入口；停止需要写入的服务后备份并验证可恢复性。
2. 更新源码和依赖，构建前端；先用隔离数据库检查本版，再安排实际升级。
3. 保留 `.env`、数据、日志和平台配置。不要用示例配置覆盖实际配置，也不要把根目录数据库直接覆盖到 data/。
4. 验证新工作台、`/admin/curation`、MCP 和原脚本入口；检查是否出现新字段或配置需求。

回滚时使用对应提交和相容的数据备份；v1.1.0 将动态、持续关注和图表原样迁入数据库，必须保留迁移后的发布数据，历史目录变化见 [beta.1 整理说明](../archive/metis/releases/v1.1.0-beta.1.md)，当前升级变化见 [FieldToFit v1.1.0 说明](../../CHANGELOG.md#v1.1.0)及[内容管理迁移指南](management.md)。

## 每日运行监控

本地 `python -m backend.scheduler` 与 Vercel `/api/cron/platform` 均调用 `backend.knowledge.platform_maintenance.run_daily`，负责已登记来源的更新与候选采集；不把待审内容自动发布。查看精选来源状态、采集日志及后台待审变化。具体操作与本地 AI 整理交接见[运行方案](operating-model.md)。

公开版本需保持 `FIELDTOFIT_PUBLIC_ACCOUNTS=0`。生产是否执行初始化由真实配置决定，不能为文档演示修改数据库；发布前确认已完成所需迁移。`CRON_SECRET`、数据库和管理凭据仅保存在部署环境。

每 1 天检查不代表每源均成功；连续 3 个真实日周期、故障恢复与至少一次每周复核须记录实际证据。实际已执行的维护和部署范围见[生产验收](../validation/2026-09-14-discovery.md)。

扩展采集采用三个有预算的工作单元，按北京时间自然日领取检查任务；超时与分页未完保留待处理状态。上线前后状态见[项目管理总览](../../FieldToFit-PM.md)，具体渠道与边界见[每日发现指南](discovery.md)。


## 全站访问次数

v1.5.11 的 REQ-17 首期提供公共页脚和两个新接口；2026-09-22 已完成正式迁移、真实 Turso 临时表原子事务及正式接口／双端页脚验收，连续三日待验，见[证据](../validation/2026-09-22-visits.md)。配置默认 `FIELDTOFIT_ANALYTICS_ENABLED=0`，不会因发布代码自动开始统计。

1. 先备份实际部署数据库；Turso 可使用既有 `remote_snapshot.py` 全库快照，四张 `fieldtofit_visit_*` 表须包含在备份中。凭据使用已有部署环境，不把本机临时验收数据库复制到生产。
2. 在注入正确数据库环境变量的部署环境运行 `python -m backend.analytics migrate`。它只增量创建四张统计表和索引，单次原子事务，不重置已有累计值；普通 `init_db()` 也包含这些表。该命令不自行加载 `.env`，必须先核对环境，避免误建空的本地库。
3. 发布代码并检查 `/api/analytics/total`：响应只含总数、起始／更新时间、状态及公开采集域名／开关；新库总数 0、起始日为空，页面显示「尚未开始统计」。`GET` 不增加次数，数据库缺表／失败时返回 503，页面显示暂不可用。
4. 正式环境设 `FIELDTOFIT_ANALYTICS_ENABLED=1`、`FIELDTOFIT_ANALYTICS_ORIGIN=https://fieldtofit.top`；预览环境保持关闭。要求浏览器、页面与 API 同源，前置代理须保留正确的 HTTPS 请求来源。第一个有效访问设置实际起始日；不要补造之前的网站访问量。启用后验证刷新、站内换页及两个标签页只增一次，第二浏览器增加一次；测试流量应使用独立环境，不往生产批量造数。
5. 最多每浏览器摘要每分钟 60 次、全站每分钟 1200 次上报；超限 429，不重试刷量。累计值永久保留，标识／请求去重键满 24 小时后在下次访问或现有每日 `platform_daily` 中清理，限流桶只保留当前与前一分钟。每日维护失败会记录类型，可运行 `python -m backend.analytics clean` 补清；没有自然访问且调度失败时不会承诺已完成清理。
6. 备份访问受原部署权限保护。统计表中的短期标识不应长期留在新备份：执行过期清理后再备份；历史备份按既有保留策略到期删除，恢复后先清理过期标识再启用采集。全库快照包含永久累计行，回滚应用代码不删除统计表、不清零计数。数据库恢复到旧快照可能丢失快照后的访问，须记录恢复时间和缺测，不能伪称完全连续。
7. 暂停采集仅改开关为 0；已有总数仍可读，显示暂停。故障和关闭期间不补算；正式站部署、真实 Turso 原子写入及连续 3 个自然日运行须另存证据。

生产验收时保留真实版本与数据库类型，不能把本地 SQLite 或模拟 Turso 协议测试写成线上验收。站长平台与搜索引擎提交属于 REQ-18，本批不执行。


## 搜索可读页面与独立详情

v1.5.12 源码实现 REQ-18-1 至 4，v1.5.13 修复发布配置并于 2026-09-23 完成正式验收，线上结果见[验收记录](../validation/2026-09-22-search.md)。没有新增数据库表、第三方脚本或付费服务；继续读取既有审核发布集合。现有标题、介绍与正文保持原样。

- 前端构建完成后，`frontend/scripts/copy-search-shell.mjs` 把包含当前资源哈希的 HTML 外壳复制到 `backend/seo/client.html`。这是忽略的构建产物，必须随每次前端构建重新生成；不可手工保留旧外壳。Vercel 的 Python 函数包含 `backend/seo/**`，非 API 页面转发至 Flask，静态资源仍由部署输出提供；Docker 使用相同共享文案及前端 dist。
- `.vercelignore` 的维护脚本排除项必须写成 `/scripts/`，只作用于仓库根目录。写成 `scripts/` 会同时排除上述前端构建脚本，导致远端构建失败。根路径和 `/index.html` 另由 Vercel 配置永久跳转到 `/for-you`，避免静态首页优先于 Flask 路由返回空壳。
- Flask 对主入口和 `/news/D-…`、`/watch/CW-…` 返回同源核心 HTML，浏览器继续使用原阅读组件。详情、站点地图及归并跳转均 `no-store`，不需要额外清缓存；新请求重新检查当前公开状态。旧 hash 不发给服务端，继续在原长页定位。
- 主入口保留标题，描述取现有介绍；详情标题及描述取已发布内容。正式 canonical 始终使用 `https://fieldtofit.top`。预览环境／非正式 Host 返回 noindex，预览 robots 禁止抓取；管理、个人页面、非搜索 API 与错误页不索引，私密接口仍须认证。
- sitemap 从当前公开集合实时生成；v1.5.15 将公开集合、归并别名和修改日期放在同一只读事务中，Turso 只需一次远程往返，复用原公开校验而不加载无关维护状态。`lastmod` 仅用公开内容变化对应的发布历史时间，不使用来源探活、迁移或草稿更新时间；静态入口及没有可靠发布历史的内容省略此项。仅核验种子日期不能当作真实修改日期。
- 正式部署验收须检查匿名 HTML、MCP/API 同源、全部 sitemap URL 的 200／canonical、404／归并／下架、生产与预览 robots、静态资源可用及访问计数连续性。不要为验收改写线上内容或制造访问量。生产回滚可用先前应用版本，保留全部内容与累计访问数据。
- 技术上线后再使用所有者账号办理 Google Search Console、Bing Webmaster Tools 和百度搜索资源平台验证。优先利用平台支持的 DNS 验证；以各平台实际开放权限提交 sitemap，分别记录回执、抓取及索引状态。此代码批次没有自动提交功能或监控任务，不把技术验收写成已收录。

### 向搜索平台提交

统一站点地图地址为 `https://fieldtofit.top/sitemap.xml`。其中只列出当前公开页面，之后发布或下架内容会自动更新，无需逐条维护地图。

1. **Google**：在 [Search Console](https://search.google.com/search-console) 添加「网域」资源 `fieldtofit.top`，按页面生成的记录在域名 DNS 服务商处新增 TXT，再回平台验证。验证通过后进入「站点地图」，提交上述完整地址，并保留验证记录。[所有权验证说明](https://support.google.com/webmasters/answer/9008080?hl=en)；[站点地图报告](https://support.google.com/webmasters/answer/7451001?hl=en)。
2. **Bing**：在 [Bing Webmaster Tools](https://www.bing.com/webmasters) 选择从 Google Search Console 导入，授权后只选择 FieldToFit；也可以手动添加并验证站点。在 Sitemaps 页面检查或提交同一地图，确认实际处理状态。[添加与验证说明](https://www2.bing.com/webmasters/help/add-and-verify-site-12184f8b)；[站点地图说明](https://www2.bing.com/webmasters/help/sitemaps-3b5cf6ed)。
3. **百度**：在[百度搜索资源平台](https://ziyuan.baidu.com/)单独添加并验证 `https://fieldtofit.top`，进入「普通收录」，按账号可用方式提交公开网址。若后台开放 sitemap，再提交同一地图；普通站点不能假定拥有 sitemap 权限，参见[官方权限表](https://ziyuan.baidu.com/viptools)。

分别保存验证状态、提交时间、地图处理结果和索引报告；账号登录和 DNS 验证依赖所有者实际账号。2026-09-23 Google 域名 TXT 已在权威及公共 DNS 核验，所有者已提交地图并完成实际网址测试；地图报告仍显示无法抓取，成功读取待复验。Bing／百度验证与提交尚未执行。提交后由各平台决定抓取和收录，不能将「已提交」写成「已收录」。

## v1.6.0 详细统计的增量迁移

沿用现有数据库与凭据，在维护窗口运行 `python -m backend.analytics migrate`。迁移只新增独立统计表，不重置累计访问、不改内容表；新建数据库也包含这些表。旧 `/api/analytics/visit` 和只读总数接口保留。`FIELDTOFIT_ANALYTICS_ENABLED=1` 及匹配的正式 `FIELDTOFIT_ANALYTICS_ORIGIN` 仍是总开关；`FIELDTOFIT_ANALYTICS_DETAILS=0` 可单独停用详细采集并退回原计数。未迁移或故障时采集失败不影响阅读。

`FIELDTOFIT_ANALYTICS_REQUIRE_CONSENT=1` 时须用户主动同意才发送详细事件。`FIELDTOFIT_ANALYTICS_CAMPAIGNS` 是逗号分隔的推广代号白名单，仅接受字母、数字、横线、下划线且单项最多 40 字符；未知 UTM 不保存。DNT/GPC、管理身份及已知机器人仍排除。无存储时只记匿名 PV，不估算 UV、会话和复访。

`python -m backend.analytics clean` 沿用既有维护入口，清理 90 天事件／标识、超过 13 个月的日汇总及原短期会话。含统计明细的备份同样限制在 90 天内；运维须按存储提供方实际备份保留设置执行，代码清理不代表外部备份已删除。累计访问永久保留。后台 `/admin?section=statistics` 与汇总 CSV 复用管理认证，输出聚合数据，不提供访客明细。

UV 是区间去重浏览器数；跨午夜的活跃会话不拆分。内容被看见按介绍区域至少一半可见连续一秒计，同一会话、同一内容去重。复制、导出、原文成功读取和网页到 MCP 的测试分别记录；网页服务测试不代表个人 AI 已连接。实际 AI 客户端连接成功没有可信回执时保持未测，不从复制量推断。启用前、失败和停采期间不补造流量。生产数据库迁移和连续三日真实运行须另记实际验收。


### v1.6.0 最终上传注意事项

2026-10-04生产副本迁移、真实配图和本地production构建已验，见[部署前证据](../validation/2026-10-04-follow-traffic.md#media-predeploy)。本机macOS的Vercel构建含平台专属Python依赖，部署时上传源码并由云端重建，不使用本机 `--prebuilt`。上传排除 `.vercel_python_packages/`、测试专用 `pyproject.toml`、私密output、数据库和环境文件；后者继续由平台提供。D-72配图已存入正式内容集合，旧v1.5.24应用不输出该字段，v1.6.0部署后核对实际图片、出处与放大；无需再次发布同一配图修订。

2026-10-04本批已按上述方式完成生产备份、5张新增统计表迁移及云端源码部署；健康与MCP均为v1.6.0，D-72配图、双端阅读／关注及私有报表已验，见[生产验收](../validation/2026-10-04-follow-traffic.md#production-deployment)。连续三日真实运行仍待验。
