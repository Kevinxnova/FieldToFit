# FieldToFit

[中文](README.md) | [English](README.en.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="frontend/public/brand/logo-horizontal-paper.svg">
  <img src="frontend/public/brand/logo-horizontal-ink.svg" alt="FieldToFit" width="600">
</picture>

**FIELD → FIT**

**FieldToFit 是人与 AI 共享的动态 AI 地图：看清已有方案，判断是否适配，选择正确的采用与构建路线。**

- **Field**：动态、论文、模型、工具、开源项目和开发资料组成的 AI 全景。
- **To**：持续跟踪、整理、比较、验证和筛选。
- **Fit**：结合用户的任务、条件与限制，判断什么真正适用。

[访问网站](https://fieldtofit.top) · [For you](https://fieldtofit.top/for-you) · [For your AI](https://fieldtofit.top/for-your-ai) · [FieldToFit 社区](https://fieldtofit.top/community)

<!-- section:overview -->
## FieldToFit 提供什么

面向研究者、工程师、研究生、学生及 AI 应用开发者。平台维护有出处的资料；你和自己的 AI 结合任务继续判断、采用与构建。

| 入口 | 提供什么 | 如何开始 |
| --- | --- | --- |
| For you | 今日动态、深入理解、持续关注、历史与探索四组内容 | 从首页检索动态、档案和已存原文。进入详情后，返回原来的筛选和阅读位置 |
| For your AI | 接入 AI、查找资料、深入分析、持续跟踪 | 用 MCP 接入自己的 AI，或下载资料包。科研详情可复制研究和已核实的前作，附出处、证据位置和适用边界 |
| FieldToFit 社区 | 共建介绍、开发者投稿及参与入口 | 提交项目、推荐资源、纠错，或参与开发 |

新版首页、统一检索和科研交接已于 2026 年 12 月 13 日部署到[正式站](https://fieldtofit.top/for-you)。[查看方案与验收记录](FieldToFit-PM.md#reading-123)。

资料每 **1 天**检查，发现值得发布的变化后整理、审核，再同步给人和 AI。事实、来源观点、编辑评价与实测结果分开，未知项明确保留。注册与同步尚未开放，AI 应用案例暂缓。

v1.15.0扩充[大模型专题](FieldToFit-PM.md#req-25)：2017—2026三张横向分支图、27条路线、93个节点与43条关系，新增2025—2026放大阅读、技术报告证据和型号采用标注；18题与本地已读记录保留。v1.15.0已部署；正式双语页面、HTTP与MCP版本已验，线上浏览器交互因连接超时待复验。见[本批验证](docs/validation/2026-10-22-evolution-atlas.md)。

v1.6.0 源码新增无需账号的本机关注清单及私有访问统计；浏览器与个人 AI 各自保存阅读进度，清单可导入导出。该功能批次已部署，范围和缺口见[本地与生产验收](docs/validation/2026-10-04-follow-traffic.md)。

<!-- section:release -->
## 当前版本与本版更新

<!-- current-version:start -->
**当前源码版本：[v1.24.0](CHANGELOG.md#v1.24.0)** · [fieldtofit-v1.24.0](https://github.com/Kevinxnova/FieldToFit/tree/fieldtofit-v1.24.0)
<!-- current-version:end -->

v1.24.0 已于 2026 年 12 月 14 日部署到正式站。查看[需求和测试计划](FieldToFit-PM.md#operations-124)、[上线验收](FieldToFit-PM.md#operations-124-live)与[网站运行版本](https://fieldtofit.top/api/health)。

<!-- latest-summary:start -->
- 私密晨报逐栏记录取材和送达情况，便于补查失败来源、识别重复事件和补送遗漏的科研等栏目。
- 日报核对证据、双语审稿与 PDF 校样，发布后对照中英文网页、接口、MCP 和 PDF。无行情时仍展示末栏商业动态。
- 后台编辑时可核对动态、报告、信息卡和档案的关联。模型图表可分别准备 AA 与 Arena 候选，保留人工审核。
- For your AI 双语直达页合并读取动态与档案，保留无脚本阅读内容。
<!-- latest-summary:end -->

REQ-23全站英文已正式上线v1.8.27：稳定 `/en` 地址、界面、119条动态、51项档案、5篇报告与可读历史、英文取材及双语审核；切换等待或失败不显示或导出上一语言资料。REQ-19／REQ-10差异处置沿用已上线行为，原公开内容、私密草稿及历史保留。实际验证与待验范围见[英文验收](docs/validation/2026-10-11-complete-english.md)，后续维护见[双语指南](docs/guides/english-content.md)。

[完整更新记录](CHANGELOG.md) · [项目管理总览：方案、开发、验证与网站状态](FieldToFit-PM.md)

<!-- section:ai -->
## 给你的 AI 使用

公开只读 MCP 地址：

```text
https://fieldtofit.top/api/mcp/curated
```

将地址添加到支持远程 HTTP MCP 的 AI 客户端。For your AI 已上线 Codex、Claude、OpenClaw、Pi 分步接入与首次提问，含官方说明和核对日期。连接后，让 AI 检索相关资料、读取出处、版本和已知限制，并结合你的任务继续工作。

`curated_lookup` 已上线：在同一 MCP 内检索近期动态、持续关注和可公开原文，按结果继续读取或打包；For your AI 提供同源搜索预览。本版继续提供同一 MCP 地址；正式服务能力可通过 `tools/list` 核对。

源码新增可选 `lang=en`：公开HTTP请求和MCP工具参数选择英文；省略时保持原中文默认。英文复制与下载使用同版正文，原始材料保留原语言。见[语言与审核契约](docs/guides/english-content.md)。

无需网站账户。客户端是否支持远程 MCP、如何填写配置，请参阅 [For your AI](https://fieldtofit.top/for-your-ai) 和[接入指南](docs/guides/ai-access.md)。协议验证不代表所有客户端均已完成实际验收。

<!-- section:community -->
## FieldToFit 社区

FieldToFit 正在逐步建设围绕 AI 应用的共建社区，维护持续更新、可追溯、人与 AI 都能使用的 **AI 应用资料库（AI Application Database）**。

我们整理值得关注的模型、工具、开发经验和开发者投稿项目，让已有成果更容易被发现、理解和采用。欢迎提交项目、推荐资源、补充资料，或参与测试、文档与功能开发，一起做出有意义的事情。

### 开发者投稿项目

**让你的项目，被更多人看见。** 个人和团队的 AI 应用、工具与开源项目，只要有可查看的原型、演示或代码，并能说明解决的问题，就可以投稿。也欢迎说明你需要的测试者、开发伙伴或文档协作。

通过 [GitHub Issue](https://github.com/Kevinxnova/FieldToFit/issues/new) 或 [fieldtofit@163.com](mailto:fieldtofit@163.com) 提交六项信息：**项目名称、项目介绍（解决的问题及面向的人）、项目入口、如何使用、开放情况、作者与提交者关系**。

维护者计划每周集中审核；提交不等于自动收录。GitHub Issue 公开，邮件本身不会直接公开；确认后的项目材料经审核同步至 For you 和 For your AI。也可用[社区页面](https://fieldtofit.top/community#submit-project)准备投稿草稿。

### 参与共建

- [提交开发者项目](https://fieldtofit.top/community#submit-project)：介绍成果，寻找使用者和开发伙伴。
- [推荐资源或纠错](https://fieldtofit.top/feedback)：补充资料，帮助内容保持准确。
- [参与 FieldToFit 开发](CONTRIBUTING.md)：从资料整理、测试、文档或功能开发开始。

<!-- section:local -->
## 本地运行

环境：Python 3.12 / 3.13、Node.js 20+。

```bash
git clone https://github.com/Kevinxnova/FieldToFit.git fieldtofit
cd fieldtofit
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
cd frontend
npm ci
cd ..
```

已有 `.env` 请保留。默认使用 SQLite；基础浏览不需要模型服务密钥。在两个终端分别启动：

```bash
./scripts/start-backend.sh
```

```bash
cd frontend
npm run dev
```

打开 [localhost:5173/for-you](http://localhost:5173/for-you)。新数据库为空，内容导入及审核见[平台指南](docs/guides/platform.md)。完整功能依赖后端服务，不能直接双击 HTML 使用。

<!-- section:docs -->
## 文档、贡献与许可

[文档导航](docs/README.md) · [REQ list](FieldToFit-PM.md) · [内容管理](docs/guides/management.md) · [部署](docs/guides/deployment.md) · [发布规则](docs/guides/releasing.md) · [贡献指南](CONTRIBUTING.md) · [安全报告](SECURITY.md)

源码采用 [MIT](LICENSE)；第三方资料遵循各自原始许可。[品牌素材说明](docs/guides/brand-assets.md)列出公开图片的范围。历史 Metis 资料位于[更新记录附录](CHANGELOG.md#附录metis-历史更新记录)和[历史目录](docs/archive/README.md)。
