# FieldToFit 更新记录

## Unreleased · 待发布

后续计划见 [REQ list](FieldToFit-PM.md)，尚未完成的计划不记为已发布变化。

<a id="v1.25.2"></a>
## v1.25.2 · abc 猜想的形式化命题与独立核验图解 · 2026-12-15
<!-- site-deployed:2026-12-15 -->
<!-- release-tag:unpublished -->
<!-- public-title:en: Independent checks of formal statements about the abc conjecture -->
<!-- release-summary:zh:start -->
- 用 1 + 8 = 9 展示如何从 72 的质因数分解得到根基 6。
- 并列展示 OpenAI 的四组 Lean 命题在独立核验中的结果。
- 区分经典命题的检查结果与四项扩展的两处比对差异，标出核验所用的代码版本。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Work through 1 + 8 = 9 to see why the radical of 72 is 6.
- Compare the results of independent checks on four groups of Lean statements from OpenAI.
- Distinguish the classical result from two comparator failures in the four-term extension and identify the code revision tested.
<!-- release-summary:en:end -->

对应 REQ-27-2 和 REQ-27-4，新增一张双语科研图，沿用原有详情与审核流程，无接口变化或数据迁移。图中结果取自 [Andrew Sutherland 的核验表](https://math.mit.edu/~drew/abc/)。本站复核了示例和来源，未重跑 Lean。

<a id="v1.25.1"></a>
## v1.25.1 · 智能体团队实验图解与共享额度信息卡 · 2026-12-15
<!-- site-deployed:2026-12-15 -->
<!-- v1.25.1 已上站，源码标签仅在本地。 -->
<!-- public-title:en: Agent team experiments and shared usage limits -->
<!-- release-summary:zh:start -->
- 为 Anthropic 智能体团队研究重绘三张图，分别说明时间预算、同一得分下的速度与输出量，以及长任务的统计口径。
- 补充 ChatGPT 与 Codex 共享额度的中英文信息卡，标明 Instant 文字回复的适用条件与原始公告日期。
- 分享图的二维码分别指向中英文动态详情，可从图片直接查阅来源及采用限制。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Three charts illustrate the time budget, speed and output at matched scores, and the definition of long tasks in Anthropic’s agent team study.
- Chinese and English cards explain the shared ChatGPT and Codex allowance, the Instant text exception and the original announcement date.
- Each QR code leads to the corresponding language version of the story for sources and usage conditions.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22-8、REQ-26。保留旧卡与历史报告的链接，无数据迁移或公开协议变动。[正式站版本与验收记录](FieldToFit-PM.md#brief-2026-12-15)列出首页进出名单与实际交付时间。

<a id="v1.25.0"></a>
## v1.25.0 · 首页首屏阅读与资源加载 · 2026-12-14
<!-- site-deployed:2026-12-14 -->
<!-- public-title:en: Reading the homepage while it loads -->
<!-- release-summary:zh:start -->
- 首页在脚本加载前提供首条日报重点或近期精选的直接链接，保留期次与来源页面。手机端压缩横幅和入口间距。
- 中文首页按需载入英文词库和其他页面。优先显示静态首图，动效、技术演进专题与图表在需要时加载。
- 合并公开内容版本查询，减少重复的统计配置请求，复访时复用带内容指纹的脚本和样式。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Open the lead story from the dated daily edition or recent highlights before scripts finish loading. The mobile banner and navigation take up less space.
- Load the English catalog and other pages on demand from the Chinese homepage. Show the poster first and load animation, the evolution atlas and charts when needed.
- Batch publication checks, share traffic configuration requests and reuse fingerprinted scripts and styles on repeat visits.
<!-- release-summary:en:end -->

对应 [REQ-6-38 至 40、REQ-15-12 至 14](FieldToFit-PM.md#home-125-req)。[正式站复测](FieldToFit-PM.md#home-125-live)中，80 次打开首页均保留首条标题，公网首访仍未达到 3 秒可读、5 秒可操作的目标。另见[旧版基线](FieldToFit-PM.md#home-125-baseline)与[本地验收](FieldToFit-PM.md#home-125-results)。沿用公开 HTTP、MCP、双语审核及撤回规则，无数据库迁移。切换版本时保留旧构建资源，可恢复前一版应用及其资源清单。

<a id="v1.24.2"></a>
## v1.24.2 · 页面测试前构建并核对网页入口 · 2026-12-14
<!-- site-deployed:2026-12-14 -->
<!-- public-title:en: Build and verify the web entry page before testing -->
<!-- release-summary:zh:start -->
- 后端测试在独立环境中构建前端，避免因缺少网页入口而返回 503。
- 运行页面测试前，检查入口文件非空，并核对前端和后端使用的 HTML 是否一致。
- 更新本地验证步骤，让首次检出源码的开发者也能按相同顺序运行测试。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Build the frontend in the Python test environment so a missing entry page no longer causes HTTP 503 responses.
- Check that the entry page is nonempty and that the frontend and backend HTML files match before running page tests.
- Update the local setup guide so a fresh checkout follows the same test sequence.
<!-- release-summary:en:end -->

对应 [REQ-15-10、REQ-15-8 与验收记录](FieldToFit-PM.md#ci-1242)。保留完整测试范围。后端任务增加一次前端依赖安装与构建，公开页面、接口、数据及调度规则保持兼容，无需数据库迁移，可回退至 v1.24.1。

<a id="v1.24.1"></a>
## v1.24.1 · Claude Code 恢复操作与两项研究图解 · 2026-12-14
<!-- site-deployed:2026-12-14 -->
<!-- public-title:en: Claude Code recovery and illustrated AI research -->
<!-- release-summary:zh:start -->
- 新增 Claude Code 中英文分享图，区分撤销清空桌面对话与续跑中断的工作流。
- 用三张图解释 AI 研发反馈、216 种情景的分母和历史增速估计对结果的影响。
- 图解 FunSearch 八维帽集，核验公开的 512 个点及全部 130,816 对点。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add bilingual cards on undoing a cleared desktop chat and resuming a Claude Code workflow.
- Illustrate research feedback, the denominator across 216 scenarios and sensitivity to historical growth estimates.
- Show how to check the FunSearch cap set using all 130,816 pairs of its 512 public points.
<!-- release-summary:en:end -->

对应 REQ-6、REQ-22 及科研栏目。沿用原内容接口与图片登记规则，无数据迁移。两个分享图二维码已解码，公开点集中没有三点共线。

<a id="v1.24.0"></a>
## v1.24.0 · 逐栏核对晨报与双语发布回读 · 2026-12-14
<!-- site-deployed:2026-12-14 -->
<!-- public-title:en: Section checks for morning briefs and bilingual publication verification -->
<!-- release-summary:zh:start -->
- 私密晨报逐栏记录取材和送达情况，便于补查失败来源、识别重复事件和补送遗漏的科研等栏目。
- 日报核对证据、双语审稿与 PDF 校样，发布后对照中英文网页、接口、MCP 和 PDF。无行情时仍展示末栏商业动态。
- 后台编辑时可核对动态、报告、信息卡和档案的关联。模型图表可分别准备 AA 与 Arena 候选，保留人工审核。
- For your AI 双语直达页合并读取动态与档案，保留无脚本阅读内容。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Track sourcing and delivery by section in private briefs. Recheck failed sources, spot repeats and resend missed sections such as research.
- Check evidence, bilingual review and PDF proofs for AI Daily. Compare both published languages across the website, API, MCP and PDFs. Business stories remain visible on days without market data.
- Review links between news, reports, cards and profiles in the editor. Prepare AA and Arena chart candidates separately for human review.
- Load news and profiles together on both For your AI pages while preserving the content available without JavaScript.
<!-- release-summary:en:end -->

对应 [REQ-11-7、11-8、24-11、7-8、10-10、10-11、15-11、8-15](FieldToFit-PM.md#operations-124)。保留公开协议与现有数据，无数据库迁移。程序和静态资源可回退至 v1.23.0，保留发布、撤回和审核记录。2026-12-14 已部署至正式站，未调整生产定时任务或编辑授权。

[本地验收记录](FieldToFit-PM.md#operations-124-results)包含历史选题和双语事实回归、模拟出刊中断与恢复、隔离站编辑和发布回读、双语直达查询量及构建检查。示例导入显式使用指定的临时数据目录。[正式站验收](FieldToFit-PM.md#operations-124-live)记录了双语页面计时、首页数据对照、MCP 及静态文件校验。真实定时送达与外部来源可用性仍需另验。前端主包仍有体积警告。

<a id="v1.23.0"></a>
## v1.23.0 · 从跨栏目检索到科研资料交接 · 2026-12-13
<!-- site-deployed:2026-12-13 -->
<!-- public-title:en: Search across collections and share linked studies with your AI -->
<!-- release-summary:zh:start -->
- For you 首页按四个主题组织阅读目录，可直接检索动态、持续关注档案和已存原文。
- 从科研详情返回时保留学科与机构筛选。可将研究和已核实的前作连同出处、证据位置与限制交给自己的 AI。
- For your AI 提供接入、查找资料、深入分析和持续跟踪四个直达入口。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Browse four groups on For you and search developments, ongoing-watch profiles and stored sources from the homepage.
- Return to the same research filters after reading a study. Share it and its reviewed predecessor with sources, evidence locations and limitations.
- Jump directly to setup, search, analysis or ongoing tracking on For your AI.
<!-- release-summary:en:end -->

对应 [REQ-6-36、REQ-6-37、REQ-8-13、REQ-8-14、REQ-9-9、REQ-15-10](FieldToFit-PM.md#reading-123)。八个栏目共用导航与返回规则，两个入口都能返回原来的检索。新闻读取复用校验结果，部署检查按同一份定义核对 19 个精选工具。保留现有公开路径、工具和数据库，无数据迁移。回退程序与静态文件时保留发布和撤回记录。

[本地验证与性能对照](FieldToFit-PM.md#reading-123-results)涵盖双语页面、科研资料的 MCP 分段重读、浏览器回归、生产构建与仓库检查。主入口仍有体积警告，独立 Turso / MiniMax 集成测试及第三方 AI 客户端实机接入未执行。

2026-12-13 已部署至香港 ECS。[正式站验收](FieldToFit-PM.md#reading-123-live)记录了实际切换、回滚基线与公开接口核验。

<a id="v1.22.17"></a>
## v1.22.17 · Claude Duet 开放范围与 AI 访谈研究 · 2026-12-13
<!-- release-tag:unpublished -->
<!-- public-title:en: Claude Duet availability and economic experiences with AI -->
<!-- release-summary:zh:start -->
- 新增 Claude Duet 中英文分享图，列出地区、Team 启用日期及定时任务的确认条件。
- 据 Anthropic 访谈研究图 6 重绘两组经济影响叙述，分别注明个人经历与周围人经历的样本数。
- 图解 2024 年数学奥赛的人工形式化、系统证明搜索与人工评分，标明各题得分和用时条件。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add Chinese and English Claude Duet cards covering regional availability, Team activation and scheduled tasks.
- Redraw Figure 6 of Anthropic’s interview study with separate sample sizes for accounts about respondents and people around them.
- Illustrate formalization, proof search and grading for IMO 2024, including scores and timing conditions.
<!-- release-summary:en:end -->

对应 REQ-6 与 REQ-22。四张图片使用现有内容接口和阅读布局。

<a id="v1.22.16"></a>
## v1.22.16 · Nex N3 与 Beam 2.0 的评测记录 · 2026-12-13
<!-- release-tag:unpublished -->
<!-- public-title:en: Benchmark results for Nex N3 and the Beam 2.0 checkpoint -->
<!-- release-summary:zh:start -->
- 在缺项表中收录 Nex N3-Flash-Preview (max) 和 Beam 2.0 (Pre-RL Checkpoint)。两项均有评分，尚无每项评测任务成本。
- 更新 Nex-N2-Pro 的来源机构，保留原记录和日期。
- 同步 Artificial Analysis 对 GPT-6.2 Astra 五个配置的旧版本标记，保留原有 161 个图点和旗舰选择。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- List Nex N3-Flash-Preview (max) and Beam 2.0 (Pre-RL Checkpoint) under missing coordinates. Both have scores and neither has a reported cost per benchmark task.
- Update the source attribution for Nex-N2-Pro while retaining its record and date.
- Reflect the Artificial Analysis deprecation flags for five GPT-6.2 Astra configurations. Keep all 161 plotted points and the existing flagship selections.
<!-- release-summary:en:end -->

对应 REQ-7。沿用现有接口、计价单位及数据结构，无需迁移。Arena 保留上次完整审核的 99 个点。[核验记录](docs/validation/2026-12-13-model-landscape.md)

<a id="v1.22.15"></a>
## v1.22.15 · Dispatch 停用资料保存与 AI 请求能耗 · 2026-12-12
<!-- release-tag:unpublished -->
<!-- public-title:en: Saving Dispatch data and measuring AI inference resource use -->
<!-- release-summary:zh:start -->
- 为 Claude Cowork 的 Dispatch 停用说明增加中英文分享图，列明导出入口、组织限制和保存期限。
- 据 OpenAI 原报告表 1 重绘推理请求用电、现场用水与发电耗水的分布，保留统计量和单位。
- 两张分享图的二维码分别链接到对应语言的 D-469 详情。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add Chinese and English Dispatch retirement cards covering export options, organization policy and the retention window.
- Redraw Table 1 of OpenAI’s inference study with separate per-query electricity and water measures, units and distribution statistics.
- Link each share image to the matching language version of D-469 with a QR code.
<!-- release-summary:en:end -->

对应 REQ-6 与 REQ-22。新增三项静态资源，沿用现有内容接口。

<a id="v1.22.14"></a>
## v1.22.14 · GPT-6.3 Astra 与模型评测成本更新 · 2026-12-12
<!-- release-tag:unpublished -->
<!-- public-title:en: GPT-6.3 Astra and updated model benchmark costs -->
<!-- release-summary:zh:start -->
- 模型能力与价格图表新增 18 个可对比配置，Artificial Analysis 图表共显示 161 个点。
- OpenAI 旗舰选用 GPT-6.3 Astra Max，可对比包括 Persistent 在内的六种配置。
- 更新 30 个已有配置的每项评测任务成本，保留 Arena 已审核的 99 个点。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add 18 configurations to the Artificial Analysis chart for a total of 161 points.
- Select GPT-6.3 Astra Max as the OpenAI flagship and compare six configurations, including Persistent.
- Update the cost per benchmark task for 30 existing configurations and retain the 99 reviewed Arena points.
<!-- release-summary:en:end -->

对应 REQ-7。沿用现有接口、单位和数据结构，无需迁移。Arena 完整榜单读取受限，保留原审核日期。[核验记录](docs/validation/2026-12-12-model-landscape.md)

<a id="v1.22.13"></a>
## v1.22.13 · ChatGPT 定制礼品与 Agent 共享配额 · 2026-12-11
<!-- release-tag:unpublished -->
<!-- public-title:en: Custom gifts in ChatGPT and shared API quotas -->
<!-- release-summary:zh:start -->
- 增加 ChatGPT Images 美国定制礼品的中英文分享图。
- 分享图分别链接对应语言的卡片，列出合作方履约与地区限制。
- 图表对照五种共享配额条件下的紧急合并与代码审查结果。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add bilingual share images for custom gifts in ChatGPT Images in the US.
- Link each image to its language-specific card covering checkout and fulfillment.
- Compare timely merges and current-code reviews across five shared-quota conditions.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。

<a id="v1.22.12"></a>
## v1.22.12 · 编辑发布按变更条目写入 · 2026-12-10
<!-- release-tag:unpublished -->
<!-- public-title:en: Smaller editorial publication transactions -->
<!-- release-summary:zh:start -->
- 发布动态和档案时，只上传变更条目及审核后的顺序。
- 提交时核对集合修订，其他编辑先行发布会使旧预览失效。
- 卡片轮换、档案顺序和历史记录继续在同一事务中提交。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Upload changed news and profile entries together with their reviewed order.
- Check the collection revision at commit so a concurrent change invalidates the older preview.
- Commit card rotation, profile ordering and editorial history in the same transaction.
<!-- release-summary:en:end -->

对应内容审核与发布。远端读取公开集合时使用同一行的修订号进行并发校验。

<a id="v1.22.11"></a>
## v1.22.11 · ChatGPT 检验预约与 Nano Banana 3 图像编辑 · 2026-12-10
<!-- release-tag:unpublished -->
<!-- public-title:en: Lab appointments in ChatGPT and image editing with Nano Banana 3 -->
<!-- release-summary:zh:start -->
- 增加美国 ChatGPT 用户查询检验结果与预约时段的双语分享图。
- 二维码分别指向中英文原卡，便于核对开放条件。
- 重绘 Nano Banana 3 和 2.1 的三项图像编辑与生成评分。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add bilingual share images for finding appointments and reviewing lab results in ChatGPT.
- Link the QR codes to the corresponding language editions.
- Compare three image generation and editing scores for Nano Banana 3 and 2.1.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批增加已选分享图、报告重绘图及其清单，公开内容沿用原审批记录。

<a id="v1.22.10"></a>
## v1.22.10 · dot 邮件入口与社科研究产出 · 2026-12-09
<!-- release-tag:unpublished -->
<!-- public-title:en: Emailing a dot and research output in the social sciences -->
<!-- release-summary:zh:start -->
- 增加 dot 邮件权限的中英文分享图。
- 重绘编程助手获配组的项目与论文产出估计。
- 分享图二维码直达对应语言的原卡。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add bilingual cards for delegating tasks to a dot by email.
- Compare project starts and papers in the six-month coding-agent experiment.
- Link each share image to its language-specific card with a QR code.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批增加已选分享图、报告重绘图及其清单，公开内容沿用原审批记录。

<a id="v1.22.9"></a>
## v1.22.9 · Claude Tag 仓库只读卡与 HFE 可靠性评测 · 2026-12-08
<!-- release-tag:unpublished -->
<!-- public-title:en: Read-only Claude Tag access and HFE reliability -->
<!-- release-summary:zh:start -->
- 增加 Claude Tag 仓库只读权限的中英文分享图。
- 重绘 HFE 题组中五种可靠性指标的差异。
- 为两种语言的分享图登记内容指纹和校验值。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add bilingual cards for read-only GitHub repository access in Claude Tag.
- Chart five measures of reliability in the HFE benchmark.
- Register content revisions and checksums for both share images.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批增加已选分享图、报告重绘图及其清单，公开内容沿用原审批记录。

<a id="v1.22.8"></a>
## v1.22.8 · Qwen4 开放权重卡与 FLUNG 解码评测 · 2026-12-07
<!-- release-tag:unpublished -->
<!-- public-title:en: Qwen4 open weights and FLUNG decoding evaluation -->
<!-- release-summary:zh:start -->
- 增加 Qwen4 托管与自部署条件的中英文分享图。
- 用两张独立图表展示 FLUNG 的受控实验设计与并行解码收益、代价。
- 按卡片修订登记双语分享图的校验值。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add bilingual cards for managed and self-hosted Qwen4 inference.
- Chart FLUNG matched training and early stopping results.
- Register bilingual images with revision-specific checksums.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批增加已选分享图、报告重绘图及其清单，公开内容沿用原审批记录。

<a id="v1.22.7"></a>
## v1.22.7 · 输入建议分享卡与 Molmo 3 几何评测 · 2026-12-06
<!-- release-tag:unpublished -->
<!-- public-title:en: Composer predictions and Molmo 3 geometry evaluation -->
<!-- release-summary:zh:start -->
- 增加 ChatGPT Pro 输入建议与计量条件的中英文分享图。
- 展示两种模型在深度与表面法向估计上的阈值准确率。
- 单列二维点定位 F1，保留作者的原始量纲与出处。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add bilingual cards explaining when composer predictions count toward usage.
- Compare depth and surface normal threshold accuracy across two models.
- Show pointing F1 in a separate chart with the original unit and source.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批增加已选分享图、报告重绘图及其清单，公开内容沿用原审批记录。

<a id="v1.22.6"></a>
## v1.22.6 · 模型能力与价格周报 · 2026-12-06
<!-- release-tag:unpublished -->
<!-- public-title:en: December 6 model capabilities and pricing update -->
<!-- release-summary:zh:start -->
- AA 全量 777 个配置，本年 394 个，143 个可绘，251 个缺坐标或正成本。
- MiniMax-M4 成为 MiniMax 旗舰，GLM-5.4（Max）取得 AA 坐标。
- 更新 Google 标准费率及 12 月 15 日 Argon 路由切换说明。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Refresh all 777 AA configurations. Of 394 current-year entries, 143 are plotted and 251 lack coordinates or a positive cost.
- Select MiniMax-M4 as the MiniMax flagship and add the AA coordinates for GLM-5.4 (Max).
- Update Google's standard rates and the announced December 15 routing change for Argon.
<!-- release-summary:en:end -->

REQ-7 兼容内容更新，无迁移。见[核验记录](docs/validation/2026-12-06-model-landscape.md)。

<a id="v1.22.5"></a>
## v1.22.5 · Codex 云端对话与企业推理模型用量 · 2026-12-06
<!-- release-tag:unpublished -->
<!-- public-title:en: Codex cloud chats and enterprise reasoning usage -->
<!-- release-summary:zh:start -->
- 增加 Codex CLI 0.174.0 云端对话的双语分享图。
- 展示企业活跃用户每周推理请求与全部请求的变化。
- 对照 19 个部门的基准增益与前沿模型使用份额。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add bilingual Codex CLI 0.174.0 cloud chat cards.
- Chart weekly requests per active business user.
- Compare benchmark gains and frontier usage across 19 departments.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批仅更新公开展示资源及其清单。

<a id="v1.22.4"></a>
## v1.22.4 · 美国税款估算与实时翻译延迟 · 2026-12-04
<!-- release-tag:unpublished -->
<!-- public-title:en: US tax estimates and live translation latency -->
<!-- release-summary:zh:start -->
- 增加 ChatGPT 美国税款估算的双语分享图，说明使用范围和申报边界。
- 展示五套实时翻译系统开始说出译文所需的时间。
- 对照同一组系统的逐词延迟与翻译质量。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add bilingual Tax Checkup share images covering US eligibility and filing limits.
- Chart the time to first translated speech for five systems.
- Compare word-level lag and translation quality on the same benchmark.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批仅更新公开展示资源及其清单。

<a id="v1.22.3"></a>
## v1.22.3 · Wallet 资格更正与 dots 授权评测图解 · 2026-12-03
<!-- release-tag:unpublished -->
<!-- public-title:en: Wallet eligibility and dots authorization evaluations -->
<!-- release-summary:zh:start -->
- 更新 ChatGPT Wallet 中英文分享图，补充美国 Plus 用户资格及逐笔确认条件。
- 为 dots 系统卡重绘消费者和办公授权测试结果。
- 分享图二维码指向 D-347 的对应语言详情。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Update both Wallet share images with US Plus eligibility and purchase approval requirements.
- Illustrate consumer and workplace authorization evaluations in the dots system card.
- Share-image QR codes point to the corresponding language on D-347.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批仅更新公开展示资源及其清单。

<a id="v1.22.2"></a>
## v1.22.2 · Apple Watch 授权说明与 BaseRSI 视觉推理图解 · 2026-12-02
<!-- release-tag:unpublished -->
<!-- public-title:en: Apple Watch approvals and BaseRSI visual reasoning figures -->
<!-- release-summary:zh:start -->
- 登记 Claude for Apple Watch 中英文分享图，说明配对、独立联网与跨设备工具授权。
- 为 BaseRSI 报告重绘权重编辑流程与同分布、留出基准的平均准确率。
- 在分享图中嵌入对应语言的正式详情二维码。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register Chinese and English cards covering pairing, independent connectivity and tool approvals on Apple Watch.
- Illustrate the BaseRSI editing process and compare mean accuracy on in-distribution and held-out benchmarks.
- Link each QR code to the matching language edition of the card.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批仅更新公开展示资源及其清单。

<a id="v1.22.1"></a>
## v1.22.1 · Opus 4.8 更正卡与 DMTP 推理吞吐图解 · 2026-12-01
<!-- release-tag:unpublished -->
<!-- public-title:en: Opus 4.8 fast mode correction and DMTP serving figures -->
<!-- release-summary:zh:start -->
- 为 D-298 登记中英文更正图，说明快速模式移除后的两条迁移路径。
- 为 DMTP 报告绘制首个候选与并行续写的分工图。
- 按论文表 8 重绘五档并发下的长上下文服务吞吐。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register corrected Chinese and English images for D-298 covering both migration options after fast mode removal.
- Illustrate the division of work between the initial candidate and parallel continuation in DMTP.
- Redraw long-context serving throughput at five concurrency caps using the paper’s Table 8.
<!-- release-summary:en:end -->

对应 REQ-6-34、REQ-22。本批仅更新公开图片和资源登记。

<a id="v1.22.0"></a>
## v1.22.0 · AI科学研究专题与 Agent 续读 · 2026-11-30
<!-- public-title:en: AI science research and agent checkpoints -->
<!-- release-summary:zh:start -->
- For you 在技术报告精选&分析后展示最近三条已审研究，完整专题支持学科和机构筛选。
- 研究详情提供分工、方法、验证、适用条件、原始证据和已核实的前作。
- For your AI 提供近七日简报、前作追溯和增量跟踪，Agent 可按专题接收新增、更正与撤回。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- For you previews the three latest reviewed studies after selected technical reports. Filter the full timeline by discipline and institution.
- Study details explain contributions, methods, verification and limitations, with links to original evidence and reviewed predecessors.
- For your AI offers weekly research briefs, predecessor lookup and incremental tracking of additions, corrections and withdrawals.
<!-- release-summary:en:end -->

[REQ-27 与验收](FieldToFit-PM.md#req-27)。专题复用现有新闻修订、审核与只读 MCP，新增可选参数，无数据库迁移。首批科研内容按选题逐项审批。

<a id="v1.21.6"></a>
## v1.21.6 · Qwen 预览退役更正与 Copilot 使用研究配图 · 2026-11-30
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-30 -->
<!-- public-title:en: Qwen preview retirement correction and Copilot research figure -->
<!-- release-summary:zh:start -->
- 登记 Qwen4-Max 预览退役更正卡的双语分享图。
- 更新分享图对应的卡片修订与文件指纹。
- 增加 Copilot 使用频率与拉取请求数的研究图解。
- 为大型原子发布批次延长上传时限，继续使用原修订核对与单事务提交。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register corrected bilingual share images for Qwen4-Max Preview retirement.
- Associate both image hashes with the revised card.
- Add a chart of Copilot use and pull request counts.
- Allow longer uploads for atomic publication batches while preserving revision checks and a single commit.
<!-- release-summary:en:end -->

<a id="v1.21.5"></a>
## v1.21.5 · AA v5.0.2 与 GLM-5.4 旗舰更新 · 2026-11-30
<!-- release-tag:unpublished -->
<!-- public-title:en: AA v5.0.2 and the GLM-5.4 flagship -->
<!-- release-summary:zh:start -->
- 更新 AA 全量 769 个来源配置：2026 年 386 个，137 可绘、249 缺坐标；保留 Arena 已审快照与真实日期。
- 标明 v5.0.2 重新评分口径，保留 GLM-5.3-Flash 更名配置的原链接。
- 旗舰系列更新为 GLM-5.4，未收录的坐标不借用旧型号；明确 Google 优惠价与 12 月 1 日参考价差异。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Refresh all 769 AA source configurations: 386 released in 2026, with 137 plotted and 249 missing coordinates; retain the reviewed Arena snapshot and its dates.
- Explain v5.0.2 regrading and preserve the existing identifier for the renamed GLM-5.3-Flash configuration.
- Select GLM-5.4 as the flagship without borrowing older-model coordinates, and distinguish Google's introductory pricing from December 1 reference rates.
<!-- release-summary:en:end -->

REQ-7 兼容内容与导入维护 patch；自 v1.21.0 后累计修改仍属内容、资源与兼容修复，未新增模块或主要流程，无迁移。本批本地准备，正式站点返回 402／DEPLOYMENT_DISABLED，部署与线上验收尚未完成。实际检查见[验收](docs/validation/2026-11-30-model-landscape.md)。

<a id="v1.21.4"></a>
## v1.21.4 · Claude 企业报表分享图与 GPT 对话回放图解 · 2026-11-28
<!-- release-tag:unpublished -->
<!-- public-title:en: Enterprise Analytics share images and ChatGPT replay scores -->
<!-- release-summary:zh:start -->
- 增加 Claude 企业统计重算日期的中英文分享图。
- 登记双语卡片修订与图片指纹。
- 加入GPT 聊天模型对话回放得分的原创图解。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add Chinese and English share images for Claude enterprise reporting cutoffs.
- Register both image hashes against the reviewed card revision.
- Add a diagram of ChatGPT conversation replay scores.
<!-- release-summary:en:end -->

<a id="v1.21.3"></a>
## v1.21.3 · Claude 连接器分享图与量子程序验证图解 · 2026-11-27
<!-- release-tag:unpublished -->
<!-- public-title:en: Claude connector share images and a quantum verification diagram -->
<!-- release-summary:zh:start -->
- 增加 Claude 连接器文件传输的中英文分享图。
- 登记双语卡片修订与图片指纹。
- 加入量子程序证明流程与两种成本指标的原创图解。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add Chinese and English share images for Claude connector file transfers.
- Register both image hashes against the reviewed card revision.
- Add a diagram of quantum program verification and two separate cost metrics.
<!-- release-summary:en:end -->

<a id="v1.21.2"></a>
## v1.21.2 · Claude Code 分享图与两篇报告图解 · 2026-11-26
<!-- release-tag:unpublished -->
<!-- public-title:en: Claude Code share images and research figures -->
<!-- release-summary:zh:start -->
- 为 Claude Code 2.1.332 的服务器技能说明登记中英文分享图。
- 加入 Liquid AI 的 d1.2 置信度校准误差对比图。
- 为 Anthropic 的黑洞理论研究绘制两条验证路径的对照图。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register both language editions of the Claude Code server skills card.
- Add a comparison of calibration errors for Liquid AI’s d1.2 evaluation.
- Illustrate the two verification paths in Anthropic’s black-hole physics research.
<!-- release-summary:en:end -->

<a id="v1.21.1"></a>
## v1.21.1 · 阅读动效与资料包字数兼容 · 2026-11-25
<!-- public-title:en: Reading interactions and source package limits -->
<!-- release-summary:zh:start -->
- 更新日志就地展开，手机「更多」可在开合途中反向，键盘焦点随操作归位。
- 筛选切换时保留并标明上一组结果；对比选满四项时就地提示。
- 恢复 MCP 原文资料包的字数上限参数，超出预算的原文可以续读。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Expand release notes in place and reverse the mobile More panel while keeping keyboard focus.
- Keep labeled results during filter changes and see the four-item comparison limit beside the action.
- Set a character budget on MCP source packages and continue reading beyond that budget.
<!-- release-summary:en:end -->

本批接续已验收的 v1.21.0。MCP 的 curated_bundle 继续按原有 max_characters 字段限制原文字数，分页工具保留各自的参数检查。无数据库迁移。[实施和验证](FieldToFit-PM.md#reading-motion)。

<a id="v1.21.0"></a>
## v1.21.0 · 阅读、检索与操作反馈 · 2026-11-25
<!-- release-tag:unpublished -->
<!-- public-title:en: Reading, search and action feedback -->
<!-- release-summary:zh:start -->
- 更新日志说明在原位展开与收起，手机「更多」从底栏进入，支持键盘和减少动态效果。
- 切换检索条件时标明仍可阅读的上一组结果，临时失败可重试，权限失效时清除旧资料。
- 对比已满四项时在当前操作旁提示移除一项，保留现有选择。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Expand release notes in place and open More from the mobile navigation bar, with keyboard and reduced-motion support.
- Read the labeled previous results while changing search filters, retry a temporary failure, and clear previous materials when access expires.
- See the four-item limit beside the comparison action and keep the existing selection.
<!-- release-summary:en:end -->

范围与本地验收见[REQ-6-35](FieldToFit-PM.md#reading-motion)。公开接口与数据库兼容，无迁移。

<a id="v1.20.18"></a>
## v1.20.18 · Claude Ship 与 Opus 4.5 分享图 · 2026-11-25
<!-- site-deployed:2026-11-25 -->
<!-- public-title:en: Claude Ship and Opus 4.5 share images -->
<!-- release-summary:zh:start -->
- 为 Claude Ship 的 PR 审查、修复与策略审批说明登记中英文分享图。
- 为 Claude API 的 Opus 4.5 退役说明登记两种语言的迁移提醒图。
- 每张图关联原事件和相应语言的卡片详情，扫码即可打开对应页面。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register Chinese and English share images for the Claude Ship review and approval guide.
- Register both language editions of the Claude API Opus 4.5 migration notice.
- Link each QR code to its event and language-specific card detail.
<!-- release-summary:en:end -->

<a id="v1.20.17"></a>
## v1.20.17 · Inkling 本地运行与 Git 并发读写配图 · 2026-11-22
<!-- release-tag:unpublished -->
<!-- public-title:en: Inkling local inference and Git concurrency illustrations -->
<!-- release-summary:zh:start -->
- 为 Inkling 2 Mini 配置卡提供经核对的中英文分享图。
- 新增 Inkling 中间层重复计算图，区分权重层和实际运算次数。
- 新增 Pando 写入与读取路径图，展示对象包和区域缓存的作用。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add reviewed bilingual share images for the Inkling 2 Mini hardware guide.
- Illustrate weight sharing and repeated layer applications in Inkling.
- Show the write and fetch paths through Pando and its regional caches.
<!-- release-summary:en:end -->

<a id="v1.20.16"></a>
## v1.20.16 · Neon 与 Inkling Mini 模型快照 · 2026-11-22
<!-- release-tag:unpublished -->
<!-- public-title:en: Neon and Inkling Mini model snapshot -->
<!-- release-summary:zh:start -->
- 新增 Gemini 4 Neon 四档推理配置与 Inkling 2 Mini；AA 本年381配置中135个可绘、246个缺项。
- 明确区分 AA 任务成本与 Google 当前优惠 API 单价，保留真实缺项和 Arena 原审核日期。
- 补充 Neon 与 Inkling Mini 输入、缓存和输出价格，旗舰系列保持不变。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add four Gemini 4 Neon reasoning configurations and Inkling 2 Mini; 135 of 381 current-year AA configurations are plotted and 246 remain incomplete.
- Distinguish AA task costs from Google's current introductory API rates; preserve missing values and Arena's original review date.
- Include Neon and Inkling Mini input, cached-input and output rates while retaining the flagship selections.
<!-- release-summary:en:end -->

REQ-7-2／3／4／5兼容数据维护，保留v1.20.15资源，无迁移。AA公开评测元数据改用href标识，导入器同时兼容原slug并保持未知版本拒绝。新补录的K2 Horizon 32B保留9月发布日期，缺成本不绘点；Gemma 4 E4B成本缺失后移入缺项。

价格核对2026-11-22：[Google标准API价格](https://aistudio.google.com/docs/pricing)中Carbon／Argon每百万输入／缓存／输出token为2／0.10／10美元，有效至11月30日，12月1日起4／0.20／20美元；AA已使用后者参考价，任务成本不等于当前API账单。[Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)为3／0.15／15美元、1M共享上下文。[Inkling Mini](https://thinkingmachines.ai/news/inkling-2-mini/)于11月20日开放权重，[Tinker采样价格](https://tinker-docs.thinkingmachines.ai/tinker/models/models_and_pricing/)为0.15／0.015／0.50美元，训练上限和采样上下文分开。

GPT-Live-1.1的[11月19日API开放](https://developers.openai.com/api/docs/changelog)与10月ChatGPT首发分开；[活跃0.05美元/分钟、WebRTC暂停推理待机0.02美元/分钟](https://developers.openai.com/api/docs/models/gpt-live-1.1)，后端模型及工具另计。复用已有Neon动态D-372及OpenAI档案，不重复创建日报事件。实际验证见[验收](docs/validation/2026-11-22-model-landscape.md)。

<a id="v1.20.15"></a>
## v1.20.15 · 11 月 21 日报告与信息卡配图 · 2026-11-21
<!-- release-tag:unpublished -->
<!-- public-title:en: November 21 report and information card illustrations -->
<!-- release-summary:zh:start -->
- 新增 MedChemBench 分项得分图，显示论文报告的 95% 区间。
- 新增 Performance Factory 性能回退调查及恢复验收流程图。
- 为 Claude 组织桌面授权说明和 DeepSeek 调用计费更正提供经复核的中英文分享图。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add MedChemBench component scores with their reported 95% intervals.
- Illustrate investigation and recovery verification in Performance Factory.
- Provide reviewed bilingual share images for Claude desktop authorization and corrected DeepSeek billing guidance.
<!-- release-summary:en:end -->

<a id="v1.20.14"></a>
## v1.20.14 · 日报按行情刊载范围出刊 · 2026-11-20
<!-- release-tag:unpublished -->
<!-- public-title:en: Daily editions publish only cleared market quotations -->
<!-- release-summary:zh:start -->
- 日报逐只省略未获刊载许可的行情，整期无可刊行情时隐藏股市栏目。
- 网站、公开接口和中英文 PDF 使用同一份可刊名单。
- 私密复核记录按证券保存省略原因和来源条款。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Omit quotations without publication clearance and hide the markets section when none can run.
- Use the same eligible securities in the website, public API and bilingual PDFs.
- Record the source terms and reason for each omitted security in the private review.
<!-- release-summary:en:end -->

REQ-24-12 兼容补丁。旧期快照、数据库及发布日程沿用原有格式。

<a id="v1.20.13"></a>
## v1.20.13 · 后台请求费用卡的双语核对日期 · 2026-11-20
<!-- release-tag:unpublished -->
<!-- public-title:en: Bilingual verification dates on the background pricing card -->
<!-- release-summary:zh:start -->
- 中英文分享图均显示 2026-11-20 为官方来源核对日期。
- 卡片区分首响应目标和整项工作的完成时间。
- 分享图保留同模型、相同计费 token 数量的比较条件。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Display the source check date as 2026-11-20 in both languages.
- Distinguish the initial response target from end-to-end task duration.
- Keep model and billed token usage fixed in the shareable pricing comparison.
<!-- release-summary:en:end -->

<a id="v1.20.12"></a>
## v1.20.12 · 后台完成窗口分享图及两篇 OpenAI 研究配图 · 2026-11-20
<!-- release-tag:unpublished -->
<!-- public-title:en: Background completion windows and figures for two OpenAI studies -->
<!-- release-summary:zh:start -->
- 登记后台请求费用卡的中英文配图。
- 用三张图展示科研任务的独立完成率及芯片计算单元面积变化。
- 明确报告标题和分点首句的写法，要求点明研究主体、具体任务及主要发现。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register bilingual background pricing card images.
- Chart independent completion by task and estimated area savings in two chip blocks.
- Specify how report headlines and findings identify the actor, task and observed result.
<!-- release-summary:en:end -->

REQ-6／REQ-22 内容资源及整理指南补丁，沿用既有审核与轮换。

<a id="v1.20.11"></a>
## v1.20.11 · Gemini 4 Neon 分享图与两篇已选报告配图 · 2026-11-19
<!-- release-tag:unpublished -->
<!-- public-title:en: Gemini 4 Neon share images and figures for two reports -->
<!-- release-summary:zh:start -->
- 登记 Gemini 4 Neon 标准 API 费用示例的中英文分享图。
- 登记同题工具配置、科研任务使用占比和固定预算产出的三张本站重绘。
- 将研究场景、比较对象和适用条件纳入报告推荐与正文的整理规则。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register bilingual share images for the Gemini 4 Neon standard API cost example.
- Register three FieldToFit figures on evaluation harnesses, research task usage and fixed-budget output estimates.
- Document how report recommendations and articles identify study settings, comparisons and limits.
<!-- release-summary:en:end -->

REQ-6／REQ-22 内容资源补丁。报告整理指南补充了比较对象、证据口径和适用条件的写法。兼容现有内容修订和首页轮换，无数据库迁移。

<a id="v1.20.10"></a>
## v1.20.10 · GPT-6.2 信息卡与两篇已选报告图表 · 2026-11-18
<!-- release-tag:unpublished -->
<!-- public-title:en: GPT-6.2 card and figures for two selected reports -->
<!-- release-summary:zh:start -->
- 登记 GPT-6.2 Astra／Sol 信息卡的中英文分享图和文案指纹。
- 登记代理行为系统卡与科研使用分析的四张本站重绘，保留指标、分母、原文位置与局限。
- 沿用现有内容审核和首页轮换流程，保留已部署的模型图表更新与本机采集安排。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register Chinese and English share images and copy fingerprints for the GPT-6.2 Astra/Sol card.
- Register four FieldToFit redraws for the agent-behavior system card and scientific-use analysis, preserving metrics, denominators, source locations and limits.
- Retain content review and homepage rotation, the deployed model-chart update, and collection on the Mac.
<!-- release-summary:en:end -->

REQ-6／REQ-22 的已选内容资源兼容补丁。自 v1.20.0 以来的累计维护没有新完整模块、主要流程或协议变更，无数据库迁移。内容实际发布与首页轮换以正式审核回执为准，资源部署本身不代表上站。[实际验收](docs/validation/2026-11-18-approved-updates.md)。

<a id="v1.20.9"></a>
## v1.20.9 · GPT-6.2 与每周模型核验 · 2026-11-18
<!-- release-tag:unpublished -->
<!-- public-title:en: GPT-6.2 and weekly model review -->
<!-- release-summary:zh:start -->
- 纳入 GPT-6.2 Astra／Sol 等 16 个新增配置；AA 共 375 个 2026 年配置、131 个可绘点、244 个缺项。
- 更新已有评分与任务成本，OpenAI 旗舰改为 GPT-6.2 Astra；Arena 保留原审核快照与限制说明。
- 设置每周日北京时间 08:00 模型信息搜索与整理，按批提交审核提案后再发布。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add 16 configurations including GPT-6.2 Astra/Sol; AA now covers 375 configurations from 2026, with 131 plotted and 244 missing coordinates.
- Refresh existing scores and task costs, select GPT-6.2 Astra as the OpenAI flagship, and retain the reviewed Arena snapshot and its access limitation.
- Schedule model research and preparation every Sunday at 08:00 Asia/Shanghai, with publication following review of each proposed batch.
<!-- release-summary:en:end -->

REQ-7 现有模型图表的兼容内容补丁；自 v1.20.0 以来累计维护不构成新模块、主要流程或协议变化，无迁移。每周任务为本对话的本机安排，不增加云端定时任务。[实际验收](docs/validation/2026-11-18-model-landscape.md)。

<a id="v1.20.8"></a>
## v1.20.8 · Qwen4-Max 更正卡与 FlashProve 图表 · 2026-11-17
<!-- release-tag:unpublished -->
<!-- public-title:en: Qwen4-Max correction and FlashProve figure -->
<!-- release-summary:zh:start -->
- 登记 Qwen4-Max 正式版迁移卡的中英分享图，保留预览卡的原图和稳定链接。
- 登记 FlashProve 推理证明报告的重绘图表和来源指纹。
- 继续使用现有内容库和正式发布审核流程。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register Chinese and English migration card images for Qwen4-Max while retaining the original preview images and stable links.
- Register the redrawn FlashProve proving metrics figure and its source fingerprint.
- Use the existing content store and publication review workflow.
<!-- release-summary:en:end -->

已选内容的资源补丁，使用现有 CMS 和公开接口。卡片发布、分享图下载与技术报告精选轮换分别按正式回执核对。

<a id="v1.20.7"></a>
## v1.20.7 · 模型能力与价格更新至 AA v5.0.1 · 2026-11-16
<!-- release-tag:unpublished -->
<!-- public-title:en: Model capability and cost updated to AA v5.0.1 -->
<!-- release-summary:zh:start -->
- 更新 AA 完整模型快照：359 个 2026 年配置、116 个可绘点，缺项保留并明确区分 v5.0.1 与旧版 v4.3。
- 纳入 Fable 5.2、Gemini 4 Carbon／Hydrogen、Muse Ember、Qwen4 Max 等型号，更新对应旗舰系列。
- Arena 完整来源访问受限，保留 10 月 26 日审核快照及原数值、日期，页面说明当前覆盖限制。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Refresh the complete AA snapshot: 359 configurations released in 2026 and 116 plotted points, retaining missing values and distinguishing v5.0.1 from v4.3.
- Include Fable 5.2, Gemini 4 Carbon/Hydrogen, Muse Ember, Qwen4 Max and other models, with updated flagship series.
- Retain Arena's October 26 reviewed snapshot, values and dates because complete source access is blocked; explain the coverage limit on the page.
<!-- release-summary:en:end -->

REQ-7-2／3／4／5 的兼容维护补丁，适配 AA 公开 UUID／发布系列结构，按精确配置名保留既有公开 ID；未知评测版本和不完整配置拒绝导入。对自 v1.20.0 以来的内容维护累计判级，无新增完整模块、主要阅读流程变化、协议破坏或数据库迁移。[实际验收](docs/validation/2026-11-16-model-landscape.md)。

<a id="v1.20.6"></a>
## v1.20.6 · 11 月 14–16 日已选内容的双语图片资源 · 2026-11-16
<!-- release-tag:unpublished -->
<!-- public-title:en: Bilingual assets for the approved November 14–16 updates -->
<!-- release-summary:zh:start -->
- 登记 ChatGPT Wallet 与 Qwen4-Max-Preview 信息卡的中英文分享图。
- 登记当批已选报告的图表与来源指纹。
- 新部署沿用本机 06:30 采集，云端不配置采集定时任务。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register Chinese and English share images for ChatGPT Wallet and Qwen4-Max-Preview.
- Register figures and source fingerprints for the selected reports.
- Keep 06:30 collection on the Mac and omit the cloud collection schedule.
<!-- release-summary:en:end -->

<a id="v1.20.5"></a>
## v1.20.5 · Gemini 4 Hydrogen 与 11 月 13 日已选动态 · 2026-11-13
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-13 -->
<!-- public-title:en: Gemini 4 Hydrogen and the approved November 13 updates -->
<!-- release-summary:zh:start -->
- 登记 Gemini 4 Hydrogen 中英文信息卡及分享图。
- 整理 Hydrogen 官方评测，新增两张数据重绘。
- 同步获批动态与对应的持续关注档案。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register the bilingual Gemini 4 Hydrogen information card and its share images.
- Explain the official Hydrogen evaluation with two data redraws.
- Update the approved news and linked dossiers.
<!-- release-summary:en:end -->

本版为已选内容及配图的兼容补丁，沿用现有发布接口和数据结构。[实际验收](docs/validation/2026-11-13-approved-updates.md)。

<a id="v1.20.4"></a>
## v1.20.4 · Claude Desktop 信息卡更正与自由职业报告 · 2026-11-12
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-12 -->
<!-- public-title:en: Claude Desktop card correction and freelance work report -->
<!-- release-summary:zh:start -->
- 更正 Claude Desktop 3P 默认入口的版本条件，更新中英文信息卡。
- 整理 OpenAI 与 Upwork 的自由职业工作报告，并重绘报价、工时及任务组合图。
- 纳入当批获批的产品动态及对应档案增补。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Correct the version-specific behavior of the Claude Desktop 3P unified home and update the bilingual card.
- Publish analysis of the OpenAI and Upwork freelance work report, with redraws of prices, hours and task combinations.
- Include the approved product updates and corresponding dossier additions.
<!-- release-summary:en:end -->

本版为编辑内容和配图的补丁更新，沿用现有发布接口与数据结构。[正式验收](docs/validation/2026-11-12-approved-updates.md)。

<a id="v1.20.3"></a>
## v1.20.3 · Carbon 资讯卡与 MKA 报告资源 · 2026-11-11
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-11 -->
<!-- public-title:en: Carbon information card and MKA report assets -->
<!-- release-summary:zh:start -->
- 登记 Gemini 4 Carbon 中英文新分享图及 MKA 报告三张本站重绘。
- 内容经既有审核流程独立发表；兼容现有新闻、档案和精选接口。
- 保留旧卡稳定入口，分享图由同一记录校验。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register the revised Chinese and English Gemini 4 Carbon share images and three FieldToFit charts for the MKA report.
- Publish editorial content through the existing review workflow, with compatible news, dossier and selection APIs.
- Keep the original card URL and validate the share images against its content.
<!-- release-summary:en:end -->

此批为已选稿件所需静态资源和兼容内容的 patch，无数据库迁移。四条动态及对应档案、MKA 报告与 Carbon 原卡更正已正式发布。验证和轮换见[实际验收](docs/validation/2026-11-11-approved-updates.md)。

<a id="v1.20.2"></a>
## v1.20.2 · 已选六项动态、Muse Ember评估与Fable分享卡 · 2026-11-10
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-10 -->
<!-- public-title:en: Six selected updates, Muse Ember evaluation and Fable card -->
<!-- release-summary:zh:start -->
- 已发表获批Fable／Mythos 5.2、Codex CLI、Muse Ember、Claude Code、AWS采购与Control Room六项动态，保留版本、原日期与采用条件。
- Muse Ember动态与报告共用记录，四条结论对应展开，保留评分分母、不同运行框架、费用估算及官方原图入口。
- 提供已选Fable中英文分享卡，窄范围增补四份对应档案；正式发布后才轮换首页，旧链接与历史继续保留。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the selected Fable/Mythos 5.2, Codex CLI, Muse Ember, Claude Code, AWS procurement and Control Room updates with versions, source dates and adoption conditions.
- Share one record between Muse Ember news and its four-finding report, preserving denominators, differing harnesses, cost estimates and original-figure links.
- Provide the selected bilingual Fable card and four narrow dossier additions; rotate homepage selections only after actual publication, preserving old links and history.
<!-- release-summary:en:end -->

对应REQ-11、REQ-22／22-8、REQ-26、REQ-6-34／11-6。所有者明确选择11月10日“动态A-F、报告1、卡1 全部发布”；报告2和历史推荐未选，不刷新榜单。基于正式v1.20.1／已验收源码提交的兼容内容与静态资源patch，无新模块、协议或迁移，完整保留已批准上线的原文阅读功能与12条内容修订。A／卡共D-325，C／报告共D-327；B、D、E、F为D-326／328／329／330，对应CW-M02、CW-A01、CW-A02、CW-M01窄范围增补。具体正式状态、双语核对与轮换见[实际验收](docs/validation/2026-11-10-approved-updates.md)。

<a id="v1.20.1"></a>
## v1.20.1 · 两家公司原文阅读内容发布 · 2026-11-10
<!-- public-title:en: Original-source publications for both companies -->
<!-- release-summary:zh:start -->
- OpenAI与Anthropic的12条已批准修订采用具体官方标题、署名短摘录及明确标识的中文译文，当前正文移除额外解读。
- BioBasicsBench与代理记忆报告保留官方原图链接；旧编号、事件日期、报告链接和历史修订保持。
- 原文阅读功能已部署；内容按既有双语预览、复核、发布流程更新，未新增新闻或恢复历史专题日程。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Apply 12 approved OpenAI and Anthropic revisions with concrete announcement titles, attributed short excerpts and labelled Chinese translations, removing extra commentary from current bodies.
- Retain official figure links for BioBasicsBench and agent memory, with stable IDs, event dates, report links and historical revisions.
- Deploy source reading and update content through bilingual preview, review and publication, without adding news records or restarting historical-topic schedules.
<!-- release-summary:en:end -->

对应[REQ-26-7／8](FieldToFit-PM.md#req-26-7)。所有者明确授权更新部署；v1.20.0功能部署后，通过现有内容管理逐条发布既有12项具体修订，随后导出公开内容，独立交付提交按规则递增patch。完整生产备份与独立SQLite完整性检查通过；没有数据库迁移。实际检查见[原文阅读验收](docs/validation/2026-11-09-source-reading.md)。其余历史内容未自动迁移，未确认复用许可的原图保持链接方式。

<a id="v1.20.0"></a>
## v1.20.0 · 原文摘录与原图阅读 · 2026-11-09
<!-- site-deployed:2026-11-10 -->
<!-- public-title:en: Original excerpts and figure reading -->
<!-- release-summary:zh:start -->
- 新增新闻与报告共用的原文阅读方式，署名摘录、中文译文和原图出处清晰区分；OpenAI与Anthropic采用相同规则。
- 内容管理可编辑原文段落与原图、核对来源并预览中英文；正文或译文改动使旧审核失效。
- 当前原文模式不再展示旧解读或重绘图，保留旧链接与历史修订；网页、HTML、API及MCP同源。功能于11月10日部署；具体内容修订见v1.20.1。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add shared source reading for news and reports, distinguishing attributed excerpts, Chinese translations and original figure sources for both OpenAI and Anthropic.
- Edit excerpts and figure references in content management, verify provenance and preview both languages; text or translation changes invalidate prior review.
- Omit legacy commentary and redraws from current source-mode entries while retaining old links and revisions across web, HTML, API and MCP. The feature was deployed on November 10; content revisions are recorded in v1.20.1.
<!-- release-summary:en:end -->

对应[REQ-26-7／8](FieldToFit-PM.md#req-26-7)，所有者已确认minor版本v1.20.0。可选source_reading字段共用既有新闻发布集合，无数据库迁移；11月9日本地交付未改动生产内容。11月10日功能获授权部署，12条具体修订随v1.20.1发布；其余历史内容未批量迁移。原图复用未核实则链接来源，嵌入需原图资源登记及授权依据，不以重绘图代替。操作见[原文阅读指南](docs/guides/source-reading.md)，实际验收见[验收记录](docs/validation/2026-11-09-source-reading.md)。

<a id="v1.19.0"></a>
## v1.19.0 · OpenAI／Anthropic长期更新专题 · 2026-11-09
<!-- site-deployed:2026-11-09 -->
<!-- public-title:en: OpenAI and Anthropic update topics -->
<!-- release-summary:zh:start -->
- 新增OpenAI、Anthropic独立更新专题：首页按时间、结论与核心论述分点展示，默认3条、展开最多10条。
- 完整专题支持产品、月份与关键词筛选，保留日期精度、原始出处与详情返回；网页、API和MCP共享已审记录。
- Codex 28天日志保留在默认折叠的历史专题，旧链接与增量接口兼容；晨报沿用07:30准备／08:00提案和具体批次审批。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add independent OpenAI and Anthropic update topics with dated conclusions and key details; show 3 homepage entries and expand to at most 10.
- Filter full topics by product, month and keyword, preserving date precision, sources and detail return positions across reviewed web, API and MCP records.
- Keep the Codex 28-day log in collapsed historical topics with existing links and feeds; retain 07:30 preparation, 08:00 proposals and batch approval.
<!-- release-summary:en:end -->

对应[REQ-26](FieldToFit-PM.md#req-26)。所有者确认v1.19.0；新完整专题及阅读流程按minor交付，无数据库迁移，不改写生产正文，不恢复夜间任务。仅复用11月2日起有明确公司归属的已审记录；未来／日期缺失／第三方提及不自动归入。恢复D-321已审原稿中的62.0数值序列化，修复既有英文指纹失配，值与结论未变。本地验收后获所有者明确部署授权，v1.19.0正式上线；实际验证见[验收记录](docs/validation/2026-11-09-company-updates.md)，维护规则见[指南](docs/guides/company-updates.md)。

<a id="v1.18.0"></a>
## v1.18.0 · 事件优先日报与重点候选取舍 · 2026-11-09
<!-- site-deployed:2026-11-09 -->
<!-- public-title:en: Event-first AI Daily and candidate selection -->
<!-- release-summary:zh:start -->
- 首页直接展示具体重点；新版完整日报采用单列新闻正文，AI公司统一呈现，双语网页与PDF同步。
- 增加模型、应用、编程、开放权重、研究、人事和产品发布检索，保存重要候选入选或排除理由，保留真实日期、渠道与去重要求。
- 新布局4兼容历史快照和PDF，保留已发布日报的内容哈希、修订与下载文件。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Show concrete homepage highlights and continuous single-column news in new editions, with one AI companies section across bilingual pages and PDFs.
- Extend research to models, apps, coding, open weights, research, company moves and product releases; record candidate decisions while preserving date, channel and deduplication checks.
- Add layout 4 while preserving published editions, content hashes, revisions and stored PDFs.
<!-- release-summary:en:end -->

对应[REQ-24-13](FieldToFit-PM.md#daily-event-first)。所有者确认双语私密样稿，授权开发验证及更新部署；主要阅读和取材流程变化按已对齐minor处理，z归零。合入实际生产v1.17.25的完整源码与公开资源，保留远端历史。已部署并确认health、三MCP均1.18.0，服务端支持4；既有本地任务已同步规则，原六时点不变。保持schema与公开路径，无数据库迁移，不重写历史刊物，没有启用新调度或付费模型。实际验证见[验收记录](docs/validation/2026-11-09-daily-event-first.md)。

<a id="v1.17.25"></a>
## v1.17.25 · 桌面默认切换与Agent记忆证据 · 2026-11-09
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-09 -->
<!-- public-title:en: Desktop defaults and evidence for agent memory -->
<!-- release-summary:zh:start -->
- 已发表Claude Desktop 3P动态及中英信息卡，保留计划生效时区、默认值、VM、工具与会话留存条件，区分Enterprise云端原范围。
- 同一记忆研究的动态B与报告1共用记录，提供四条结论、同号论述与三张本站重绘，区分整理预算、实测消耗、评分与任务成功率。
- 对应Claude档案窄范围增补；仅实际发表后轮换报告与信息卡，历史索引、日期、旧图和分享链接保持。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the selected Claude Desktop 3P update and bilingual information card with the planned timezone, defaults, VM, tools and retention conditions, separate from the existing Enterprise cloud scope.
- Share one record between update B and report1 on agent memory, with four findings, matching arguments and three original redraws separating budgets, measured spend, grading and task success.
- Add only corresponding Claude dossier context; report and card selection rotates only after actual publication, preserving historical indexes, dates, images and share links.
<!-- release-summary:en:end -->

对应REQ-11、REQ-22、REQ-22-8、REQ-6-34／REQ-11-6。所有者具体选择11月9日动态A、B；报告1、卡1全部发布；报告2未选。以实际v1.17.24及61d21bf为基线，本批及自v1.17.0以来累计无新模块、主要流程、协议变化或迁移，采用兼容内容／静态资源patch。A与卡共D-323，B与报告1共D-324，对应CW-M02增补；不改模型榜单或其他旧卡。具体发表、轮换、部署与限制以[实际验收](docs/validation/2026-11-09-desktop-and-agent-memory.md)为准。

<a id="v1.17.24"></a>
## v1.17.24 · 线程采用边界与两项证据研究 · 2026-11-08
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-08 -->
<!-- public-title:en: Thread adoption limits and two studies of evidence -->
<!-- release-summary:zh:start -->
- 已发表Message threads动态和中英信息卡，分开失效、删除、费用与组织配置，并保留真实11月2日事件日期。
- BioBasicsBench与Linux安全研究各提供四条结论、同号论述及两张本站重绘，保留评分、计数单位、归因与成本边界。
- 对应Claude／ChatGPT档案窄范围增补；报告与卡片仅在实际发表后轮换，旧索引、日期和分享地址保留。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the selected Message threads update and bilingual information card, separating expiry, deletion, cost and organization settings while retaining the November2 event date.
- Provide four findings, matching arguments and two original redraws each for BioBasicsBench and Linux security research, preserving scoring, counting units, attribution and cost limits.
- Add only corresponding Claude/ChatGPT dossier context; reports and cards rotate only after actual publication, preserving historical indexes, dates and share links.
<!-- release-summary:en:end -->

对应REQ-11、REQ-22、REQ-22-8、REQ-6-34／REQ-11-6。所有者明确选择11月8日动态A、报告1／报告2、卡1全部发布。基于实际v1.17.23与4551c73，保留已有全部公开内容；本批及v1.17.0以来累计无新模块、主要流程、协议改变或迁移，按兼容内容／静态资源patch处理。A与卡同D-320，报告D-321／D-322；两档案增补，不刷新榜单。发表、部署及轮替以[实际验收](docs/validation/2026-11-08-threads-and-evidence.md)为准。

<a id="v1.17.23"></a>
## v1.17.23 · Cyber报告与账户权限信息卡 · 2026-11-07
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-07 -->
<!-- public-title:en: Cyber research analysis and account-access information card -->
<!-- release-summary:zh:start -->
- 已发布A–D与三份对应档案：Personal Finance、GPT-6 Cyber、Claude Code2.1.319及Enterprise控制，保留真实日期、开放范围和未实测边界。
- 所选Cyber系统卡分析提供四条结论、同号论述与三张本站重绘，分开能力、外部评估、授权行为和部署条件。
- 所选Personal Finance卡提供中英文人工分享图及稳定二维码；报告与卡片已按实际发表轮换，旧内容保留全部索引，报告2仍待选择。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish selected A–D and three corresponding dossiers: Personal Finance, GPT-6 Cyber, Claude Code2.1.319 and Enterprise controls, retaining genuine dates, access scope and testing limits.
- Provide four findings, matching arguments and three original redraws for the selected Cyber system card, separating capability, external evaluation, authorization and deployment.
- Provide manually reviewed Chinese/English Personal Finance share images and stable QR links; the report and card now rotate after actual publication, retaining historical indexes while report2 remains pending.
<!-- release-summary:en:end -->

对应REQ-11、REQ-22、REQ-22-8、REQ-6-34／REQ-11-6。所有者明确选择11月7日A–D全部发布、报告1、卡1。基于正式v1.17.22及a785c13，保留并行Codex末项公告与iOS补录；本批及v1.17.0以来累计无新模块、主要流程、协议改变或迁移，按兼容内容／静态资源patch处理。B与报告1复用D-317，A与卡1复用D-316；不创建报告2草稿、不刷新榜单。具体发表、部署、轮换与验证以[实际验收](docs/validation/2026-11-07-cyber-finance.md)为准。

<a id="v1.17.22"></a>
## v1.17.22 · Codex末项公告与iOS补录 · 2026-11-05
<!-- public-title:en: Codex final announcements and iOS backfill -->
<!-- release-summary:zh:start -->
- 新增两条Banked公告，保留11月1日／11月2日真实日期与官方Day28，不补造Day27或逐账户到账。
- 补录10月27日iOS1.2026.293，同步D-291正文与概览；专题98条，主线50条、其他OpenAI48条，严格重置0。
- 沿用同编号、同源审核与公开读取，保留既有图文、卡片、档案和已发布时间线。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add two Banked announcements with real November1/2 dates and official Day28, without inventing Day27 or per-account delivery.
- Backfill the October27 iOS1.2026.293 release and update D-291’s body and overview; retain 98 entries, 50 main and48 other OpenAI, with zero strict resets.
- Reuse the shared reviewed publication collection while preserving existing figures, cards, profiles and the published timeline.
<!-- release-summary:en:end -->

对应REQ-20，四项具体获批。既有模块兼容内容patch，本批及v1.17.0以来累计无新模块、主要流程、公开协议变化或数据库迁移。真实验证与执行时间见[验收记录](docs/validation/2026-11-05-codex-terminal-catchup.md)。

<a id="v1.17.21"></a>
## v1.17.21 · 已选研究与工具条件维护 · 2026-11-04
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-04 -->
<!-- public-title:en: Two safety studies and Search / Fetch correction -->
<!-- release-summary:zh:start -->
- 发布两篇已选安全研究完整分析，每篇四条结论、同号展开与三张本站说明图，保留实验条件、月级日期和未复现边界。
- 完成Search／Fetch原卡更正与Claude Code 2.1.317同事件中英卡；旧图下载恢复，首页按真实发表轮替，历史索引继续保留。
- 动态与对应档案已同步；DeepSeek Super-agent完整报告复用原入口，原日期、旧报告、模型榜单与未选材料保留。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish two selected safety studies with four findings, matching arguments and three original explanatory diagrams each, retaining methods, month-level dates and reproduction limits.
- Complete the original Search / Fetch card correction and the bilingual Claude Code 2.1.317 event card; restore image downloads and rotate the homepage only on actual publication, retaining full indexes.
- Synchronize events and corresponding dossiers; reuse the full DeepSeek Super-agent report without changing original dates, old reports, model charts or unselected material.
<!-- release-summary:en:end -->

所有者明确选择11月3日A、报告1、报告2（两篇均发布）、卡1。基于v1.17.20及2c51218，以既有内容／资源patch接续；自v1.17.0累计无新完整模块、主要流程、协议或数据库迁移。全量数据库导出首次遭自动审批拒绝；11月4日用户在具体备份说明后回复“全部更新并部署”，据此完成88表本机私密全库备份与独立完整性检查，生产数据库未修改。接续已批准内容发布与部署，GitHub远端写入原阻塞仍独立保留。[实际验收](docs/validation/2026-11-03-two-safety-studies.md)。

<a id="v1.17.20"></a>
## v1.17.20 · DeepSeek Super-agent原型完整分析 · 2026-11-03
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-03 -->
<!-- public-title:en: DeepSeek Super-agent prototype analysis -->
<!-- release-summary:zh:start -->
- 新增DeepSeek Super-agent原型完整分析：五条编号结论与三张本站说明图，串联任务身份、授权、并发、持久化恢复和采用条件。
- 固定官方v0.1.0与6337fc8提交，区分可核实实现、设计文章和未实测范围；不引用原站未核实的转载性能数字。
- 仅正式发表后轮换首页报告四篇；既有报告、信息卡、榜单、档案与历史保留。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add a full DeepSeek Super-agent prototype analysis with five numbered findings and three explanatory diagrams covering task identity, authorization, concurrency, durable recovery and adoption.
- Pin official v0.1.0 to commit6337fc8, separating verified implementation, the design essay and untested scope; exclude secondary performance numbers unverified at origin.
- Rotate the four homepage reports only after actual publication; preserve existing reports, cards, charts, dossiers and history.
<!-- release-summary:en:end -->

所有者2026-11-02主动指定新增DeepSeek Super Agent报告，按已确认的具体报告整理与发布流程接续；跨日不挪动原选择批次。基于已部署v1.17.19及本地d813c35，自v1.17.0累计仍为兼容内容与静态资源patch，无新模块、主要流程或协议变化，无迁移。GitHub远端写入仍待原先要求的明确批准，仅保存本地历史，不重试推送。[实际核验](docs/validation/2026-11-03-deepseek-superagent.md)。

<a id="v1.17.19"></a>
## v1.17.19 · 文档核查、地理Agent与自主复制研究 · 2026-11-02
<!-- release-tag:unpublished -->
<!-- site-deployed:2026-11-02 -->
<!-- public-title:en: Document review, geospatial agents and replication research -->
<!-- release-summary:zh:start -->
- 补录Deep Review与Earth AI实验入口，保留10月14日原公告及账户、输入和数据条件。
- 新增小模型自主复制研究完整分析：四条结论、三张独立重绘，分开推理部署、受控复制、笔记继承和资源预算。
- 提供Deep Review中英文信息卡并同步Gemini应用事件；正式发表后轮替首页，旧索引、日期、资源及并行内容保留。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Backfill Deep Review and experimental Earth AI access, retaining the October14 announcements and account, input and data conditions.
- Add a full small-model replication analysis with four findings and three independent redraws separating setup, controlled replication, inherited notes and resources.
- Provide a bilingual Deep Review card and synchronize the Gemini application event; rotate homepage selections only after publication, preserving indexes, dates, assets and concurrent content.
<!-- release-summary:en:end -->

所有者明确选择2026-11-02动态A、B、报告2、卡1；A与卡1共事件，报告1未选。以实际已部署v1.17.18及已审本地提交705cfac为基线，保留尚未获准推送的源码归档；自v1.17.0累计判断仍为兼容内容／静态资源patch，无新模块、主要流程或协议改变，无数据库迁移。原晨报、全对象核对与自然日验收缺口保持。[实际验收](docs/validation/2026-11-02-review-earth-and-replication.md)。

<a id="v1.17.18"></a>
## v1.17.18 · Claude接口迁移与EmbeddingGemma检索分析 · 2026-11-01
<!-- site-deployed:2026-11-01 -->
<!-- public-title:en: Claude API migration and EmbeddingGemma retrieval analysis -->
<!-- release-summary:zh:start -->
- 发布已选Opus 4.8快速模式迁移、Claude用量成本分析beta、128MB请求体及Evals只读节点提醒，保留公告、计划生效与未实测边界。
- 新增EmbeddingGemma 2完整分析：四结论、三张本站重绘，分开模块参数、任务成绩、量化与视觉预算的取舍。
- 提供快速模式迁移中英信息卡，同步Claude关联档案；成功发表后轮替首页，保留全部索引、历史与并行版本。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish selected Opus 4.8 fast-mode migration, Claude usage/cost analytics beta, 128MB request bodies and the Evals read-only milestone, retaining announcement, planned-effective and untested boundaries.
- Add a complete EmbeddingGemma 2 analysis with four findings and three independent redraws, separating modular parameters, task scores, quantization and vision-budget tradeoffs.
- Provide a bilingual fast-mode migration card and synchronize the Claude dossier; rotate homepage selections only after publication, preserving full indexes, history and the concurrent version.
<!-- release-summary:en:end -->

所有者明确选择2026-11-01动态A–D、报告2、卡1。A与卡1沿同事件，报告1保留待选；D保留6月原公告与10月31日生效节点。基于v1.17.17并保留自v1.17.0以来既有内容和模块，本批为兼容内容／静态资源patch，无新模块、主要流程、协议改变或数据库迁移；榜单不刷新，晨报全日核验与自然日验收缺口保留。[实际验收](docs/validation/2026-11-01-claude-and-embeddinggemma.md)。

<a id="v1.17.17"></a>
## v1.17.17 · 官方Day26原帖补充 · 2026-11-01
<!-- public-title:en: Official Day26 source-post supplement -->
<!-- release-summary:zh:start -->
- D-291补入官方Day26、真实原帖摘录与核对头像，保留10月30日来源日期。
- 正文与概览明确桌面版及储备重置仍为预告，专题95条，严格重置计数保持0。
- 沿用同编号和共享发布集合，保留并行已审内容、报告、图片与历史入口。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add official Day26, an authentic post excerpt and verified avatar to D-291 while preserving its October30 source date.
- Clarify desktop switching and banked resets as future plans; retain 95 entries and zero strict resets.
- Reuse the existing ID and shared publication collection while preserving concurrent reviewed news, reports, images and history.
<!-- release-summary:en:end -->

对应REQ-20，所有者明确批准本条具体修订。本批及v1.17.0以来累计为既有模块兼容内容维护，无新模块、主要流程、协议或数据库迁移，采用patch。实际验收见[记录](docs/validation/2026-11-01-codex-day26.md)。

<a id="v1.17.16"></a>
## v1.17.16 · 扩展安全、开放权重与专家判断分析 · 2026-10-31
<!-- site-deployed:2026-10-31 -->
<!-- public-title:en: Extension security, open weights and expert judgment -->
<!-- release-summary:zh:start -->
- 发布已选Cursor市场扩展安全、ChatGPT保护及训练偏好公告，更新Mistral Large 4原动态，保留来源、版本与计划实施边界。
- 新增专家判断与Agent倾向研究分析：四结论、三张本站重绘，分开注册估计、探索结果和自选组比较。
- 提供扩展安全中英信息卡，正式发表后轮替首页报告与卡片；同步两份档案，保留并行专题、全部索引和历史链接。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the selected Cursor-marketplace extension security, ChatGPT protection and training-preference updates; update the original Mistral Large 4 item while retaining source, version and planned-implementation boundaries.
- Add an analysis of expert judgment and agent leans with four findings and three independent redraws, separating registered estimates, exploratory results and self-selected comparisons.
- Provide a bilingual extension-security card, rotating homepage reports and cards only after publication; synchronize two dossiers while preserving the concurrent topic release, complete indexes and historical links.
<!-- release-summary:en:end -->

所有者明确选择2026-10-31动态A–D、报告1、卡1。A／卡1共用D-292，B复用D-82，C为D-294、D为D-296，报告为D-297；档案CW-M01／CW-A02。基于并行v1.17.15，并结合v1.17.0以来累计内容及图表维护，本批为兼容内容与资源patch，无新模块、主要流程、协议变化或迁移。报告2及榜单未扩大；全对象日核验与连续自然日验收缺口保留。[实际验收](docs/validation/2026-10-31-cursor-judgment.md)。

<a id="v1.17.15"></a>
## v1.17.15 · Rosalind与手机账号及API更新 · 2026-10-31
<!-- public-title:en: Rosalind, mobile accounts and API updates -->
<!-- release-summary:zh:start -->
- 发布四项获批日志：Rosalind Research、手机双账号、Agents API周报及企业隐私说明。
- 保留审批、逐步开放、实验功能与API预览范围，专题95条（47主线／48其他OpenAI），严格重置计数0。
- 保留并行已审新闻、报告与分享资源，网站与AI读取沿用同一发布集合。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish four approved entries: Rosalind Research, mobile account switching, the Agents API weekly update and enterprise privacy.
- Retain approval, rollout, experimental-feature and API-preview limits; share 95 entries, with 47 core and 48 other OpenAI updates and zero strict resets.
- Preserve concurrent reviewed news, reports and share assets across the website and AI publication collection.
<!-- release-summary:en:end -->

对应REQ-20。所有者明确批准本批四项；在并行v1.17.14基础上保留既有内容和资源。本批及v1.17.0以来累计范围均为兼容内容维护，无新完整模块、主要流程、协议或数据库迁移，采用patch。实际验收见[记录](docs/validation/2026-10-31-codex-four-updates.md)。

<a id="v1.17.14"></a>
## v1.17.14 · Haiku迁移与Luna安全及事实性分析 · 2026-10-30
<!-- site-deployed:2026-10-30 -->
<!-- public-title:en: Haiku migration and Luna safety and factuality analysis -->
<!-- release-summary:zh:start -->
- 发布已选Haiku选择器迁移、Claude Code 2.1.314、Luna更新及Model Spec动态，同步近期总表与三份档案。
- Luna动态与完整报告复用同一条目，四条结论、三张本站重绘，保留安全改善、事实性退步、长度校正和行为测试边界。
- 提供Haiku迁移中英分享卡，正式发布后轮替首页报告与卡片；旧文、日期和分享链接继续保留。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish selected Haiku picker migration, Claude Code 2.1.314, Luna and Model Spec updates, with the recent index and three related dossiers.
- Reuse one Luna item for its update and full report: four findings and three independent redraws retain safety improvements, factuality regressions, length adjustment and behavioral-test limits.
- Provide a bilingual Haiku migration card; successful publication rotates homepage reports and cards while retaining older articles, dates and share links.
<!-- release-summary:en:end -->

所有者明确选择2026-10-30 A–D、报告1、卡1。A与卡1共用D-281，B为D-282，C与报告1共用D-283，D为D-287。对应CW-M01／CW-M02／CW-A02。D-272／D-273由并行获批专题完成发表，本批保留其已审内容与速览，不重复覆盖；Model Spec进入完整近期总表与详情，首页重点三项新事件。以v1.17.13为基线并结合v1.17.0以来内容维护，本批为兼容内容与资源patch，无新模块、主要流程、协议变化或数据库迁移。报告2、Mistral待核线索、榜单及日程均未扩大。实际验收见[记录](docs/validation/2026-10-30-haiku-luna.md)。

并行专题v1.17.13提交已完整保留；本版补齐本批发表回执、图表生成源及正式读取验收，保留专题的事件归组与Model Spec去重历史。

<a id="v1.17.13"></a>
## v1.17.13 · Day 23—25与两批专题更新 · 2026-10-30
<!-- public-title:en: Days 23–25 and two reviewed topic batches -->
<!-- release-summary:zh:start -->
- 合并两批已批准内容：官方Day 23重置公告、Day 24短信、Day 25用量调整；Pro 200保留既有高额度，较低额度用户补齐。
- 加入CLI 0.165.0／0.166.0、iCloud、API赠额、ServiceNow、Chat回应风格及两项官方说明，保留日期、适用范围和证据限制。
- 专题共91条：主线46、其他OpenAI45；严格重置计数仍0。复用同事件编号，网站与AI读取保持同源。
- 补齐同期已发布Luna报告及Haiku分享卡资源，Model Spec重复记录归并到原编号并保留历史。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Combine two approved batches covering the Day 23 reset announcement, Day 24 texting and Day 25 allowances; higher Pro 200 allowances stay while lower allowances catch up.
- Add CLI 0.165.0/0.166.0, iCloud, API credits, ServiceNow, Chat response style and two official disclosures, retaining dates, scope and evidence limits.
- Share 91 reviewed entries: 46 core and 45 other OpenAI updates, with the strict reset count still zero; reuse existing event IDs across the website and AI readers.
- Preserve the concurrently published Luna report and Haiku share assets; merge duplicate Model Spec entries into the original ID while retaining history.
<!-- release-summary:en:end -->

对应REQ-20。两批具体提案分别获“全部6项发布（推荐）”及“发布全部5项（推荐）”确认。基于v1.17.12，本批为兼容内容patch；自v1.17.0累计变化未新增完整模块、主要用户流程、协议或数据库迁移。保留并行已发布新闻、图表与资源，原晨报及夜间日程和未来逐批批准保持。实际核对见[验收](docs/validation/2026-10-30-codex-days23-25.md)。

<a id="v1.17.12"></a>
## v1.17.12 · Carbon采用条件与Qwen提示增强分析 · 2026-10-29
<!-- site-deployed:2026-10-29 -->
<!-- public-title:en: Carbon access conditions and Qwen prompt-enhancement analysis -->
<!-- release-summary:zh:start -->
- 发布已选Carbon、ChatGPT API赠额、ServiceNow MCP与Genie 4动态，同步本期速览、近期总表及四份对应档案。
- 新增Qwen-Image-PE完整分析，四条结论、三张本站重绘，区分训练设计、同主干分数、信息密度退步与迁移边界。
- 提供Carbon中英分享卡；正式发表后轮替首页报告与卡片，旧内容、原日期及稳定入口保留。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the selected Carbon, ChatGPT API-credit, ServiceNow MCP and Genie 4 updates, synchronizing highlights, the recent index and four related dossiers.
- Add a complete Qwen-Image-PE analysis with four findings and three original redraws, distinguishing training design, matched-backbone scores, density regressions and transfer limits.
- Provide a bilingual Carbon share card; successful publication rotates homepage reports and cards while preserving older content, source dates and stable links.
<!-- release-summary:en:end -->

用户明确选择2026-10-29 A–D、报告1、卡1。A与卡共用D-271，B–D为D-272至D-274，报告为D-275；四份对应档案CW-M01／CW-A01／CW-M03／CW-M07只追加本期已审事件。以v1.17.11为基线，结合v1.17.0以来累计内容维护，本批为兼容内容与静态资源patch，无新模块、主要流程或协议变化，无迁移。报告2及模型榜单不扩大。实际结果见[验收](docs/validation/2026-10-29-carbon-qwen-pe.md)。

<a id="v1.17.11"></a>
## v1.17.11 · Oracle采用条件与Qwen语音结构分析 · 2026-10-28
<!-- site-deployed:2026-10-28 -->
<!-- public-title:en: Oracle adoption conditions and Qwen audio structure analysis -->
<!-- release-summary:zh:start -->
- 发布已选Oracle采购合作、Claude Code 2.1.312动态，同步本期速览、近期总表及四份对应档案。
- 新增Qwen-Audio-3.1-ASR技术报告分析，四条结论与三张本站重绘，保留变体能力、训练监督、评测口径及部署限制。
- 提供Oracle中英热点分享卡，正式发表后轮替首页报告与信息卡，旧内容继续保留全部索引和稳定入口。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the selected Oracle procurement partnership and Claude Code 2.1.312 updates, with current highlights, the recent index and four related dossiers.
- Add a Qwen-Audio-3.1-ASR analysis with four findings and three original redraws, preserving variant capabilities, training supervision, evaluation protocols and deployment limits.
- Provide a bilingual Oracle share card; successful publication rotates homepage reports and cards while preserving complete indexes and stable links.
<!-- release-summary:en:end -->

用户明确选择2026-10-28 A、B、报告1、卡1。A与卡1共用D-268并分别审核，B为D-269，报告为D-270。对应CW-M01／CW-A01／CW-A02／CW-M07。以v1.17.10为基线的兼容内容与静态资源patch，无新模块、主要流程或协议变化，无迁移。报告2未选，Signals普通动态D-262去重；模型榜单不更新。实际验证见[本批记录](docs/validation/2026-10-28-oracle-qwen-asr.md)。

<a id="v1.17.10"></a>
## v1.17.10 · Terra授权边界与GRAFT梯度路由 · 2026-10-27
<!-- site-deployed:2026-10-27 -->
<!-- public-title:en: Terra authorization boundaries and GRAFT gradient routing -->
<!-- release-summary:zh:start -->
- 发布已选Terra、Claude Code 2.1.311、AI科学披露与Gemini存储默认值动态，同步三份对应档案并保留既有Codex事件历史。
- 新增Terra系统卡与GRAFT技术报告分析，各含四条核心结论和两张本站重绘，区分实验分母、授权边界与训练局限。
- 提供Terra中英热点分享卡，正式发表后轮替首页报告与信息卡，旧内容保留全部索引和稳定入口。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the selected Terra, Claude Code 2.1.311, AI science disclosure and Gemini storage-default updates, with three related dossiers and existing Codex history retained.
- Add Terra system-card and GRAFT analyses, each with four findings and two original redraws, distinguishing experimental denominators, authorization boundaries and training limitations.
- Provide a bilingual Terra share card; successful publication rotates homepage reports and cards while preserving complete indexes and stable links.
<!-- release-summary:en:end -->

用户明确批准2026-10-27 A–D、报告1／报告2、卡1。复用D-260与D-263，新增D-265至D-267；报告1与卡1复用D-260但分别审核。更新CW-M01、CW-A02、CW-M03。以v1.17.9为基线的兼容内容与静态资源patch，无迁移或模型榜单刷新。实际验证见[本批记录](docs/validation/2026-10-27-terra-graft.md)。

<a id="v1.17.9"></a>
## v1.17.9 · Day 21／22与六项专题补录 · 2026-10-27
<!-- public-title:en: Days 21 and 22 with six reviewed topic additions -->
<!-- release-summary:zh:start -->
- 加入官方Day 21重置公告与GPT-6.1 Terra更新，保留原公告日期、Day 22后续原帖、真实头像及套餐和用量边界。
- 补入iOS远程命令、Signals数据、研究披露与越南MoMo支付；来源日期不补造时刻，研究声明不写成已验证结论。
- 网站与AI共享80条已审日志，主线42条、其他OpenAI38条；保留并行新闻与模型图表，无数据库迁移或接口变更。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add the official Day 21 reset announcement and GPT-6.1 Terra, preserving the original announcement date, subsequent Day 22 post, verified avatar and plan and usage limits.
- Add iOS remote commands, Signals data, research disclosures and MoMo payments in Vietnam, without inventing timestamps or treating research claims as verified results.
- Share 80 reviewed entries across the website and AI readers: 42 core entries and 38 other OpenAI updates, preserving concurrent news and model charts without a database migration or API change.
<!-- release-summary:en:end -->

对应REQ-20。所有者明确批准10月27日的六条具体双语提案。基于v1.17.8，本批为兼容内容patch；自v1.17.0累计为既有内容与图表维护，无新完整模块、主要流程或待决minor／major范围。实际CMS、备份、浏览器、同源读取和程序交付见[本批验收](docs/validation/2026-10-27-codex-days21-22.md)。保留原晨报、夜间日程及未来逐批批准。

<a id="v1.17.8"></a>
## v1.17.8 · Cerebras晶圆推理容量分析 · 2026-10-26
<!-- site-deployed:2026-10-26 -->
<!-- public-title:en: Cerebras wafer-scale inference capacity analysis -->
<!-- release-summary:zh:start -->
- 为既有Cerebras动态D-256加入完整技术报告，分解59片晶圆、约190路请求、流水线与性能比较口径。
- 四条结论配对应论述和三张本站计算／示意图，区分模型精确规格、教学假设、缓存预算和服务承诺。
- 保留原事件与首次上站历史，正式发布后轮替首页四篇报告，完整索引与旧链接继续可读。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add a full technical analysis to existing Cerebras news D-256, examining 59 wafers, approximately 190 requests, pipelining and performance-comparison conditions.
- Pair four findings with detailed arguments and three original calculation/schematic figures, separating model specifications, teaching assumptions, cache budgets and service commitments.
- Preserve the original event and first-publication history; successful publication rotates four homepage reports while retaining the complete index and stable links.
<!-- release-summary:en:end -->

用户在完整本地Cerebras审阅稿后明确要求“更新并部署”。复用D-256及原2026-10-22事件，新增稳定入口cerebras-wafer-placement-and-inference-budget；无新信息卡，无模型榜单修改。基于已合并v1.17.7，自v1.17.0以来累计为兼容内容／静态资源维护，按patch v1.17.8交付，无新模块、主要流程重构或迁移。实际验证和回执见[本批验收](docs/validation/2026-10-26-cerebras-inference.md)。

<a id="v1.17.7"></a>
## v1.17.7 · 模型能力与价格完整快照刷新 · 2026-10-26
<!-- public-title:en: Complete model capability and cost snapshot refresh -->
<!-- release-summary:zh:start -->
- 刷新AA与Arena模型图表至172／99个可绘点，加入Kimi K3.1 Pro、Muse Wonder等新型号与已补齐的价格。
- Kimi与Meta旗舰更新为K3.1 Pro和Muse Wonder；保留Full缺价、历史配置、真实来源日期及独立评分／成本单位。
- 修复AA默认筛选隐藏历史型号的导入问题，保留完整数据出处与指纹；每日检查仍不自动发布数值。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Refresh the AA and Arena charts to 172 and 99 plotted configurations, including Kimi K3.1 Pro, Muse Wonder and newly available prices.
- Update the Kimi and Meta flagship selections to K3.1 Pro and Muse Wonder, retaining Full’s missing price, historical configurations, genuine source dates and independent metric units.
- Require complete AA data when its default filter hides historical models, preserving data provenance and fingerprints; daily checks still never publish values automatically.
<!-- release-summary:en:end -->

对应REQ-7-2／3／4／5。所有者明确批准具体提案后要求更新并部署。基于v1.17.5完成开发，交付前合并日报v1.17.6全部已发布内容与资源；自v1.17.0以来累计仍为兼容内容维护，本批按patch交付，无数据库迁移或主要阅读流程变化。官方日期仅新增三个精确来源域名；数值仍限AA／Arena。实际验证与部署状态见[本批验收](docs/validation/2026-10-26-model-landscape.md)。

<a id="v1.17.6"></a>
## v1.17.6 · Claude执行边界与分布式生物推理 · 2026-10-26
<!-- site-deployed:2026-10-26 -->
<!-- public-title:en: Claude execution boundaries and distributed biological reasoning -->
<!-- release-summary:zh:start -->
- 发布已选Claude Code 2.1.309／310、Cerebras跨晶圆部署说明和Claude已解决服务记录，同步对应档案与近期总表。
- 新增分布式生物推理分析和三张本站重绘，明确恢复分母、计算预算、留出错误与专家偏好边界，并保留主文和补充图的一例计数差异。
- 提供Claude Code中英分享卡；成功发表后轮替首页报告与卡片，旧内容继续保留全部索引和稳定链接。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the selected Claude Code 2.1.309/310, Cerebras multi-wafer explanation and resolved Claude incidents, with related dossiers and the news overview.
- Add a distributed biological-reasoning analysis and three original redraws, retaining denominators, compute limits, prediction errors, expert-review limits and a one-case discrepancy between the main text and supplement.
- Provide a bilingual Claude Code share card; successful publication rotates homepage reports and cards while retaining all indexes and stable links.
<!-- release-summary:en:end -->

用户2026-10-26明确选择A–C、报告1、卡1。对应D-255／D-256／D-257／D-258，A与卡1同事件但独立决定；CW-A02、CW-M04、CW-M02仅增补对应已审事件。报告2未选；额外Cerebras长文仅本地研究与预览，不纳入公开发布。以v1.17.5为基线，完整保留已上站Day 20内容，本批为兼容内容与静态资源patch，无数据库迁移。

实际预览、部署、发布与轮替记录见[本批验收](docs/validation/2026-10-26-claude-bioagents.md)。日报全覆盖和连续自然日运行验收不因本次内容交付自动通过。

<a id="v1.17.5"></a>
## v1.17.5 · 官方Day 20重置公告与完成声明 · 2026-10-26
<!-- public-title:en: Official Day 20 reset announcement and completion statement -->
<!-- release-summary:zh:start -->
- Codex／Work专题加入官方Day 20重置公告及Tibo“已全部传播”确认，归回北京时间10月25日。
- 三条原帖合并为一项记录，附原文、中文摘译与真实头像；确认帖时间不充当准确生效时间，未列明的套餐及额度范围不补造。
- 网站与AI共享74条已审专题日志；保留并行新闻、图表与原有内容，无数据库迁移或接口变更。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add the official Day 20 reset announcement and Tibo’s propagation-complete confirmation, dated October 25 in Beijing.
- Combine the three original posts into one entry with original text, Chinese translation and a verified avatar; do not substitute the confirmation timestamp for an exact effective time or invent plan and allowance coverage.
- Share 74 reviewed topic entries across the website and AI readers, preserving concurrent news, figures and existing content without a database migration or API change.
<!-- release-summary:en:end -->

对应REQ-20。所有者明确批准10月26日的一条具体提案。基于已部署v1.17.4，本批为兼容内容patch；自v1.17.0累计为已批准内容维护，无新模块、主要流程或待决minor／major范围。CMS、备份、同源读取与程序交付见[本批验收](docs/validation/2026-10-26-codex-day20-reset.md)。原晨报、夜间日程及未来逐批批准保持。

<a id="v1.17.4"></a>
## v1.17.4 · Kimi采用条件、监控指标与就业研究 · 2026-10-25
<!-- site-deployed:2026-10-25 -->
<!-- public-title:en: Kimi adoption conditions, monitorability metrics and employment research -->
<!-- release-summary:zh:start -->
- 更新已选Kimi K3.1 Pro、英国AI生物安全实验室和Claude已解决服务事件，同步两份对应档案及近期总表。
- 新增监控指标与Anthropic就业研究两篇分析，各含四结论、对应论述和三张本站图，保留样本、分母与非因果边界。
- 提供Kimi中英分享卡；正式发表后轮替首页四篇报告和三张卡片，旧内容保留全部索引及稳定链接。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Update the selected Kimi K3.1 Pro, UK AI Biosecurity Lab and resolved Claude incidents, with two related dossiers and the news overview.
- Add monitorability and Anthropic employment analyses, each with four findings, matching arguments and three FieldToFit figures, retaining samples, denominators and causal limits.
- Provide a bilingual Kimi share card; actual publication rotates four homepage reports and three cards while retaining all indexes and stable links.
<!-- release-summary:en:end -->

接续2026-10-25用户明确选择A–C、报告1／2、卡1。A与卡1共用D-249；B为D-250；C为D-251；两报告D-252／D-253。CW-M04／CW-M02只增补对应事件。以真实v1.17.3为基线，保留Day 19、cache与Dots更新；自v1.17.0以来为已批准内容维护，本批是兼容内容／静态资源patch，无迁移或主要流程变更。

实际隔离预览、双语图文、部署和发布回执见[本批验收](docs/validation/2026-10-25-kimi-monitorability-employment.md)。原晨间检查未完成项和连续自然日验收不因内容发表而自动通过。

<a id="v1.17.3"></a>
## v1.17.3 · Day 19缓存、Dots通话与CLI来源补充 · 2026-10-25
<!-- public-title:en: Day 19 caches, Dots calls and CLI source context -->
<!-- release-summary:zh:start -->
- Codex／Work日志加入官方Day 19：同一对话切换推理设置不再使缓存失效，保留真实发布日期与适用边界。
- Dots通话连接提速独立列入其他OpenAI；CLI 0.164.0补充Tibo原帖与真实头像，沿用原发布日和编号。
- 网站与AI共享73条已审专题日志，保留并行企业新闻、研究技术图与历史内容；无数据库迁移或接口变更。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add official Day 19: changing reasoning settings within a Codex / Work conversation no longer invalidates its cache, retaining the actual publication date and scope.
- List faster Dots call connections under Other OpenAI; add Tibo’s original post and verified avatar to CLI 0.164.0 without changing its release date or ID.
- Share 73 reviewed topic entries between the website and AI readers, preserving concurrent enterprise news, research figures and history; no database migration or API change.
<!-- release-summary:en:end -->

对应REQ-20。所有者明确批准10月25日的两条新增与D-240来源补充。基于已部署v1.17.2，本批为兼容内容patch；自v1.17.0以来累计均为已批准内容维护，不构成新模块或主要流程，无待决minor／major范围。实际CMS、备份、同源读取与程序交付见[本批验收](docs/validation/2026-10-25-codex-day19-cache-dots.md)。原晨报、夜间维护和未来逐批批准规则保持。

<a id="v1.17.2"></a>
## v1.17.2 · 企业Claude、旧模型停用与两篇隔离研究 · 2026-10-24
<!-- site-deployed:2026-10-24 -->
<!-- public-title:en: Enterprise Claude, legacy-model shutdown and two containment analyses -->
<!-- release-summary:zh:start -->
- 更新所选OpenAI旧模型停用、Claude Enterprise统一体验和AISI回放研究，同步近期总表及两份对应档案。
- 两篇技术分析各含四结论、对应论述和三张本站图；复用D-242历史，公开保留实验条件与来源数值差异。
- 新增Enterprise中英信息卡，正式发布后按真实回执轮替首页报告与卡片，保留全部索引和历史入口。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Update the selected OpenAI legacy-model shutdown, unified Claude Enterprise experience and AISI replay study, with the news overview and two related dossiers.
- Provide four findings and three FieldToFit figures per report, retaining D-242 history, experimental conditions and a disclosed source discrepancy.
- Add the bilingual Enterprise card and rotate homepage reports and cards only on actual publication, retaining full indexes and historical links.
<!-- release-summary:en:end -->

接续2026-10-24日报具体选择A–C、报告1／2、卡1。A为D-244，B与卡1共用D-245，C与报告1共用D-246；报告2扩展既有D-242，不重复建立动态。CW-M01／CW-M02增补对应事件，保留旧版本、价格和历史。以v1.17.1为基线，自v1.17.0以来均为已批准内容维护，本批为兼容内容／静态资源patch，无数据库迁移或新主要流程。

实际本地验证、部署、发布及首页轮替分阶段记录于[本批验收](docs/validation/2026-10-24-enterprise-and-containment.md)。晨间全对象核验、来源采集及连续自然日验收缺口不因本批发表变为完成。

<a id="v1.17.1"></a>
## v1.17.1 · Codex Day 18等五项获批日志 · 2026-10-24
<!-- public-title:en: Five approved entries including Codex Day 18 -->
<!-- release-summary:zh:start -->
- Codex日志补入官方Day 18重置公告与CLI 0.164.0，保留原帖、真实头像、预计窗口及终端环境限制。
- 其他OpenAI分组加入Open Responses治理变更、训练环境隔离说明和Brotli修复披露，区分来源日期、后续披露与补丁历史。
- 专题71条由网站与AI读取共享；公告不计作已确认生效重置，既有旗舰型号、技术路线、公开接口和数据库结构保持。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add the official Day 18 reset announcement and CLI 0.164.0, preserving original posts, verified avatars, the timing window and terminal requirements.
- Add Open Responses governance, training containment and the Brotli disclosure under Other OpenAI, distinguishing source dates, follow-up disclosures and patch history.
- Share 71 reviewed entries between the website and AI readers; announcements do not count as confirmed effective resets, while existing flagship models, technical maps, APIs and database structures remain compatible.
<!-- release-summary:en:end -->

对应REQ-20。所有者明确批准五项具体文案。基于已部署v1.17.0，本批为内容与导出文档patch；自上次minor没有待决的新模块、主要流程或协议改动，无数据库迁移。实际发布、完整备份及程序验收见[本批验证](docs/validation/2026-10-24-codex-day18-five-updates.md)。保留晨报、夜间安排及未来逐批批准规则。

<a id="v1.17.0"></a>
## v1.17.0 · 旗舰型号与三图技术路线联动 · 2026-10-24
<!-- site-deployed:2026-10-24 -->
<!-- public-title:en: Flagship models linked to three technical maps -->
<!-- release-summary:zh:start -->
- 训练、推理、系统三张横向图连接历史技术与具体型号，新增型号目录、跨图高亮、双型号公开路线比较和段落级证据详情。
- 覆盖15家公司25个型号／待核条目，收录105个技术节点、47条技术关系和27条型号披露；资料不足者明确保留缺口，不推断闭源架构。
- 首页取消每图固定7节点，支持关键／全部节点、缩放和型号落点导航；保留旧节点、18题及阅读记录，双语与公开接口兼容，无数据库迁移。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Connect historical methods to specific models across horizontal training, inference and systems maps, with a model directory, linked highlighting, two-model evidence comparison and section-level sources.
- Cover 15 companies through 25 model or unresolved entries, 105 technical milestones, 47 technical relations and 27 model disclosures; retain explicit gaps rather than inferring closed-model architectures.
- Replace the homepage's fixed seven milestones per map with key/all views, zoom and endpoint navigation; preserve old milestones, 18 questions, reading records, bilingual content and public APIs without a database migration.
<!-- release-summary:en:end -->

对应REQ-25-21—26。所有者在v1.16.4方案整理后明确授权完成全部开发验证，并确认minor v1.17.0；自v1.16.0以来的首页／内容变化与本次主要阅读流程一起评估，不以patch替代minor。原93节点内容、43技术关系、18题正文和修订保持，新增字段兼容扩展；可回退展示层，不清除阅读数据。所有者随后授权更新部署并明确授权本地完整备份；2026-10-24已部署至原域名。未发布CMS内容或建立自动发布任务。

15家公司均有可发现条目，其中12家、15个型号具有至少一条已核相关正文的路线披露；其余为明确资料缺口，覆盖不等于全部旗舰身份或全部实现已获确认。详见[证据矩阵](docs/product/evolution-flagship-evidence.md)与[实际验收](docs/validation/2026-10-24-evolution-flagships.md)。

<a id="v1.16.4"></a>
## v1.16.4 · 旗舰型号与三图技术路线方案整理 · 2026-10-23
<!-- release-tag:unpublished -->
<!-- public-title:en: Flagship model coverage and technical-map planning -->
<!-- release-summary:zh:start -->
- 项目总览补齐旗舰型号覆盖、三图定义、历史主干与当前落点、型号联动与比较、采用证据及持续维护的具体方案。
- 整理15家公司原始材料矩阵与24条候选关系，补充GPT、Claude、Gemini、GLM及Qwen、ERNIE、Hy4等型号证据，区分正文、摘要与资料缺口。
- 本批仅交付方案和研究文档；新图与比较功能未实现，现有网站内容、93节点、43关系和18题保持。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Specify flagship coverage, three-map definitions, historical paths and current model endpoints, model selection and comparison, adoption evidence, and ongoing maintenance in the project overview.
- Organize primary sources for 15 companies and 24 candidate relations, including GPT, Claude, Gemini, GLM, Qwen, ERNIE and Hy4, distinguishing relevant text, abstracts and evidence gaps.
- Deliver planning and research documents only; new maps and comparison remain unimplemented, preserving current website content, 93 nodes, 43 relations and 18 questions.
<!-- release-summary:en:end -->

对应REQ-25-21—26。所有者要求先完善总览中的具体方案，再进一步整理资料。以v1.16.3为基线，本批为文档patch；自v1.16.0以来的首页与内容更新保持。未来旗舰索引、跨图联动及比较涉及主要阅读流程，建议另对齐v1.17.0，尚未确认，不以本patch替代。没有数据库迁移、CMS发布、前端实施或部署。

材料与缺口见[证据矩阵](docs/product/evolution-flagship-evidence.md)，本地元数据、仓库与内容保持检查见[实际验证](docs/validation/2026-10-23-evolution-flagship-plan.md)。论文日期、型号日期和核对日期分列；候选关系不等于正式采用结论或已上线功能。

<a id="v1.16.3"></a>
## v1.16.3 · 云平台、技能标准与两篇 Claude 研究分析 · 2026-10-23
<!-- site-deployed:2026-10-23 -->
<!-- public-title:en: Cloud access, skills standards and two Claude research analyses -->
<!-- release-summary:zh:start -->
- 发布所选 Google Cloud 托管接入、Agent Skills 捐赠、Mercury 3 和 FLUX.3 Image Klein 动态，同步两份已有档案与近期总表。
- 分析 Claude 形式化验证与量子电路研究，各提供四条结论、对应展开和三张独立重绘，保留方法、资源口径与证据边界。
- 新增 Google Cloud 接入中英信息卡；按真实发布轮替首页两篇报告与一卡，保留全部索引、历史日期及分享入口。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the selected Google Cloud access, Agent Skills donation, Mercury 3 and FLUX.3 Image Klein updates, with two existing dossiers and the news overview.
- Analyze Claude formal verification and quantum circuit research through four findings and three independent redraws each, retaining methods, resource definitions and evidence limits.
- Add the bilingual Google Cloud access card; rotate two homepage reports and one card only on publication, retaining full indexes, historical dates and share links.
<!-- release-summary:en:end -->

接续原 2026-10-23 批次具体批准 A–D、报告1／2、卡1。D-233 至 D-236 为动态，D-237／238 为报告；A 与卡1共用 D-233、分别记录决定。CW-M02／CW-S02只补对应事件；四条旧重点仅取消highlight。以实际合并的v1.16.2为基线，接续兼容内容与静态资源patch，无主要流程、公开协议或数据库迁移；保留并行首页和Codex更新。

33表CMS备份独立恢复完整性通过（不是全库备份），12对象隔离预览、中英手机／桌面、AI正文一致性、61项相关回归及八图检查通过。正式部署与发布按[实际验收](docs/validation/2026-10-23-cloud-and-research.md)分阶段记录；全对象日核验与自然日验收不因本批发表变为完成。

<a id="v1.16.2"></a>
## v1.16.2 · 首页三图关键节点与问题图解 · 2026-10-23
<!-- site-deployed:2026-10-23 -->
<!-- public-title:en: Homepage milestone maps and illustrated questions -->
<!-- release-summary:zh:start -->
- 首页同时呈现训练、推理、系统三张关键节点图，共用年代框架、近期放大与有来源的技术关系，替代九条路线的首尾摘录。
- 点击节点查看瓶颈、机制、约束、采用证据与原始资料，并可进入完整图谱定位；问题图解整合18题目录、进度与手动已读。
- 保留93节点、43关系、18题正文及修订、既有本地记录和公开接口；双语同源，无数据库迁移。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Show selected training, inference and systems milestones together on a shared timeline, with more space for recent years and sourced relations, replacing nine first/last route excerpts.
- Open milestone evidence and locate it in the complete maps; combine illustrated questions, the 18-question directory, progress and manual reading marks.
- Preserve all 93 milestones, 43 relations, 18 articles and their revisions, existing browser records and public APIs; bilingual shared content without a database migration.
<!-- release-summary:en:end -->

对应REQ-25-18—20，所有者确认首页demo并授权开发验证。以已上线v1.16.0为基线，合并保留并行已发布v1.16.1内容更新；本批为已有专题首页展示与入口优化，完整图谱主要流程不变，按patch v1.16.2处理。首页选择与布局单独维护稳定ID，不复制技术正文或改写目录事实；中英React和无脚本首页使用同一节点名单。回退前端预览不会影响阅读数据；没有CMS发布或数据库迁移。所有者随后明确授权更新部署，2026-10-23已部署至原域名，保留并行v1.16.1内容，实际验证见[首页优化验收](docs/validation/2026-10-23-evolution-home.md)。

<a id="v1.16.1"></a>
## v1.16.1 · Codex Day 17与三项OpenAI公告 · 2026-10-23
<!-- public-title:en: Codex Day 17 and three OpenAI announcements -->
<!-- release-summary:zh:start -->
- Codex日志加入官方Day 17重置公告与预计窗口，保留Tibo原帖、中文摘译和真实头像；公告不计为已确认生效重置。
- 其他OpenAI分组补入Decisions API正式可用、内部代理监控历史评估，以及ChatGPT Ads新增26国；归回真实事件日期并保留适用边界。
- 专题共66条，网页与AI读取沿用同一已审内容；保留技术图谱及既有资料，不改变公开接口或数据库结构。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add the official Day 17 reset announcement and timing window, with Tibo’s post, translated quotation and verified avatar; an announcement does not count as a confirmed effective reset.
- Add Decisions API general availability, a historical internal-agent monitoring assessment and the 26-country ChatGPT Ads expansion under Other OpenAI, preserving event dates and scope.
- The topic now contains 66 reviewed entries shared by the website and AI readers; existing technical maps, content, public APIs and database structure remain compatible.
<!-- release-summary:en:end -->

对应REQ-20。所有者逐项批准四条具体文案；这是v1.16.0之后的既有内容patch，无新模块、协议或数据库迁移。网页发布与程序部署分别按实际回执验收，见[本批验证](docs/validation/2026-10-23-codex-day17-and-openai.md)。晨报、夜间维护与未来具体批次确认规则保持。

<a id="v1.16.0"></a>
## v1.16.0 · 训练、推理与系统完整技术图谱 · 2026-10-22
<!-- site-deployed:2026-10-22 -->
<!-- public-title:en: Complete technical maps of training, inference and systems -->
<!-- release-summary:zh:start -->
- 从训练、推理、系统定义出发，直接展示三张2017—2026完整横向技术图谱，保留全部93节点与43条有来源的关系。
- 节点采用“年份—技术—代表模型／项目”，支持缩放、平移、缩略导航与全屏；桌面侧栏和手机底部面板展开机制、约束、采用证据及原始资料。
- 公司高亮与旧链接定位保留完整总图；首页预览、18题目录、本地已读记录及只读接口兼容，无数据库迁移。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Start from definitions of training, inference and systems, then show three complete horizontal maps for 2017–2026, retaining all 93 milestones and 43 sourced relations.
- Summarize each milestone by year, technology and representative model or project; add zoom, pan, minimaps and full-screen reading, with desktop inspectors and mobile sheets for mechanisms, limits, adoption evidence and primary sources.
- Company highlighting and legacy deep links retain the complete maps; homepage previews, 18 articles, local reading records and read-only APIs remain compatible without a database migration.
<!-- release-summary:en:end -->

对应REQ-25-14—17，所有者已选择技术图谱demo并确认v1.16.0；先登记总览再开发。以v1.15.2为基线，本批改变主要阅读流程，按已确认minor处理。目录修订3只增补双语定义与短标题，不改既有节点事实、关系来源、日期或18题修订；原资料核对日期保持。新增兼容字段而非替换接口，旧筛选参数作为定位兼容，不再隐藏节点。可回退前端展示，不迁移数据库或清除阅读记录。

所有者随后明确授权更新部署，2026-10-22已部署至原正式域名。发布状态收尾沿用v1.16.0，不另增版本；实际检查和边界见[图谱重构验收](docs/validation/2026-10-22-evolution-complete-maps.md)。

<a id="v1.15.2"></a>
## v1.15.2 · DeepInfer推理系统技术分析 · 2026-10-22
<!-- site-deployed:2026-10-22 -->
<!-- public-title:en: DeepInfer inference-system analysis -->
<!-- release-summary:zh:start -->
- 将已获批准的DeepInfer成稿纳入技术报告精选，沿用D-207及原事件日期，新增稳定报告入口。
- 五条结论及对应论述区分模型结构、缓存、并行、动态验证与基准口径，配两张官方原图和一张数据重绘。
- 补充DeepSeek档案相关阅读；正式发布后按现有规则轮替首页四篇，旧报告仍保留全部索引。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add the approved DeepInfer analysis to featured technical reports, retaining D-207 and its original event date with a stable report URL.
- Five findings and matching arguments distinguish model architecture, caching, parallelism, dynamic verification and benchmark conventions, with two official figures and one data redraw.
- Add related reading to the DeepSeek dossier; actual publication rotates the four homepage reports while retaining older reports in the full index.
<!-- release-summary:en:end -->

对应REQ-22-7／8，用户明确认可已展示成稿并授权更新发布。以v1.15.1为基线，仅新增已确认专题、双语正文和许可配图；无新模块、主要流程或数据库迁移，按patch处理。模型报告、工程Q&A和代码版本日期分别保留；未独立复现，不将有限重放写成数学等价或把离线基准写成线上性能保证。实际备份、预览、部署和发布轮替见[验收记录](docs/validation/2026-10-22-deepinfer-analysis.md)。

<a id="v1.15.1"></a>
## v1.15.1 · Duet、平台与安全动态及两篇原始报告 · 2026-10-22
<!-- site-deployed:2026-10-22 -->
<!-- public-title:en: Duet, platform and security updates with two original report analyses -->
<!-- release-summary:zh:start -->
- 整理已选Claude Duet、Google Cloud合作、PHP修复和Claude Security动态，同步对应两份已有档案及近期总表。
- 完成所选Claude蝎毒结合蛋白研究与GPT-6.1 Sol系统卡专题，各四结论与三张重绘，保留原报告日期、实验分母及局限。
- 制作Duet中英信息卡；依据真实发布回执轮替首页报告与卡片，旧文章、全索引和分享入口保留。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Cover the selected Claude Duet, Google Cloud partnership, PHP fixes and Claude Security updates, with two existing dossiers and the complete news overview.
- Analyze the selected Claude scorpion-binder research and GPT-6.1 Sol system card through four findings and three redraws each, retaining original dates, experimental denominators and limits.
- Create the bilingual Duet card; rotate homepage reports and cards only on actual publication, retaining old articles, complete indexes and share links.
<!-- release-summary:en:end -->

接续REQ-11、REQ-6-34／REQ-11-6及REQ-22-8的10月22日具体选择：A–D、报告1／报告2、卡1全部发布。A与卡1共用D-223；B–D为D-224／D-225／D-226，分别保留未来开放与维护者主导修复口径。D-227为蝎毒结合研究，D-228为6.1 Sol补充卡；不同原报告及评测模型范围与D-194十月卡关联，不覆盖旧稿或构成重复报告。三份旧速览只取消highlight，不更改其正文、来源或旧卡图片。

以已上线并获所属批次确认的v1.15.0为基线，保留其技术演进图模块；本批只接续兼容内容、资源、验收与测试样本维护，没有新增模块、主要流程、协议或数据库迁移，按patch处理。既有信息卡回归样本保留当前文章已审译文，再合并卡片样本译文，避免旧样本漏掉后来追加的正文。未扩大模型榜单、未来选题或并行专题修改。

33表CMS备份恢复与完整性校验、11项隔离双语预览、160组数值／版本译文、八图目检和两图二维码解码已完成；接续v1.15.0后的82项相关既有回归通过。浏览器、正式资源部署、内容发布与两类首页轮替分阶段按[本批实际验收](docs/validation/2026-10-22-duet-and-two-reports.md)记录；准备或预览不算上站。

<a id="v1.15.0"></a>
## v1.15.0 · 技术演进关系图与2025—2026放大阅读 · 2026-10-22
<!-- site-deployed:2026-10-22 -->
<!-- public-title:en: Technical evolution relations and a 2025–2026 focus -->
<!-- release-summary:zh:start -->
- 三图扩充至27条路线、93个节点与43条明确关系，分别解释技术瓶颈、机制、证据与新约束。
- 重点补充2025—2026的推理训练、Agent协作、混合架构、压缩注意力、推测解码与系统进展；支持近期放大和完整历史。
- 论文、技术报告及官方工程资料对应节点；区分首发、报告修订和型号采用，保留18题与本地阅读记录。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Expand the three maps to 27 routes, 93 milestones and 43 explicit relations, explaining bottlenecks, mechanisms, evidence and new constraints.
- Highlight 2025–2026 reasoning training, agent coordination, hybrid architectures, compressed attention, speculative decoding and systems, with recent-focus and full-history views.
- Bind papers, technical reports and official engineering sources to milestones; distinguish publication, revision and model adoption while preserving 18 articles and browser reading records.
<!-- release-summary:en:end -->

对应REQ-25-9至13，所有者已确认v1.15.0。节点级筛选、时间带与关系跳转扩展既有专题阅读流程；旧节点和题目链接、18题修订、本地已读存储及既有只读接口保持兼容，无数据库迁移。所有者随后明确授权更新并部署，2026-10-22正式站已升级并通过HTTP／MCP及40个双语专题页面核验；线上浏览器连接超时，交互复验未完成；候选Kimi K3因完整报告尚未审阅不计入已收录。既有v1.14.2内容及资源保留。

实际验证与边界见[本批验收](docs/validation/2026-10-22-evolution-atlas.md)。

<a id="v1.14.2"></a>
## v1.14.2 · 已发布日报内容的源码归档与验收接续 · 2026-10-22
<!-- site-deployed:2026-10-22 -->
<!-- public-title:en: Source archive and verification for the approved daily batch -->
<!-- release-summary:zh:start -->
- 补齐已获批日报批次的三份档案源码快照、报告绘图源与真实验收记录。
- 接续并行v1.14.1的公开图片及Codex内容，保留原发布、来源日期和两类首页精选名单。
- 内容已在正式站点发布，本版完成源码与版本收尾，不新增内容发布或刷新精选时间。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Archive three approved profile snapshots, the report figure source and actual verification for the daily batch.
- Preserve the concurrent v1.14.1 public images and Codex content, including original publication/source dates and both homepage selections.
- Complete the source and version follow-up for content already published on the live site, without new publications or selection timestamps.
<!-- release-summary:en:end -->

接续REQ-11、REQ-6-34／REQ-11-6及REQ-22-8的10月21日A–D、报告1、卡1／卡2具体批准。v1.14.1资源与公开集合已包含在并行正式提交36817ac，本版以其为父提交，补齐遗漏的三份档案归档、可复现绘图源及本批验收。此前未推送的本地19fd157保留参考，不强推或移动既有标签。兼容内容／文档patch；自v1.14.0以来无新模块、主要流程或协议变化，无数据库迁移。本版不扩大为10月22日新提案的发布；其具体选择单独接续。

内容正式上站、两类首页轮替、资源部署、已通过与未完成的验证分别见[本批实际验收](docs/validation/2026-10-21-voxtral-deepinfer-self-assessment.md)。软件版本收尾不制造新的上站事件、报告修订或卡片轮替。

<a id="v1.14.1"></a>
## v1.14.1 · Codex Day 15／16与最新四项核对 · 2026-10-22
<!-- public-title:en: Codex Days 15/16 and four new reviewed updates -->
<!-- release-summary:zh:start -->
- 补齐官方Day 15重置公告与Day 16缓存改进，区分公告、账户到账和API缓存费用。
- 收录受影响账户用量修复、锁定聊天及选务信息接入；补录两版桌面修复与Agents API工具。
- 将沙箱预热归回10月9日来源日志，保留后续原帖并明确活跃回合计费；网页、概览与AI读取同源。
- 新增PHP检查技能、Dots Pro用量边界、API项目服务档位与Rosalind研究图谱；保留日期精度和官方结论边界。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add the official Day 15 reset announcement and Day 16 caching update, separating announcements, account receipt and API cache pricing.
- Cover the affected-account usage fix, locked chats and election-information integrations; backfill two desktop fixes and Agents API tooling.
- Date sandbox prewarming to its October 9 source log, retain the later post and clarify active-turn billing across web summaries and AI reading.
- Add PHP checking skills, Dots Pro usage boundaries, API project service tiers and the Rosalind research atlas with source-date precision and claim limits.
<!-- release-summary:en:end -->

对应REQ-20-3／5／8／10。所有者分两批明确批准八项新增与D-144更正、随后四项新增；延续v1.13.0后的内容维护，无新模块、主要阅读流程或协议变化，按兼容patch交付。保留并行已发布v1.14.0大模型演进专题；无数据库迁移，不改变未来内容逐批批准或晨报与夜间安排。

保留同期已发布报告和信息卡所依赖的图片及资源清单，修复初次部署遗漏资源造成的页面读取失败。实际编号、完整备份、双语预览、公开同源与部署状态见[本批验收](docs/validation/2026-10-21-codex-day16-and-backfill.md)。

<a id="v1.14.0"></a>
## v1.14.0 · 大模型技术演进与重要问题 · 2026-10-21
<!-- site-deployed:2026-10-21 -->
<!-- public-title:en: LLM technical evolution and important questions -->
<!-- release-summary:zh:start -->
- 新增2017—2026大模型专题：训练、推理、系统三张横向分支图，16条路线、31个节点与具体公司／型号证据。
- 首页展示重点，完整图支持全部节点、主线收起、节点详情开合、公司高亮与全屏阅读。
- 提供18题双语图文目录、KV容量计算器及浏览器本地已读记录；修订提示、筛选与详情返回共用稳定编号。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add a 2017–2026 LLM topic with three horizontal branching maps, 16 routes, 31 milestones and company/model-specific evidence.
- Show highlights on the homepage, with all milestones, track collapse, node details, company highlights and full-screen reading in the complete maps.
- Provide 18 bilingual illustrated questions, a KV-memory calculator and browser-local reading records with revision notices, filters and stable detail links.
<!-- release-summary:en:end -->

对应[REQ-25](FieldToFit-PM.md#req-25)。所有者已确认本次minor：新增独立专题和阅读流程，兼容既有首页、报告、公开API与MCP，无数据库迁移。单一版本化目录供前端、服务端正文与新增只读JSON使用；后续内容修订须核对来源，暂不新增CMS编辑入口或自动发布任务。阅读记录限当前浏览器，受存储可用性影响；图为筛选后的技术路线，不声称穷尽技术史。

所有者随后明确授权更新并部署，2026-10-21已部署正式站点；版本、三个MCP、40个双语专题页面、目录同源与既有入口读取通过。正式浏览器交互因连接超时未完成，保留本地双端交互验证；实际结果与已知边界见[本批验收](docs/validation/2026-10-21-llm-evolution.md)。

<a id="v1.13.2"></a>
## v1.13.2 · MiniMax、Timestral与代码行为保真报告 · 2026-10-20
<!-- site-deployed:2026-10-20 -->
<!-- public-title:en: MiniMax, Timestral and behavior-preserving coding -->
<!-- release-summary:zh:start -->
- 更新获批MiniMax M3.1 Flash、Timestral动态及对应已有档案，保留价格、许可和权重开放边界。
- 所选OpenAI代码研究复用现有事件，配四结论、同号论述与三张独立重绘，区分指标、推理条件和成本单位。
- 发布中英信息卡，报告与卡片首页按真实回执轮替，历史索引与并行Codex专题保持。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Update approved MiniMax M3.1 Flash and Timestral news with related existing profiles, retaining prices, licenses and weight-release boundaries.
- Reuse the existing event for the selected OpenAI coding research, with four findings, matching arguments and three redraws; separate metrics, effort conditions and cost units.
- Publish a bilingual card and rotate homepage reports and cards using actual receipts, preserving historical indexes and the concurrent Codex topic.
<!-- release-summary:en:end -->

接续REQ-11、REQ-6-34／REQ-11-6及REQ-22-8，保留v1.13.1独立Codex专题与v1.13.0日报能力，无数据库迁移或新主要流程。动态C与所选报告复用同一D-ID，卡1与动态A共用事件；报告2、榜单、未选卡和日程不扩大。完整生产备份与独立33表内容恢复均已核验。

实际原文、中英稿、图表、分享图、发布与首页轮替见[本批验收](docs/validation/2026-10-20-minimax-timestral-and-code.md)；保存、预览和部署不当作内容已上站。

<a id="v1.13.1"></a>
## v1.13.1 · Codex Day 15与历史公告补录 · 2026-10-20
<!-- public-title:en: Codex Day 15 and historical announcement updates -->
<!-- release-summary:zh:start -->
- 整理官方Day 15的COOKED直播公告，并补录Chrome跨标签取材与Work网页操作，保留原始事件日期。
- 收录受影响OpenCode API客户恢复说明及MultiLangBench研究，明确适用范围、来源日期和官方结果口径。
- 补充Day 14历史消息编辑后的输出与工具调用处理说明；网页、月历概览、原帖与AI读取沿用同一审核修订。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add the official Day 15 COOKED broadcast announcement and backfill Chrome tab research and Work browser actions with their original event dates.
- Cover recovery for affected OpenCode API customers and MultiLangBench research, preserving scope, source-date precision and attribution of official results.
- Clarify how Day 14 message editing treats later outputs and tool calls; keep the website, calendar summaries, source posts and AI reading on the same reviewed revision.
<!-- release-summary:en:end -->

对应REQ-20-3／5／8／10，所有者明确批准四项新增及D-195补充；延续v1.13.0的兼容内容patch，无数据库迁移、协议或主要用户流程变化。直播不是新功能，API退款不是订阅全局重置，研究指标未经本站复测；编辑后丢弃线程记录不承诺撤销已经执行的外部操作或退回用量。完整生产数据库备份已恢复并通过独立SQLite检查。

具体编号、双语预览、公开同源、增量接收及实际部署见[本批验收](docs/validation/2026-10-20-codex-day15-and-backfill.md)。

<a id="v1.13.0"></a>
## v1.13.0 · 日报内容质量与产业链行情 · 2026-10-19
<!-- site-deployed:2026-10-19 -->
<!-- public-title:en: Editorial quality and AI supply-chain markets -->
<!-- release-summary:zh:start -->
- 日报优先报道24小时新消息，明确区分近期进展与近7日观察；六个新闻栏目增加选题价值、真实日期和去重核验。
- 行情扩展至美股、A股、港股、韩股30家公司，按存储、配套、芯片制造、互联供电及平台分组，保留币种、交易日、来源及未核实缺值。
- 采用已验收的杂志式正文与双语PDF，新稿在服务端核对编辑证据和校样；旧刊内容、修订与PDF保持。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Prioritize news from the past 24 hours while clearly dating recent developments and seven-day observations; review selection value, original dates and duplication across all six news sections.
- Expand market coverage to 30 companies across the US, mainland China, Hong Kong and Korea, grouped by industry with currencies, sessions, sources and unverified fields preserved.
- Adopt the approved magazine reporting and bilingual PDFs, with server-side editorial evidence and proof checks for new editions; preserve historical copy, revisions and PDFs.
<!-- release-summary:en:end -->

对应[REQ-24-12](FieldToFit-PM.md#daily-quality-watchlist)。所有者先验收10月19日重编样刊，再确认本次minor开发与上线；延续v1.12.1读取兼容和v1.12.2独立内容更新。新稿layout_version=3，旧布局1／2继续读取，不迁移数据库或改动公开工具路径。此次更正10月19日日报使用明确授权，不扩大日常任务的自动更正权限。

开发、PDF、浏览器、正式替换及任务回读结果见[本批验收](docs/validation/2026-10-19-daily-quality.md)。

<a id="v1.12.2"></a>
## v1.12.2 · Claude平台动态、AI预期差距与信息卡 · 2026-10-19
<!-- site-deployed:2026-10-19 -->
<!-- release-summary:zh:start -->
- 发布获批的Claude企业指令读取与OpenTelemetry平台动态，并同步已有档案的采用条件，保留模型版本、价格及历史。
- 已发布所选AI预期差距报告，采用四结论、同号论述与三张本站重绘，保留样本、调查时段、问法与条件情景边界。
- 完成对应中英信息卡和稳定分享图；报告及卡片首页轮替已按实际发布回执确认，全部索引与旧链接保留。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the approved Claude instruction-access and OpenTelemetry platform updates and related profile conditions, retaining model versions, pricing and history.
- Publish the selected AI expectations report through four findings, matching arguments and three FieldToFit redraws, preserving samples, survey periods, questions and conditional-scenario boundaries.
- Publish the bilingual card and stable share images; confirm homepage rotation from actual publication receipts, retaining full indexes and old links.
<!-- release-summary:en:end -->
<!-- public-title:en: Claude updates, AI expectations and information card -->

接续REQ-11、REQ-6-31至34、REQ-22-8及REQ-23，保留v1.12.1的MCP兼容修复；本批为内容／静态资源patch，无迁移或新模块。报告按四结论与同号论述展开，三图为独立设计的本站重绘；卡片保留专用权限、账户级范围和未实测条件。未选报告、模型榜单和定时配置保持。

实际检查、资源部署、CMS发布及两类首页轮替分别记录于[本批验收](docs/validation/2026-10-19-claude-expectations-and-daily.md)，不以构建、保存或预览代替上站。

<a id="v1.12.1"></a>
## v1.12.1 · MCP兼容续读与接入诊断修复 · 2026-10-19

<!-- site-deployed:2026-10-19 -->
<!-- public-title:en:Compatible bounded MCP reading and connection diagnostics -->
<!-- release-summary:zh:start -->
- 动态、档案与报告新增可选摘要分页和完整JSON分段续读，绑定原查询、语言与内容哈希；旧地址、工具、参数及默认完整返回保持兼容。
- 本地stdio桥接补充可信证书处理，明确区分证书、DNS、超时与HTTP错误，始终验证TLS且不回显凭据。
- For your AI服务检查实际读取公开摘要，显示失败阶段与耗时；四客户端接入、双语长内容续读和排错说明同步完善。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add optional summary pagination and complete JSON chunks for news, profiles and reports, bound to query, language and content hashes. Keep existing endpoints, tools, arguments and default full results compatible.
- Improve trusted-certificate handling in the stdio bridge and distinguish certificate, DNS, timeout and HTTP failures without disabling TLS verification or revealing credentials.
- Make the For your AI check read a published summary and show the failing stage and elapsed time; update four-client setup and bilingual reading and troubleshooting guidance.
<!-- release-summary:en:end -->

对应[REQ-8-6／11／12](FieldToFit-PM.md#mcp-compatible-reading-repair)。所有者授权先更新总览、再开发验证，通过后更新部署。本批及自v1.12.0累计范围为既有读取能力兼容patch，无新完整模块、主要用户流程重构、数据库迁移或协议破坏。按先总览、后实现完成；219项相关集成、44项最终专项、五组前端行为与158次本机HTTP完整重组通过。正式站已运行v1.12.1；部署、四客户端连接、双语实读与公开数据保持的实际结果见[本批验收](docs/validation/2026-10-19-mcp-reading-repair.md)。旧配置继续兼容，完整四客户端模型聊天不作为已验证范围。

<a id="v1.12.0"></a>
## v1.12.0 · 日报九栏目与取材核验升级 · 2026-10-18

<!-- site-deployed:2026-10-18 -->
<!-- public-title:en:Nine-section daily journal and editorial evidence -->
<!-- release-summary:zh:start -->
- 日报采用九栏目顺序，热点AI产品追踪独立成栏，商业动态位于监管政策之后；网页、双语PDF和AI读取同步。
- 具身智能、基础设施与商业动态增加细分主题、中英文检索和媒体线索追溯，核对原始日期、事件阶段及融资交易口径。
- 新版取材、事件与产品记录绑定复核和PDF校样；页面隐藏实际出刊时间，后台记录与历史日报、哈希和PDF保持。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Give the daily journal nine ordered sections, with a standalone product tracker and business after policy across web, bilingual PDFs and AI reading.
- Expand robotics, infrastructure and business research through topic checks, Chinese and international searches and media leads, verifying original dates, event stages and transaction terms.
- Bind new research, event and product evidence to editorial review and PDF proofs. Hide publication timestamps on the page while preserving audit records, historical layouts, hashes and PDFs.
<!-- release-summary:en:end -->

对应[REQ-24-11](FieldToFit-PM.md#daily-nine-sections)。所有者确认九栏目及minor v1.12.0开发验证。兼容新增layout_version=2，既有JSON协议和历史期刊保持，无数据库迁移；本地GPT和免费来源继续适用，云端模型、生产配置和原私密选题日程不变。所有者随后批准以v1.12.0部署、隐藏网页初次出刊时间、同步既有定时任务，并要求重编今日刊。沿用已批准未发布批次完成收尾，保留开发提交历史，不另拆版本。149项回归、21组本地浏览器、6组语言及构建通过，最终展示调整86项相关回归通过；正式健康与MCP版本已核对。10月18日r2已按原新闻窗口发布，双语各6页PDF逐页核验且公开回读一致，r1内容与PDF保持；定时任务已同步九栏目及新核验规则，原六个时点和私密选题任务不变。新规则连续自然日准点表现仍待真实运行，见[验收记录](docs/validation/2026-10-18-daily-nine-sections.md)。

<a id="v1.11.8"></a>
## v1.11.8 · GPT-6系统卡、DeepSeek联网与获批日报 · 2026-10-18

<!-- site-deployed:2026-10-18 -->
<!-- public-title:en:GPT-6 safety analysis, DeepSeek web tools and approved daily updates -->
<!-- release-summary:zh:start -->
- 整理DeepSeek新检查点、联网工具及OpenAI／Gemini迁移提醒，同步对应档案、首页重点和完整近期动态，保留原公告日期与历史。
- 所选GPT-6十月系统卡提供四结论、同号论述与三张本站重绘，区分产品月份、长度校正和Agent边界；正式上站后轮换首页四篇，全部索引保留旧报告。
- 所选Search／Fetch信息卡沿用原动态编号，提供中英文分享图与稳定二维码；成功发布后进入首页首位，旧卡保留索引、详情及原分享链接。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Cover the DeepSeek checkpoint, web tools and OpenAI / Gemini migration notices, updating related profiles, homepage highlights and full news while retaining original dates and history.
- Present the selected GPT-6 October system card with four findings, matching arguments and three FieldToFit redraws, distinguishing product month, length adjustment and agent boundaries. Rotate homepage reports after publication and retain the full index.
- Attach the selected Search / Fetch card to the same news identity, with Chinese and English share images and stable QR links. Enter the homepage after publication and preserve older cards, details and share links.
<!-- release-summary:en:end -->

对应REQ-11、REQ-6-31至34、REQ-22-8和REQ-23。兼容内容／静态资源patch，无迁移。未选报告、未核验线索、榜单和日程不改变。现有回归改为按完整卡片集合核对总数，避免把首页三张上限误用于历史索引；备份、预览、两类实际轮换与部署状态见[验收](docs/validation/2026-10-18-gpt6-deepseek-and-daily.md)。

<a id="v1.11.7"></a>
## v1.11.7 · Day 12／13与Dots入口补录 · 2026-10-18

<!-- release-tag:unpublished -->
<!-- public-title:en:Day 12 and 13 updates and Dots entry points -->
<!-- release-summary:zh:start -->
- 整理官方Day 12的子代理上下文复用、缓存与路由优化，以及Day 13额度重置公告，分别保留10月17日与18日真实北京日期。
- 补录Dots的iOS主屏小组件与Shortcuts入口，保留已有dot权限、应用版本和通话条件；为既有Pro升级补Tibo真实转引与同款头像，不重复计事件或制造分项编号。
- 本批具体批准后沿用双语草稿、双端预览与明确发布；公告与已生效重置分开，既有新闻、信息卡、报告、图表和日程保持。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Cover official Day 12 context reuse, caching and routing improvements and the Day 13 reset announcement, retaining their genuine October 17 and 18 Beijing dates.
- Backfill Dots iOS widgets and Shortcuts with existing-access, app-version and calling conditions. Add Tibo's authentic linked post and avatar to the existing Pro update without duplicate events or invented step numbers.
- Use specifically approved bilingual drafts, matching web and AI previews and explicit publication. Keep announcements separate from confirmed effective resets and preserve existing news, cards, reports, charts and schedules.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。所有者明确回复“发布这4项（推荐）”。本批及自v1.11.0以来累计范围为兼容内容patch，无新完整模块、主要阅读流程、协议或数据库迁移；本轮不扩大未来批次发布授权。具体来源、真实回执、备份、验证及部署状态见[验收](docs/validation/2026-10-18-codex-days12-13.md)。

<a id="v1.11.6"></a>
## v1.11.6 · 三部分晨报与热点信息卡轮换 · 2026-10-17

<!-- site-deployed:2026-10-17 -->
<!-- public-title:en:Three-part briefings and information-card rotation -->
<!-- release-summary:zh:start -->
- 日报新增「热点信息卡｜今日推荐与旧卡维护」，每天主推一张、优质时最多三张；卡片、动态和报告分别选择，旧卡核对与失败如实列明。
- 新卡正式发布后与首页三张名单同事务轮换，移出的旧卡保留完整索引、详情和分享链接；普通修订不置顶，位置变化保留私密改稿与真实日期。
- 增加只读信息卡交接、统一网页与AI首页名单，以及预览和实际发布的替换回执；只有新卡正式发布成功才轮换，保存与预览保持公开名单。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add daily information-card recommendations and existing-card checks as the third briefing part: normally one recommendation, up to three when valuable. Keep news, reports and card choices separate and report actual coverage and failures.
- Rotate the three-card homepage window atomically with successful publication. Retain replaced cards in the complete index, details and share links; ordinary edits do not promote cards, and position changes preserve private drafts and genuine dates.
- Add a read-only card handoff, one homepage selection shared by web and AI, and proposed versus actual replacement receipts. Rotate only after successful publication; saving and previewing preserve public selection.
<!-- release-summary:en:end -->

对应[REQ-6-34／REQ-11-6](FieldToFit-PM.md#hot-information-cards-plan)。所有者确认三部分日报及卡片提案／选择／发布流程，授权先完善总览再开发验证；本轮不发表新卡；所有者随后明确要求“更新并部署”，本批沿用v1.11.6按实际验收收尾。本批及自v1.11.0累计范围是既有首页预览、信息卡和编辑交接的兼容增强patch，无新完整模块、主要阅读流程重构、数据迁移或协议破坏；旧rank和已审图片继续兼容。原07:30／08:00、同一安排、对话和通知保持，仅接入已确认第三部分。真实自然日、真机／微信传播与正式验收分别记录。[验证范围](docs/validation/2026-10-17-hot-card-daily-rotation.md)。

<a id="v1.11.5"></a>
## v1.11.5 · MAI-Base-2专题与十项获批动态 · 2026-10-17

<!-- site-deployed:2026-10-17 -->
<!-- public-title:en:MAI-Base-2 analysis and ten approved updates -->
<!-- release-summary:zh:start -->
- 为获选MAI-Base-2技术报告整理四条核心结论、同号论述与三张原创事实示意，区分数据曝光、等BPB计算效率及系统指标。
- 接续10月17日获批A–J十项动态、九份已有档案和七处关联事件补录，同步首页三重点、五条完整栏目速览与总表最新事件。
- 沿用正式发布后四篇报告轮替，全部精选与历史索引保留所有报告及稳定入口；保留旧事件日期、Codex专题、公开日报和模型榜单。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Present four core findings, matching arguments and three original factual diagrams for the selected MAI-Base-2 report, separating data exposure, matched-BPB compute efficiency and system metrics.
- Continue ten approved October17 updates, nine existing dossiers and seven related earlier events. Synchronize three homepage highlights, five complete-section highlights and latest-event tables.
- Reuse four-report rotation after successful publication, retaining every report and stable entry in the complete index. Preserve source dates, Codex progress, the public daily journal and model charts.
<!-- release-summary:en:end -->

对应REQ-11、REQ-6-31至33、REQ-22-8及REQ-23。本批及自v1.11.0累计范围为兼容内容／静态资源patch，无新模块、阅读流程重构、数据库迁移或日程变更。所有者明确批准A–J、报告1及更新部署；未选报告、未核验线索、榜单不发布。[实际验证与部署边界](docs/validation/2026-10-17-mai-base-and-daily.md)。

<a id="v1.11.4"></a>
## v1.11.4 · 五项获批专题更新与历史公告补录 · 2026-10-17

<!-- site-deployed:2026-10-17 -->
<!-- public-title:en:Five approved topic updates and historical announcement backfills -->
<!-- release-summary:zh:start -->
- 整理ChatGPT GPT-6 Astra Pro的并行代理与工具改进、Space协作Slides及GPT-Live API文字生成声音与九种预设，保留套餐、计费及推出范围。
- 补回10月7日Day 2后续重置处理声明与10月8日Day 3储备重置公告及确认；历史归日不变，完成帖不冒充准确生效或各账户余额，严格reset计数仍0。
- 五项经具体批准与双语三宽度、AI同源预览后发布，专题42条（24主线／18其他OpenAI）。Pro初帖与编辑时刻分开，无直接Tibo编号不填Day 12；保留既有首页图表、接口和日程。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Cover GPT-6 Astra Pro parallel agents and tool improvements in ChatGPT, collaborative Slides in Space, and GPT-Live API prompt-generated voices with nine presets, retaining plan, billing and rollout boundaries.
- Backfill the October 7 Day 2 reset-processing statement and October 8 Day 3 banked-reset announcement and confirmation. Keep historical dates; completion posts do not establish exact activation or individual balances, and the strict reset count remains zero.
- Publish five specifically approved entries after bilingual previews at three widths and matching AI previews. The topic has 42 logs (24 Codex/Work and 18 Other OpenAI). Distinguish the Pro original and edit times and omit an unsupported Day 12 label; preserve homepage charts, interfaces and schedules.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。所有者对完整五项双语文案明确回复“发布这5项（推荐）”。本批使用既有内容管理、专题与增量读取字段；结合v1.11.0以来累计显示与内容范围，判为兼容内容patch，无新模块、主要用户流程或协议变化、数据库迁移。Dots小组件只有周范围，仍留内部，不制造日级日期；社区Day 12索引不写成Tibo原帖编号。实际来源、备份、审核、验证和部署见[验收](docs/validation/2026-10-17-codex-five-updates.md)。未来新批次仍具体批准。

<a id="v1.11.3"></a>
## v1.11.3 · 首页显示完整模型原图 · 2026-10-17

<!-- site-deployed:2026-10-17 -->
<!-- public-title:en:Complete original model charts on the homepage -->
<!-- release-summary:zh:start -->
- 模型能力与价格按Artificial Analysis、Arena上下排列，每行展示一张完整原图；保留模型名称、公司颜色、引线、评分区间、坐标单位及真实日期。
- 桌面与手机均等比显示整张图，点击图表或阅读入口直达对应来源；复用完整栏目的绘图与当前已审快照，保持筛选、查找和全屏功能。
- 已部署v1.11.3；双语原图数据、来源入口、正式资源及HTTP／MCP版本通过线上直读核对，既有内容保持。双语四宽度及交互通过本机验收；线上浏览器连接超时，交互复验待补。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Display complete Artificial Analysis and Arena charts, one per row, preserving model names, company colors, label leaders, score intervals, units and genuine dates.
- Fit each full chart proportionally on desktop and mobile. Both the chart and reading link open the corresponding source; reuse the full section’s renderer and current reviewed snapshot while preserving filters, model search and fullscreen.
- Deploy v1.11.3 and verify bilingual chart data, source links, production assets and HTTP/MCP versions through direct reads, preserving existing content. Bilingual layouts at four widths and interactions passed local checks; production browser interaction checks remain pending after connection timeouts.
<!-- release-summary:en:end -->

对应[REQ-6-31](FieldToFit-PM.md#req-6-31)及[确认方案](FieldToFit-PM.md#for-you-preview-hub-plan)。先更新总览再开发验证；对v1.11.0后的累计范围判级为既有模块的兼容显示patch，无新模块、主要阅读流程重构或数据库迁移。首页读取新增只用于绘图的最小坐标字段，保留原预览image字段兼容旧读取端；完整接口与已审快照不变。原图改动先在独立工作区完成；2026-10-17所有者再次授权更新部署并允许协调并行任务。合入已发布v1.11.2后接续为v1.11.3，保留v1.11.1内容批次、v1.11.2专题和全部历史标签。实际验证见[验收记录](docs/validation/2026-10-16-model-original-preview.md)。

<a id="v1.11.2"></a>
## v1.11.2 · Codex Day 10／11及六项官方更新 · 2026-10-16

<!-- public-title:en:Codex Days 10 and 11 with six official updates -->
<!-- release-summary:zh:start -->
- 补入官方Day 10重置与完成声明、Day 11容量优化，归真实北京日期10月15日；完成声明不冒充准确生效或账户到账时刻。
- 整理CLI 0.163.0、GPT-Live-1.1语音、原生Decisions、Enterprise Sites、Rosalind学术申请及Sites建站数调整；语音复用D-155并保留已有安全分析，API尚待推出。
- 八项经具体批准、双语三宽度和AI同源预览；专题37条（21主线／16其他OpenAI），严格reset计数仍0，真实头像缓存保留出处。兼容既有首页、完整栏目、接口与日程。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add the official Day 10 reset and completion statement and Day 11 capacity improvements on their real October 15 Beijing dates. A completion post is not an exact activation or account-credit time.
- Cover CLI 0.163.0, GPT-Live-1.1 Voice, native Decisions integration, Enterprise Sites, Rosalind academic applications and Site-count changes. Reuse D-155 for Voice and retain its existing safety analysis; the Voice API remains forthcoming.
- Publish eight approved topic entries after bilingual human/AI previews at three widths. The topic has 37 logs (21 Codex/Work and 16 Other OpenAI), with zero strict resets and a provenance-backed real-avatar cache. Preserve the homepage, complete sections, compatible interfaces and schedules.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。所有者已对两项直接授权，并明确回复“这6项一并发布”。复用同事件编号与现有审核／发布及MCP流程，不另建公开来源或台账。结合v1.11.0后的累计内容改动判为兼容patch，无新模块、主要阅读流程重构、协议变化或数据库迁移；保留并行批次及其完整历史。实际来源、日期、预览、回归及部署状态见[验收](docs/validation/2026-10-16-codex-days10-11.md)。未来新批次仍具体确认。

<a id="v1.11.1"></a>
## v1.11.1 · Muse Spark Open专题与八项获批动态 · 2026-10-16

<!-- site-deployed:2026-10-16 -->
<!-- public-title:en:Muse Spark Open analysis and eight approved updates -->
<!-- release-summary:zh:start -->
- 为所选Muse Spark Open材料整理四结论、同号论述及三张本站重绘，区分部署门槛、任务计分、评测来源与局部／端到端收益。
- 接续10月16日获批A–H八项动态、六份档案与明确对应的旧事件，按优化后的首页更新动态重点、完整栏目及总表最新事件，保留原始日期和历史。
- 新专题正式发布后使用既有四篇轮换；完整报告索引继续保留全部历史，未选报告和模型榜单保持原状态。
- 保留同条目并行补充的语音与Codex出处，澄清跨日日期，并补齐已公开引用但缺失的作者头像。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Present four findings, matching arguments and three original diagrams for the selected Muse Spark Open materials, separating deployment requirements, task scoring, evidence provenance and kernel versus end-to-end gains.
- Continue the eight approved October16 A–H updates, six dossiers and explicitly related earlier events. Refresh highlights, complete sections and latest-event tables on the optimized homepage while retaining source dates and history.
- Apply the existing four-report rotation after successful publication. Keep all historical reports in the complete index and preserve unselected reports and model-chart snapshots.
- Preserve parallel Voice and Codex evidence on the same item, clarify UTC and Beijing dates, and restore its missing publicly referenced author image.
<!-- release-summary:en:end -->

源码仅导出公开白名单，并移除历史种子中的私密英文审阅说明与时间；公开正文、译文与审核指纹保持，生产私密审阅历史不修改。

对应REQ-6-31至33、REQ-11、REQ-22-8及REQ-23。本批与自v1.11.0以来累计变化均为既有模块的兼容内容／静态资源patch，无新模块、主要阅读流程重构、数据库迁移或日程变更；不改变首页七区结构。真实用户明确批准A–H、报告1及首页／详情同步、报告轮替。报告2和待核验线索不发布；不刷新AA／Arena数值。实际验证与部署状态见[本批记录](docs/validation/2026-10-16-muse-spark-and-daily.md)。

<a id="v1.11.0"></a>
## v1.11.0 · For you 七区预览与完整栏目阅读 · 2026-10-15

<!-- site-deployed:2026-10-16 -->
<!-- public-title:en:Seven homepage previews and complete reading sections -->
<!-- release-summary:zh:start -->
- 按已确认顺序组织AI日报、近期动态、热点信息卡、技术报告精选&分析、Codex日志、模型能力与价格及持续关注七区；日报和热点卡沿用原样式，近期热点一主两次，报告四篇2×2，模型双来源纵排。
- 新增动态、热点索引、Codex、模型和持续关注五个完整栏目，复用日报／报告／单条详情；保留旧链接、筛选、日期、双语切换及详情返回的阅读位置。
- 首页只读取实际预览与必要校验信息，完整内容按栏目读取；同一内容集下首页HTML及内嵌数据减少86.9%，审核内容、真实来源日期和完整HTTP／MCP接口保持兼容。
- 已正式部署v1.11.0；双语首页及五个完整栏目、三个MCP版本、静态资源与原有内容保持已通过线上直读核对。四宽度、深浅色及阅读往返通过本机验收；本轮线上浏览器连接超时，交互复验待补。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Arrange AI Daily, recent developments, information cards, selected technical reports and analysis, the Codex log, model capability and pricing, and ongoing watch in the agreed order. Keep the daily and information-card styles, use one lead and two secondary highlights, four reports in a desktop 2×2 grid, and vertically stacked model sources.
- Add five complete sections for developments, information cards, Codex, models and ongoing watch while reusing daily editions, reports and item details. Preserve old links, filters, dates, language switching and return positions.
- Load only visible previews and necessary publication checks on the homepage, then read complete content by section. Homepage HTML and embedded data are 86.9% smaller with the same records; reviewed content, genuine source dates and full HTTP/MCP interfaces remain compatible.
- Deploy v1.11.0 to production and verify both homepage languages, five complete sections, three MCP versions, static assets and preservation of existing content through direct reads. Four widths, light/dark layouts and reading round trips passed local browser checks; production browser interaction checks remain pending after connection timeouts.
<!-- release-summary:en:end -->

对应[REQ-6-31至33](FieldToFit-PM.md#for-you-preview-hub-plan)。先完善项目总览与七区确认方案，再开发并验证；所有者随后明确确认“v1.11.0，完成本地提交”。开发前和交付前结合v1.10.0以来累计变化判级：首页从完整长页改为“预览→完整栏目／条目”，构成主要阅读流程变化，以minor交付；无产品方向、核心协议或破坏性架构变更。新增路径兼容旧锚点与查询参数，不迁移数据库、不发布新内容、不修改既有审核快照。回滚可恢复既有页面呈现，并为新增路径保留兼容跳转。

相关后端125项覆盖、四组前端套件、生产构建和本机浏览器验收已完成；性能结果与冷响应／大包／真机及线上验收边界见[实际记录](docs/validation/2026-10-15-for-you-preview-hub.md)。所有者随后明确要求“去更新并部署”；2026-10-16正式站已升级v1.11.0，公开内容基线、双语12条页面、站点地图、资源及HTTP／MCP同源已验。本轮线上浏览器多次连接超时，未把本机截图或交互结果标为生产验收；详见同一验收记录。发布收尾属于本批既有版本，不另递增patch。

<a id="v1.10.4"></a>
## v1.10.4 · 首页报纸头版式 AI 日报预览 · 2026-10-15

<!-- site-deployed:2026-10-15 -->
<!-- public-title:en:Newspaper-style AI daily preview on the homepage -->
<!-- release-summary:zh:start -->
- 在For you四个阅读入口下方加入报纸头版式日报预览：真实期次、居中导读与最多三条重点，桌面横排、手机单列。
- 复用同一已发布日报快照；完整阅读和重点定位固定期次及修订，支持双语、往期归档及返回首页阅读位置。
- 将出刊／更正／撤回和北京时间跨日纳入首页更新校验，未出刊、样刊、空刊及读取失败如实展示；已正式部署v1.10.4，双语桌面与手机预览通过线上验收。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add a newspaper-style daily preview below the four For you reading links, with genuine edition dates, a centered introduction and up to three highlights in desktop columns or a mobile stack.
- Reuse the published daily snapshot and bind full-edition and story links to its date and revision, preserving language, archive access and the homepage reading position.
- Include publications, corrections, withdrawals and Beijing date changes in homepage update checks. Distinguish unpublished issues, samples, empty archives and read failures. Deployed as v1.10.4, with production acceptance of both languages on desktop and mobile widths.
<!-- release-summary:en:end -->

对应[REQ-24-10](FieldToFit-PM.md#daily-homepage-preview-plan)。所有者明确选择「报纸头版」，授权先完善项目总览表、再开发验证。开发前及交付前结合v1.10.0以来累计内容更新和报告轮换重新判级：本批复用既有日报、阅读缓存与发布流程，属于兼容展示patch，无新模块、主要流程重构、数据库迁移或破坏性接口变化。所有者随后授权“更新并部署”，正式v1.10.4已上线；10月15日r1预览与完整日报同源，双语四宽度、跳转、HTML／HTTP／MCP及原内容保持通过。不改期刊内容、生产配置或日程。实际回归、构建、浏览器及本地状态见[验收记录](docs/validation/2026-10-15-daily-preview.md)。

<a id="v1.10.3"></a>
## v1.10.3 · 首页精选报告四篇轮换与完整索引 · 2026-10-15

<!-- site-deployed:2026-10-15 -->
<!-- public-title:en:Four-report homepage rotation and complete index -->
<!-- release-summary:zh:start -->
- 实现首页固定四篇、正式发布后轮换最早一篇及全部索引保留，统一交互／无脚本网页与AI读取的精选名单和排序。
- 明确真实上站及已审实质修订口径，日常核对和文字修改不置顶，发布回执记录实际进入与移出。
- 已部署正式站并接入原晨间任务的真实发布回执；已审文章和原时点保留，连续自然日效果仍待观察。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Implement a four-report homepage window, replacement after successful publication and a complete index, sharing selection and ordering across interactive HTML, direct HTML and AI reads.
- Define genuine publication and reviewed substantive-revision dates; routine checks and copy edits do not promote reports, and receipts record actual entries and exits.
- Deploy to production and connect the existing morning task to actual publication receipts; retain reviewed articles and the original schedule. Consecutive-day operation remains under observation.
<!-- release-summary:en:end -->

对应[REQ-22-8](FieldToFit-PM.md#report-homepage-rotation-plan)，复用已有模块、审核与稳定入口，无数据库迁移。正式部署、双语网页／HTTP／MCP同源及原数据保护已验，原晨间任务已接入发布回执规则；实际结果与仍待观察的自然日边界见[验收](docs/validation/2026-10-15-report-rotation.md)。

<a id="v1.10.2"></a>
## v1.10.2 · Nano Banana2.1专题与获批动态更新 · 2026-10-15

<!-- site-deployed:2026-10-15 -->
<!-- public-title:en:Nano Banana2.1 analysis and approved daily updates -->
<!-- release-summary:zh:start -->
- 为所有者选中的Nano Banana2.1模型卡整理四结论、同号论述与三张本站重绘，分开保留人工偏好Elo、自动事实性、编辑任务和安全判断的口径。
- 接续10月15日明确批准的A–F六项动态、六项对应档案与本期速览／总表最新事件，保留原始日期、分发条件和历史版本。
- 沿用既有图文专题、双语审核与HTTP／MCP读取流程；未选报告、未核验线索与模型榜单保持原状态。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Present four findings, matching arguments and three original redraws for the owner-selected Nano Banana2.1 model card, separating human-preference Elo, automated factuality, editing tasks and safety assessments.
- Continue the six explicitly approved October15 A–F updates, six matching dossiers and overview/latest-event projections while preserving source dates, distribution conditions and historical versions.
- Retain existing report reading, bilingual review and shared HTTP/MCP data. Unselected reports, unverified leads and model charts keep their prior status.
<!-- release-summary:en:end -->

对应REQ-6／REQ-11／REQ-22／REQ-23。本批为既有模块的内容与静态图表补丁，接续已确认v1.10.0，无新模块、流程重构、数据库迁移或日程变更；具体发布与必要部署由本会话“A-F全部发布，报告1”授权。实际检查及正式状态见[本批验收](docs/validation/2026-10-15-nano-banana-and-daily.md)。

<a id="v1.10.1"></a>
## v1.10.1 · Codex Day 9存储优化与GPT-5.5退役日志 · 2026-10-15

<!-- public-title:en:Codex Day 9 storage optimization and GPT-5.5 retirement -->
<!-- release-summary:zh:start -->
- 新增D-145官方Day 9桌面状态存储优化，归北京时间10月14日07:32；60%为官方预期，附直接核对的Tibo摘录与真实头像。
- 新增D-146 GPT-5.5退役日志，适用于ChatGPT登录的Codex，API Key会话不受影响；保留10月14日来源日期，另列北京时间10月15日03:00截止。
- 两条经双语审核与三宽度双端预览发布，专题29条（17主线／12其他OpenAI），严格reset计数仍0；保留既有阅读加载优化、公开接口与日程。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add D-145 for official Day 9 desktop state-storage optimization at 07:32 Beijing time on October 14. Identify 60% as an official projection and retain a verified Tibo excerpt and real avatar.
- Add D-146 for GPT-5.5 retirement from ChatGPT-authenticated Codex; API-key sessions are unaffected. Preserve October 14 source-date precision and separately state the October 15 03:00 Beijing cutoff.
- Publish both after bilingual review and human/AI previews at three widths. The topic has 29 logs (17 Codex/Work and 12 Other OpenAI) with zero strict resets; preserve reading optimizations, compatible public interfaces and schedules.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。所有者明确批准“发布这2条”；本批沿用既有字段、审核与发布流程，自已确认v1.10.0阅读加载minor以来属于内容及证据patch，无新模块、协议变化或数据库迁移。已审生产集合以白名单同步源码，其他已发布修订仅导出、不重新发布；不扩展未来批次授权。实际核对、预览、回归与部署结果见[验收记录](docs/validation/2026-10-15-codex-day9-retirement.md)。

<a id="v1.10.0"></a>
## v1.10.0 · 阅读数据复用、详情往返与更新校验 · 2026-10-14

<!-- site-deployed:2026-10-14 -->
<!-- public-title:en:Reusable reading data, detail return and publication checks -->
<!-- release-summary:zh:start -->
- 首页直接复用随HTML提供的已审数据，报告、Codex日志与图表不再启动第二轮全量读取；折叠档案与重材料按需加载。
- 详情往返保留网址筛选、Codex日期、展开状态和阅读位置；公开数据使用有界内存缓存，普通更新提示应用，确认撤回或权限失效后清除旧内容。
- 服务器复用同请求的公开数据与处理结果，每次核对当前发布依赖后才复用缓存；完整导出重新确认可读状态，现有HTTP／MCP接口保持兼容。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Reuse reviewed data delivered with homepage HTML so reports, Codex logs and charts avoid a second full read. Load collapsed dossiers and heavy materials on demand.
- Retain URL filters, the selected Codex date, expanded sections and reading position across detail visits. Bound the in-memory public cache, prompt for ordinary updates, and clear prior content after confirmed withdrawals or access changes.
- Reuse public reads and processing within a server request, validating current publication dependencies before every cache hit. Revalidate complete exports while preserving existing HTTP and MCP contracts.
<!-- release-summary:en:end -->

对应[REQ-6-25至30](FieldToFit-PM.md#reading-loading-plan)。所有者确认v1.10.0 minor并授权开发、验证，随后明确更新并部署；本批改变公开阅读加载流程，无数据库迁移，不新增发布必经步骤。正文不写入浏览器持久存储；在线可见时每60秒、返回及回前台检查，断网／后台不保证即时获知撤回。仅会话内的位置、展开状态和网址筛选保留。实际性能、回归、浏览器证据和缺口见[阅读加载验收](docs/validation/2026-10-14-reading-loading.md)。本批已部署至正式站，公开集合与HTTP／MCP同源读取已核对；性能与浏览器验收边界见上述记录，持久化阅读快照另行对齐。

<a id="v1.9.3"></a>
## v1.9.3 · 本地GPT日报准备、核验与自动交付 · 2026-10-14

<!-- site-deployed:2026-10-14 -->
<!-- public-title:en:Local GPT preparation, review and automatic daily delivery -->
<!-- release-summary:zh:start -->
- 按所有者确认，以本机Codex GPT承接日报取材、双语写作和事实复核，不接入MiniMax或额外付费模型API。
- 新增本地稿件与证据绑定、私密双语PDF校样、逐页排版核验和09:00后自动交付，支持同稿恢复与公开回读；人工改稿、撤回和已发表修订不被自动覆盖。
- 保持原07:30／08:00私密选题、日报设计、完整收盘口径和历史样刊；本地运行依赖电脑及应用在线，逐期免费行情核实与连续真实出刊仍需观察。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Use local Codex GPT for daily research, bilingual writing and factual review as requested, without MiniMax or an additional paid model API.
- Bind local copy to evidence, provide private bilingual PDF proofs and page-by-page layout review, and deliver automatically after 09:00 with resumable preparation and public readback. Preserve owner edits, withdrawals and published revisions.
- Preserve the private 07:30/08:00 editorial task, magazine design, complete-close market basis and historical sample. Local execution requires the computer and app to be online; free quote verification and consecutive real publications remain under observation.
<!-- release-summary:en:end -->

对应[REQ-24](FieldToFit-PM.md#req-24)，补齐已批准v1.9日报模块的本地运行接入，属于兼容patch；现有人工核验接口默认语义保持，新增私密校样读取与可选本地复核／automatic参数，无数据库迁移。事实核验、任务注册、部署及真实出刊分别记账，不把定时任务创建等同完整日报验收。实际结果见[本地接入验证](docs/validation/2026-10-14-local-gpt-daily.md)及[运行指南](docs/guides/daily-journal.md)。

<a id="v1.9.2"></a>
## v1.9.2 · Gemini 4 Argon专题与获批晨报更新 · 2026-10-14

<!-- site-deployed:2026-10-14 -->
<!-- public-title:en:Gemini 4 Argon analysis and approved daily updates -->
<!-- release-summary:zh:start -->
- 为用户选中的Gemini 4 Argon模型卡专题加入四结论、同号论述与三张本站重绘，分别保留任务成绩、运行条件和安全差值的口径。
- 支持报告仅给月份的真实日期精度，兼容日级历史，不猜造首发日；编辑、网页与HTTP／MCP沿用同一数据。
- 接续今日已明确批准的A–I九项动态、七项档案、原事件后续和本期速览／总表；技术报告2／3、未核验线索和榜单保持原状态。
- 保留独立获批Codex批次已上线的英文AI JSON原文保护与窄屏身份排版修复，D-126／D-144内容及其他已审材料不覆盖。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add four findings, matching arguments and three FieldToFit redraws for the owner-selected Gemini 4 Argon model card, retaining task, execution-setting and safety-delta definitions.
- Preserve month-only report dates without inventing a first day, maintaining compatibility with daily dates and shared editor, web, HTTP and MCP data.
- Continue the nine explicitly approved A–I updates, seven dossiers, follow-up history and overview/latest-event projections; reports 2/3, unverified leads and model charts retain their existing status.
- Retain the independently approved Codex fixes for original fields in English AI JSON previews and narrow source-card headers, without overwriting D-126/D-144 or other reviewed content.
<!-- release-summary:en:end -->

对应REQ-6／REQ-11／REQ-22／REQ-23。本批为既有内容、图文资源及日期精度兼容的patch；v1.9.0完整日报minor已确认，本批不新增模块、不改日程或自动发布配置，无数据库迁移。正式部署与内容发布验收见[本批记录](docs/validation/2026-10-14-argon-and-daily.md)。

<a id="v1.9.1"></a>
## v1.9.1 · Codex重置完成更正与Agents沙箱预热 · 2026-10-14

<!-- site-deployed:2026-10-14 -->
<!-- public-title:en:Codex reset completion and Agents sandbox pre-warming -->
<!-- release-summary:zh:start -->
- 修订D-126：补入Tibo官方Day 8全球重置完成声明，正文、日历概览和原帖卡片保持同源；保留10月13日与原编号。
- 新增Agents API沙箱预热日志D-144，独立归入其他OpenAI；说明提前准备环境、未接入会话前免费与接入后容器计费边界。
- 修复英文管理预览对AI JSON内中文原帖的误翻译，并让窄屏原帖身份与标签自动分行，避免作者名逐字换行。
- 两项保留真实北京日期、官方编号及来源范围；不推造重置精确生效时刻或套餐清单，严格重置计数保持0。两项已审核发布，展示修复已验；同站月份兼容版按协调顺序接续。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Amend D-126 with Tibo’s official Day 8 global reset completion statement, updating the body, calendar overview and source card together while preserving October 13 and its ID.
- Add Agents API sandbox pre-warming as D-144 in Other OpenAI, explaining advance setup, free pre-attachment warming and standard container billing after attachment.
- Protect original-post fields in the English admin AI JSON preview and wrap narrow source-card headers so author names remain readable.
- Preserve genuine Beijing dates, official numbering and evidence boundaries. Do not invent exact reset activation or complete plan eligibility; the strict reset count remains zero. The two items are published and display fixes are verified; the coordinated month-compatible deployment follows.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。所有者明确要求“进行最后的整理并发布”，授权此前完整提案的1条新增与D-126更正；D-134为拟号，内容系统分配D-144，已有草稿不覆盖。沿用原审核发布集合、API/MCP和数据库，不新增模块、协议或迁移；自已确认v1.9.0里程碑以来，本批为内容／证据与测试基线的patch交付。原晨间及22:00／22:30安排保持。实际验证与部署结果见[本批验收](docs/validation/2026-10-14-codex-day8-prewarming.md)。

本批首次正式部署曾覆盖同站未提交的月份兼容，触发动态读取503；报告保护性撤回后读取恢复，既有Codex27条与本批两项保持。停止从旧基线继续部署；本地提交先保留v1.9.1历史，兼容v1.9.2以本提交为基线一次更新默认分支。线上完整验收在兼容版接续，不能将本地预览或部署READY视为全站读取通过。

<a id="v1.9.0"></a>
## v1.9.0 · AI日报模块与每天09:00出刊 · 2026-10-14

<!-- site-deployed:2026-10-14 -->
<!-- public-title:en:AI Daily milestone and 09:00 publication -->
<!-- release-summary:zh:start -->
- 汇总完整AI日报模块：For you首位入口、杂志页／归档、七栏目、产品追踪、最近完整收盘行情及双语杂志PDF。
- 日报目标改为每天北京时间09:00：07:45采集、08:30截稿、09:00发布、09:05回读，双语页面文案与延迟判断同步调整。
- 按所有者明确确认升级v1.9.0，增加开发前主动判断z／y／x的规则；历史版本和标签保持。本批已部署，已验收的10月13日晚间样刊及双语PDF正式发布；授权行情、采集完整性、模型接入和分钟调度仍未齐备，自动发布保持关闭。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Consolidate the complete AI Daily module: the first For you entry, magazine editions and archives, seven sections, product tracking, latest complete market closes and bilingual magazine PDFs.
- Move the daily target to 09:00 Beijing time: collect at 07:45, close the news window at 08:30, publish at 09:00 and verify at 09:05; update bilingual copy and delay detection together.
- Upgrade to v1.9.0 with explicit owner approval and require proactive patch/minor/major assessment before development. Preserve previous versions and tags. This release is deployed with the approved October 13 evening sample and bilingual PDFs. Licensed quotes, complete collection, model access and minute-level scheduling are still incomplete; automatic publication remains disabled.
<!-- release-summary:en:end -->

对应[REQ-24](FieldToFit-PM.md#req-24)。minor范围经2026-10-14所有者确认，汇总v1.8.53的完整日报能力与本轮09:00调整；无破坏性API变化，不覆盖旧标签。数据库仍为新增独立表，回滚保留历史数据。历史样刊及其PDF不改期次或实际截稿时间；08:00私密提案任务不变。正式双语页面／归档、六页PDF、HTTP／MCP同源、三个MCP版本及构建资源一致性通过；原四公开集合保持。生产自动出刊尚未启用，完整采集与行情／模型／分钟调度接入待完成。具体见[正式验收](docs/validation/2026-10-14-daily-journal.md#production-deployment)与[运行说明](docs/guides/daily-journal.md)。

<a id="v1.8.53"></a>
## v1.8.53 · AI日报正式模块与双语杂志PDF · 2026-10-14

<!-- release-tag:unpublished -->
<!-- public-title:en:AI Daily module and bilingual magazine PDFs -->
<!-- release-summary:zh:start -->
- 在For you首位加入AI日报，提供杂志式阅读、日期归档、七栏目、产品追踪和三个市场的最近完整收盘展示。
- 加入浅色刊物式PDF按钮；整期网页、双语PDF与HTTP／MCP共用不可变发布快照，支持更正、撤回与失败重试。
- 完成私密核验管理和可恢复的中午出刊程序；本地验证通过，尚未部署。行情供应授权、来源真实完整扫描、调度精度及自然日运行仍待验证，生产自动发布保持关闭。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add AI Daily as the first For you reading entry, with magazine-style editions, date archives, seven sections, product tracking and the latest complete close for three markets.
- Add a light magazine-style PDF control. Web, bilingual PDFs and HTTP/MCP use immutable publication snapshots, with corrections, withdrawal and download recovery.
- Implement private review and a resumable noon publishing pipeline. Local verification passed; this batch is not deployed. Quote redistribution, complete live source scans, scheduler precision and natural-day operation remain unverified; production automation stays disabled.
<!-- release-summary:en:end -->

对应[REQ-24](FieldToFit-PM.md#req-24)。新增独立表与接口，保留现有API、账号关闭状态、晨间安排及生产内容。PDF包含开源Noto字体及许可证；使用有界图片编码避免发布事务体积失控。未擅自升级minor、购买行情或启用生产任务。实际验证与缺口见[验收记录](docs/validation/2026-10-14-daily-journal.md)，接入与回滚见[运行说明](docs/guides/daily-journal.md)。

<a id="v1.8.52"></a>
## v1.8.52 · For your AI正式验收与远程检索连接修复 · 2026-10-13

<!-- site-deployed:2026-10-13 -->
<!-- public-title:en:For your AI release verification and remote lookup connection fix -->
<!-- release-summary:zh:start -->
- 完成For your AI接入工作台的最终交付，保留已确认标题、FieldToFit品牌图形与Codex／Claude／OpenClaw／Pi真实标志。
- 修复正式验收中发现的远程检索断连：索引读取结束后释放旧连接，再保存或恢复分页游标；不自动重试结果不确定的写入。
- 新增断连恢复与写入不重试回归，保持公开资料、API与SQLite分页语义；四客户端完整聊天验收仍未逐一完成。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Complete the For your AI workspace delivery with the approved headline, FieldToFit emblem and official marks for Codex, Claude, OpenClaw and Pi.
- Fix a remote lookup disconnect discovered during production verification: release the index transport before saving or resuming a cursor, without retrying writes whose outcome is uncertain.
- Add regressions for expired connections and lost write responses while preserving published content, public APIs and SQLite pagination semantics. Full chat acceptance in all four clients remains incomplete.
<!-- release-summary:en:end -->

对应[REQ-8-9至12](FieldToFit-PM.md#for-ai-onboarding-plan)。v1.8.51首轮正式读取通过，发布状态收尾部署随后两次检索返回500，日志定位到索引处理后旧HTTP连接断开；本版补充修复，未修改已审内容或数据库结构。74项相关回归、五组交互／六组语言与正式构建通过；正式双语页面、四标志、三个MCP及两轮双语检索／游标恢复／完整读取已通过，四公开集合保持。正式浏览器视觉因工具超时未完成。验证与部署事实见[记录](docs/validation/2026-10-13-for-ai-onboarding.md#remote-lookup-fix)。

<a id="v1.8.51"></a>
## v1.8.51 · For your AI接入工作台与四客户端引导 · 2026-10-13

<!-- site-deployed:2026-10-13 -->
<!-- public-title:en:For your AI connection workspace and four client guides -->
<!-- release-summary:zh:start -->
- For your AI采用浅色留白与局部玻璃流光，主标题为「把 FieldToFit，接入你的 AI。」，连接示意使用FieldToFit品牌图形和所选客户端真实标志。
- 为Codex、Claude、OpenClaw、Pi提供七种接入路径、官方说明与具体复制内容；Codex按所有者指定使用GPT标志，其他客户端保留官网图形及配色。
- 前置首次提问、三种使用示例和本站服务检查，保留统一搜索、资料包下载及Codex专题同步；支持双语、明暗主题、手机和无脚本指引。
- 区分网站服务可达与客户端实际连接，复制失败可手动取用；四款真实客户端的完整聊天验收仍未逐一完成。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Redesign For your AI with open spacing, subtle glass lighting and the headline “Connect FieldToFit to your AI.” The illustration uses the FieldToFit emblem and the selected client's official mark.
- Provide seven setup paths for Codex, Claude, OpenClaw and Pi, with official references and precise copy actions. Use the GPT mark for Codex as requested and retain the other clients' official geometry and colors.
- Bring the first question, three usage examples and service checks forward while retaining search, downloads and Codex topic sync. Support both languages, themes, mobile layouts and no-JavaScript guides.
- Distinguish service availability from actual client connection and provide manual copy recovery. Full chat acceptance in all four real clients remains incomplete.
<!-- release-summary:en:end -->

对应[REQ-8-10至12](FieldToFit-PM.md#for-ai-onboarding-plan)。本版汇总v1.8.49–51的已确认页面实现与两轮复审；未改变公开API、生产内容或日程。素材来源见[说明](docs/guides/brand-assets.md#client-marks)，开发与发布验证见[验收记录](docs/validation/2026-10-13-for-ai-onboarding.md#production-deployment)。2026-10-13已部署正式站；54项回归、五组交互／六组语言及正式双语HTTP／三个MCP／资源一致性通过，公开内容集合保持。正式浏览器因连接与工具超时未完成视觉复验；本地视觉验收和线上构建资源哈希已核对。

<a id="v1.8.50"></a>
## v1.8.50 · For your AI品牌图形与主标题修订 · 2026-10-13

<!-- release-tag:unpublished -->
<!-- public-title:en:For your AI brand mark and headline -->
<!-- release-summary:zh:start -->
- 将For your AI玻璃球中的f→f替换为现有FieldToFit品牌图形，保留原始比例并适配明暗主题。
- 主标题改为「把 FieldToFit，接入你的 AI。」，同步英文和无脚本页面。
- 本批按页面复审意见进行局部修订，四客户端接入步骤保持；仅本地更新，未部署。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Replace f→f in the For your AI glass sphere with the existing FieldToFit emblem, retaining its proportions in light and dark themes.
- Change the headline to “Connect FieldToFit to your AI.” with matching Chinese and no-JavaScript output.
- Apply the requested visual revision while retaining the four client guides. This batch is local and not deployed.
<!-- release-summary:en:end -->

对应[REQ-8-10](FieldToFit-PM.md#req-8-10)，按所有者页面复审意见修订标题与图形；未改变接入步骤、公开API或数据。实际验证见[本次复验](docs/validation/2026-10-13-for-ai-onboarding.md#brand-headline-review)。

<a id="v1.8.49"></a>
## v1.8.49 · For your AI接入工作台与四客户端引导 · 2026-10-13

<!-- release-tag:unpublished -->
<!-- public-title:en:For your AI connection workspace and four client guides -->
<!-- release-summary:zh:start -->
- 按已确认方向重构For your AI：浅色留白、局部玻璃流光和资料流向所选AI的示意，适配手机、桌面及明暗主题。
- 为Codex、Claude、OpenClaw、Pi提供七种接入引导，附官方说明与核对日期；首次提问、具体复制按钮和服务检查前置，保留搜索、资料包及专题同步。
- 完成双语、复制失败／异步切换保护、隔离服务读取和本地页面验证；本批未部署，未宣称四款真实客户端均已完成聊天取材验收。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Redesign For your AI with open spacing, subtle glass lighting and a source-to-client illustration, adapting to desktop, mobile, light and dark themes.
- Add seven setup paths for Codex, Claude, OpenClaw and Pi, with official references and review dates. Bring first questions, precise copy actions and service checks forward while retaining search, packages and topic sync.
- Verify bilingual output, clipboard recovery, asynchronous switching, isolated service reads and the local page. This batch is not deployed and does not claim end-to-end chat acceptance in all four clients.
<!-- release-summary:en:end -->

对应[REQ-8-10至12](FieldToFit-PM.md#for-ai-onboarding-plan)。按所有者要求先登记总览再开发验证；Claude网页／桌面与Code分开，Pi说明内置MCP与扩展差异。界面与无脚本页面复用同一客户端步骤数据，原公开API、数据库、内容与日程保持。54项相关回归、五组新交互测试、六组语言回归、构建及五宽度双语浏览器验收的实际范围见[证据](docs/validation/2026-10-13-for-ai-onboarding.md)。本批仅本地开发交付，正式站未更新。

<a id="v1.8.48"></a>
## v1.8.48 · 日报归属For you与杂志式确认 · 2026-10-13

<!-- release-tag:unpublished -->
<!-- public-title:en:Magazine briefing within For you -->
<!-- release-summary:zh:start -->
- 确认日报采用编辑部杂志式，归属For you；主导航继续保留For you和For your AI。
- 修订入口demo：将阅读AI日报放在原三个阅读入口之前，桌面四列、手机两行两列，演示进入日报及返回For you。
- 更新REQ-24与实际预览证据；本批仅方案和文档，真实样刊待验收，正式日报和自动出刊尚未开发或启用。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Confirm a magazine-style briefing within For you, retaining For you and For your AI as the two primary destinations.
- Revise the entry preview: place the daily briefing before the three existing reading links, with four desktop columns, a two-by-two mobile layout and a return path to For you.
- Update REQ-24 and preview evidence. This batch contains design and documentation only; the real sample awaits review, and production briefing pages and automatic publication remain inactive.
<!-- release-summary:en:end -->

对应[REQ-24](FieldToFit-PM.md#req-24)。替代此前增加第三主导航／手机日报标签的提案；保留既定样刊先验收规则。1024px桌面与390px手机的排列、进入／返回及宽度已实际检查，见[记录](docs/validation/2026-10-13-daily-briefing-demo.md)。没有改动正式首屏组件、公开API、数据库或日程；本批未部署，正式站最近已验版本为v1.8.47。

<a id="v1.8.47"></a>
## v1.8.47 · For you沉浸式首屏与交互球体 · 2026-10-13

<!-- site-deployed:2026-10-13 -->
<!-- public-title:en:Immersive For you hero with an interactive sphere -->
<!-- release-summary:zh:start -->
- For you首屏采用已确认的横幅布局，配合夕阳城市、玻璃球、密集光点与FieldToFit环绕文字。
- 球体默认持续运动，保留指针流光与点击能量波；按要求移除交互提示和播放按钮，支持减少动态效果与静态回退。
- 精简双语导读，按实际内容宽度适配桌面和手机，保留三阅读入口、目录及我关注的切换。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Introduce the approved immersive For you banner with a sunset city, glass sphere, dense light points and orbiting FieldToFit lettering.
- Animate by default with pointer trails and click pulses; remove the interaction hint and playback button as requested, while supporting reduced motion and a static fallback.
- Refine the bilingual introduction and adapt to the available content width, preserving all three reading links, contents navigation and the Following filter transition.
<!-- release-summary:en:end -->

对应[REQ-6-23／24](FieldToFit-PM.md#for-you-hero-proposal)。所有者明确授权最终开发、验证通过后更新发布，并确认无第二项补充。现有API、数据库、模型图表与审核流程保持；新增公开场景素材留有来源与哈希记录。本地构建、75项相关回归、最终17项搜索正文复验、动画生命周期与双语多尺寸检查通过；正式v1.8.47、三个MCP版本、双语服务端正文、四个公开集合保持及四图哈希核对通过。正式浏览器连接超时，未将本地画面冒充线上视觉复验；实际结果与边界见[本批证据](docs/validation/2026-10-13-for-you-hero.md)。

<a id="v1.8.46"></a>
## v1.8.46 · For you横幅方向与交互视觉对齐 · 2026-10-13

<!-- release-tag:unpublished -->
<!-- public-title:en:For you immersive banner and interactive visual alignment -->
<!-- release-summary:zh:start -->
- 按所有者选择，将REQ-6-23／24明确为横幅沉浸布局，其余大致排版保留。
- 补充接近a16z参考的玻璃球、城市纵深、环绕品牌文字、球面流光与点击能量波，并记录新版对话预览的实际检查。
- 本批为方案与文档更新；新版质感待审阅，正式组件未开发、未部署。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Align REQ-6-23/24 with the owner's selected immersive banner layout, retaining the broadly accepted arrangement.
- Specify a reference-quality glass sphere, city depth, orbiting brand lettering, surface trails and click pulses, with actual checks of the revised conversation preview.
- Update the proposal and documentation only. The revised visual awaits review; production components remain unimplemented and undeployed.
<!-- release-summary:en:end -->

对应[REQ-6-23／24](FieldToFit-PM.md#for-you-hero-proposal)。预览使用参考场景纹理与独立交互渲染，不声称逐像素1:1复刻；素材未加入正式资源，未改公共API、数据库或内容审核。保留并行v1.8.44／45日报方案提交，本批顺延为v1.8.46。实际验证与未验边界见[本次记录](docs/validation/2026-10-13-for-you-hero-proposal.md)。正式站最近已验版本仍为v1.8.42，本轮未复验生产。

<a id="v1.8.45"></a>
## v1.8.45 · 日报版式与入口demo对齐 · 2026-10-13

<!-- release-tag:unpublished -->
<!-- public-title:en:Daily briefing design and entry-point previews -->
<!-- release-summary:zh:start -->
- 记录所有者已选择先验收一期样刊，再按约定规则每天自动发布；真实样刊尚未验收，自动发布尚未启用。
- 完成编辑部杂志式、卡片仪表盘式两种对话内demo，以及桌面侧栏、首页导读下方和手机底部的日报入口示意。
- 推荐美股最近收盘、A股上午收盘与港股11:30盘中快照；视觉、入口及行情仍待对齐，正式页面未开发、未部署。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Record the owner's choice to review one complete sample issue before enabling daily publication under agreed rules. The real sample remains unreviewed and automatic publication is inactive.
- Complete two in-conversation previews, using magazine and card-dashboard layouts, plus desktop sidebar, home-page and mobile navigation entry demonstrations.
- Recommend the latest US close, A-share morning close and an 11:30 Hong Kong intraday snapshot. Design, placement and market conventions await alignment; production pages remain unimplemented and undeployed.
<!-- release-summary:en:end -->

对应[REQ-24](FieldToFit-PM.md#req-24)。本批只交付对话内交互demo及需求／版本文档，不包含真实日报内容或网站功能改动。示例标题、产品版本、日期及模拟行情明确标记为设计示例。现有公开API、数据库、生产内容与定时安排保持；实际预览范围与未验证项见[本次记录](docs/validation/2026-10-13-daily-briefing-demo.md)。

<a id="v1.8.44"></a>
## v1.8.44 · AI日报需求与中午出刊方案登记 · 2026-10-13

<!-- release-tag:unpublished -->
<!-- public-title:en:AI daily briefing requirements and noon publication proposal -->
<!-- release-summary:zh:start -->
- 新增REQ-24及八个子项：独立日报页、七个栏目与11维度覆盖、热点产品版本表、市场快照及每天北京时间12:00出刊目标。
- 提出编辑部杂志式阅读、提前取材与定时出刊、双语及AI同源读取，并明确日报自动发布与既有审核规则需要单独对齐。
- 本批仅登记需求与方案；页面未开发、定时任务未创建、未部署，正式站保留此前已验版本。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register REQ-24 and eight subrequirements for a daily briefing page, seven sections covering eleven dimensions, product versions, market snapshots and a daily noon publication target in Asia/Shanghai.
- Propose a magazine-style reading layout, advance preparation, scheduled publication and matching bilingual website and AI access, with daily-specific publication rules still requiring owner alignment.
- Deliver requirements and a proposal only. The page is unimplemented, no schedule has been created, and the previously verified production version remains in place.
<!-- release-summary:en:end -->

对应[REQ-24](FieldToFit-PM.md#req-24)。仅需求、版本与双语文档登记，无公共API、数据库、生产内容或日程变更。参考日报未能直接读取，未宣称完成其视觉核对；当前旧日报路由、现行调度与人工双语门槛已核对。实际证据及检查见[本次记录](docs/validation/2026-10-13-daily-briefing-proposal.md)。视觉、发布权限与行情口径仍待所有者决定；正式站最近已验版本为v1.8.42，本批未重新执行生产检查。

<a id="v1.8.43"></a>
## v1.8.43 · For you首屏需求与视觉方案登记 · 2026-10-13

<!-- release-tag:unpublished -->
<!-- public-title:en:For you hero requirements and visual proposal -->
<!-- release-summary:zh:start -->
- 登记REQ-6-23／24：优化For you首屏导读与阅读入口，加入与FieldToFit主题相容的AI观察球体视觉。
- 提供导读与观察球、横幅沉浸两种待对齐方案，明确标题、短简介、五类资料与每日检查说明的呈现。
- 本批仅交付需求及文档；方案尚未确认，正式组件未开发、未部署，正式站仍为此前已验版本。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Register REQ-6-23/24 for a clearer For you hero and reading links, with an AI observation sphere suited to FieldToFit.
- Propose split reading-and-sphere and immersive-banner layouts, covering the title, short introduction, five resource types and source-check wording.
- Deliver requirements and documentation only. The proposal awaits alignment; production components remain unimplemented and undeployed, with the previously verified site version retained.
<!-- release-summary:en:end -->

对应[REQ-6-23／24](FieldToFit-PM.md#for-you-hero-proposal)。参考a16z页面及用户截图的视觉构图，未引入排名数据；对话独立示意不代表正式组件或最终素材。仅需求、源码版本与双语发布文档登记，无公共API、数据库、生产内容或日程变更。实际核对和检查见[本次记录](docs/validation/2026-10-13-for-you-hero-proposal.md)。所有者尚未确认方案，未开发或部署；正式站最近已验版本仍为v1.8.42。

<a id="v1.8.42"></a>
## v1.8.42 · Muse Wonder模型卡图文与晨报内容 · 2026-10-13

<!-- site-deployed:2026-10-13 -->
<!-- public-title:en:Muse Wonder model-card analysis and reviewed daily updates -->
<!-- release-summary:zh:start -->
- 发布Muse Wonder模型卡专题，以四条结论与三张本站重绘解释长期记忆、工作流评分和安全缓解边界。
- 新增Muse Wonder、nanoMuse 1.0.4、Strata 0.1.43.1、Pi 1.2.0、Deep Agents 0.7.24与Hermes 0.21.7动态，同步五项档案、本期速览和最新事件。
- 中英文桌面／手机图文与AI读取核对一致，保留原始事件日期、历史版本和未复现实验的说明。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the Muse Wonder model-card analysis, with four findings and three FieldToFit redraws explaining memory scope, workflow scoring and safety mitigations.
- Add updates for Muse Wonder, nanoMuse 1.0.4, Strata 0.1.43.1, Pi 1.2.0, Deep Agents 0.7.24 and Hermes 0.21.7, synchronizing five dossiers, the overview and latest events.
- Verify bilingual desktop/mobile reading and matching AI data, retaining original event dates, historical versions and the limits of unreproduced experiments.
<!-- release-summary:en:end -->

对应REQ-6／REQ-11／REQ-22／REQ-23。本批保留并行Codex v1.8.41提交与标签，整合后以v1.8.42交付；文章和事件日期不因版本合并改写。仅新增已选择专题所需PNG与来源清单，沿用现有内容审核、双语预览和发布接口，无数据库迁移；原图与全文仅链接。39项相关回归、专题本地六组及正式四组中英文／桌面手机图文、普通内容本地44项与正式16项浏览器阅读通过；六条动态、五项档案与D-133已正式发布，三图哈希、12个对象两种语言HTTP／MCP／服务端正文及三个MCP版本核对通过，五项最新事件同步，榜单与旧报告保留。实际结果见[本批验收](docs/validation/2026-10-13-muse-wonder-and-daily.md)。

正式v1.8.42采用收窄清单：保持此前已批准且实际部署的Codex源数据基线，仅更新本批已公开专题参考和必要版本／发布元数据；四个完整公开集合、三个MCP版本及三图哈希复验通过。源码保留并行Codex已发表快照和双方历史；104项相关回归通过。

<a id="v1.8.41"></a>
## v1.8.41 · Codex官方Day 7／8与重置确认补记 · 2026-10-13

<!-- site-deployed:2026-10-13 -->
<!-- public-title:en:Codex official Days 7 and 8, with reset confirmation -->
<!-- release-summary:zh:start -->
- 补录官方Day 7：GPT-6.1 Sol在Codex／Work的默认上下文扩至500k，订阅用量免长上下文附加费；不扩大为API或购买点数优惠。
- 补录官方Day 8全球重置公告，保留PST时间表述；D-123补入官方Day 6已全部传播的确认，仍归10月11日。
- 正文、概览、真实头像及原帖卡片同源更新，专题共26条；已生效重置计数不推造，正常MCP位置接收两条新增及一条更正。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add official Day 7: a 500k default GPT-6.1 Sol context in Codex / Work and no long-context surcharge on subscription usage, without extending the statement to API or purchased credits.
- Add the official Day 8 global-reset announcement with its PST wording; amend D-123 with official Day 6's fully-propagated confirmation while retaining October 11.
- Keep articles, overviews, real avatars and original-post cards on one reviewed source, with 26 topic records; preserve the strict reset counter and receive two additions plus one amendment through the normal MCP checkpoint.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。所有者明确批准“2条新增＋D-123更正”；不扩展未来批次授权。北京日期与官方Day独立保存；确认帖发布时间不冒充准确生效开始时刻，未逐档说明的套餐／用量窗口不补造。原有公开接口兼容，无数据库迁移。源码导出保留此前已审核发布的内容及信息卡，不重新发布其他记录；实际预览、回归、MCP与部署结果见[本批验收](docs/validation/2026-10-13-codex-days7-8.md)。日程目标22:00／22:30保持，延后heartbeat和本次人工验收不代表准点执行已通过。

<a id="v1.8.40"></a>
## v1.8.40 · 热点信息卡按需展开 · 2026-10-12

<!-- site-deployed:2026-10-12 -->
<!-- public-title:en:Information cards with on-demand details -->
<!-- release-summary:zh:start -->
- 热点信息卡默认隐藏人群与采用条件，鼠标移入或键盘聚焦时展开，离开后收起；触屏可通过明确按钮展开与收起。
- 卡面取消旋转，保留悬停放大与反光；三列卡片加宽，展开单张时其他卡片保持紧凑。
- 首批Claude Cowork、ChatGPT × Devin与Haiku 5.5信息卡已上线，提供中英文分层解读、官方证据和人工分享图。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Information cards initially hide audience and adoption conditions, revealing them on hover or keyboard focus. An explicit button lets touch readers expand and collapse them.
- Cards stay flat while retaining hover enlargement and glare. Wider cards keep the three-column layout, and expanding one leaves its neighbors compact.
- Publish the first Claude Cowork, ChatGPT × Devin and Haiku 5.5 cards, with bilingual layered explanations, official evidence and manually prepared share images.
<!-- release-summary:en:end -->

对应REQ-6-22，调整预览信息层级与宽度；官方证据、阅读入口和待更新提示保持可见，完整详情与人工图片不变。2026-10-12部署v1.8.40；2026-10-13按所有者明确授权发布三张已预览卡片，仅为三个既有动态补充信息卡及相应双语审核，不覆盖原正文或事件日期；无需数据库迁移。79项相关回归、117项本地交互检查、正式版本／三MCP、双语详情及六张PNG校验通过；线上浏览器已验首页展开，详情往返超时及真机传播仍待验。实际结果见[按需展开与正式验收](docs/validation/2026-10-12-hot-card-disclosure.md)。

<a id="v1.8.39"></a>
## v1.8.39 · 热点信息卡转正放大 · 2026-10-12

<!-- release-tag:unpublished -->
<!-- public-title:en:Information cards that turn forward on hover -->
<!-- release-summary:zh:start -->
- 三列热点信息卡默认轻微倾斜陈列，鼠标移入时平滑转正、上浮并放大，移开后回到原姿态。
- 加强边缘厚度和阴影，增加关键变化图形区高度；反光随鼠标移动，卡面保持正向阅读。
- 键盘聚焦同样转正；窄屏、触屏和减少动态效果模式保持静态。本批仅本地更新，尚未部署。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Three-column information cards rest at subtle angles, smoothly face forward and enlarge on hover, and return to their resting positions on exit.
- Stronger edge depth, shadows and a taller key-change panel give the cards more dimension. Only the glare follows the pointer while the text stays front-facing.
- Keyboard focus also brings cards forward. Narrow layouts, touch devices and reduced-motion mode stay static. This batch remains local and undeployed.
<!-- release-summary:en:end -->

对应REQ-6-22，替换此前悬停跟随倾斜的表现，保留三列自适应、内容与阅读入口；901–1100px窗口将首页目录收为按钮，避免挤占三列。无接口或数据迁移；实际结果见[转正放大验收](docs/validation/2026-10-12-hot-card-presentation.md)。

<a id="v1.8.38"></a>
## v1.8.38 · 热点信息卡三列自适应 · 2026-10-12

<!-- release-tag:unpublished -->
<!-- public-title:en:Responsive three-column information cards -->
<!-- release-summary:zh:start -->
- 热点信息卡按阅读区域的实际宽度排版，空间足够时一排三张，修复较窄桌面窗口被提前切为单列的问题。
- 卡片留白、标题、图形区和镭射边框随卡宽调整；同排等宽等高，正文保持可读字号，手机窄屏采用单列。
- 保留镭射动效、完整内容及原有阅读入口；本批完成本地验证，尚未部署或正式发布首批卡片。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Arrange information cards using the reading area's actual width, keeping three cards per row when space permits instead of switching narrow desktop windows to one column too early.
- Adapt padding, headings, artwork and foil borders to each card's width, with equal-sized cards per row, readable body text and a single column on narrow screens.
- Preserve holographic effects, complete content and reading links. This batch is locally validated, without deployment or initial production card publication.
<!-- release-summary:en:end -->

对应REQ-6-22。仅调整信息卡响应式样式，无接口、内容、图片资源或数据库变更。实际尺寸与阅读检查见[三列布局验收](docs/validation/2026-10-12-hot-card-layout.md)。

<a id="v1.8.37"></a>
## v1.8.37 · 热点信息卡镭射收藏样式 · 2026-10-12

<!-- release-tag:unpublished -->
<!-- public-title:en:Holographic information cards -->
<!-- release-summary:zh:start -->
- 热点信息卡采用已确认的镭射收藏样式，加入渐变边框、关键变化图形区与官方证据入口。
- 鼠标悬停时卡面轻微倾斜、分层浮起并反光；离开后复位，触屏与减少动态效果模式保持静态阅读。
- 保留三张精选、双语详情、人工分享图和原位返回；本批仅本地开发验证，尚未部署或发布首批卡片。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Restyle information cards with the approved holographic collectible design, including foil borders, a key-change panel and official evidence links.
- Add pointer-driven tilt, depth and glare with a smooth reset; preserve static reading on touch devices and when reduced motion is requested.
- Retain three editorial selections, bilingual details, manual share images and return navigation. This batch is locally developed and validated, with no deployment or initial card publication.
<!-- release-summary:en:end -->

对应REQ-6-22，按所有者选定的镭射收藏卡方案完成前端增强。动效采用本地CSS与指针处理，无新增运行依赖、数据字段或迁移，不改变内容修订、图片绑定及审核发布规则。实际验证与待验范围见[镭射样式验收](docs/validation/2026-10-12-hot-card-motion.md)。

<a id="v1.8.36"></a>
## v1.8.36 · 热点信息卡 · 2026-10-12

<!-- release-tag:unpublished -->
<!-- public-title:en:Information cards for important product updates -->
<!-- release-summary:zh:start -->
- 新增REQ-6-22热点信息卡：本期速览下独立精选区域、详情分层解读、全部卡片筛选与人工分享图保存。
- 复用双语草稿／审核／发布流程，校验图片与文案版本；待更正暂停下载，轮换与原日期分别维护。
- 完成三组双语样稿、六张分享图及本地验证；本批未部署，首批卡片尚未正式发布。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add REQ-6-22 information cards below At a glance, with layered detail reading, an archive filter and manually prepared share images.
- Reuse bilingual drafts, review and publication; bind images to copy revisions, pause downloads during corrections and preserve original dates when rotating selections.
- Prepare three bilingual samples and six share images with local validation. This batch is not deployed and the first cards are not published to production.
<!-- release-summary:en:end -->

对应REQ-6-22，关联REQ-10／11／23。新增可选hot_card字段、静态PNG及登记清单；旧文章／接口兼容，无数据库迁移，既有日程不变，无自动发布或在线生成器。实际64项回归、101项浏览器检查、二维码及待验范围见[验收记录](docs/validation/2026-10-12-hot-information-cards.md)，维护方法见[信息卡指南](docs/guides/hot-information-cards.md)。

<a id="v1.8.35"></a>
## v1.8.35 · 技术报告默认展示最新四篇 · 2026-10-12

<!-- public-title:en:Show the four latest selected reports -->
<!-- release-summary:zh:start -->
- 技术报告精选&分析默认按收录／修订时间倒序展示最新四篇，修复仅显示三篇的问题。
- 首页不再因报告原始日期超过30天而隐藏卡片。
- 不足四篇时显示实际数量，全部精选与历史索引继续可用。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Show the four latest selected technical reports by collection or revision date, fixing the three-card limit.
- Keep homepage cards visible when original reports exceed 30 days.
- Show the available reports when fewer than four exist, retaining the full report and history index.
<!-- release-summary:en:end -->

对应REQ-22-1／3，按所有者要求修复默认展示数量；不足四篇时展示实际条数。保留真实日期、历史分类、报告正文和公开API，无数据库迁移。验证与网站状态见[四篇报告展示验收](docs/validation/2026-10-12-report-cards.md)；所有者已授权更新并部署，结果以验收记录为准。

<a id="v1.8.34"></a>
## v1.8.34 · 更新日志、开源入口与日报同步 · 2026-10-12

<!-- public-title:en:Changelog, open source and daily updates -->
<!-- public-summary:zh:start -->
- 新增站内更新日志，按版本倒序查看日期、主要变化和完整说明。
- 「内容管理」下方增加 FieldToFit 图标与 OPEN SOURCE 小框，点击直达开源仓库。
- 日报新增项目的开发者、用途与动态关联同步到持续关注总览。
<!-- public-summary:zh:end -->
<!-- public-summary:en:start -->
- Read dated releases, highlights and full notes in the new on-site changelog, newest first.
- Open the source repository from the compact FieldToFit icon and OPEN SOURCE link below Content management.
- Keep developers, purposes and related developments for new daily selections in the watch overview.
<!-- public-summary:en:end -->
<!-- public-details:zh:start -->
更新日志在「关于 FieldToFit」下方，手机通过「更多」进入；支持版本直达、历史加载和中英文阅读。页面打开期间每分钟及回到前台检查新记录，提示后可更新并保留阅读位置；读取失败可重试。

网站与开源仓库的更新记录保持同步。当前运行版本单独标示；历史只有明确上线证据才标为已上线，原始日期保持不变。开源小框沿用本站品牌图标，轻量呈现，电脑与手机均可直接打开仓库。
<!-- public-details:zh:end -->
<!-- public-details:en:start -->
Find the changelog below About FieldToFit or in More on mobile. It supports direct version links, earlier releases and both languages. While visible, the page checks for updates every minute and when returning to the foreground, then lets you refresh without losing your reading position. Failed reads can be retried.

The site and source repository share the same release history. The running version is marked separately; earlier deployments are marked only with explicit evidence, preserving original dates. The compact source link uses the FieldToFit brand mark and opens the repository on desktop and mobile.
<!-- public-details:en:end -->
<!-- release-summary:zh:start -->
- 新增REQ-12-5／6：站内双语时间线更新日志、发布后更新提示，以及内容管理下方的品牌OPEN SOURCE小框。
- 登记 nanoMuse 与 Durable Actors 总表开发者、用途，关联已审动态。
- 后续动态发布同步持续更新栏目标题与本期速览，保留原始事件日期与历史。
- 日报动态与技术报告分别选择；新报告优先主流模型、产品官方材料。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Implement REQ-12-5/6: a bilingual release timeline, update notices after releases and a branded OPEN SOURCE link below Content management.
- Add reviewed developer and purpose labels for nanoMuse and Durable Actors, linked to reviewed events.
- Subsequent news publications update the ongoing-update title and highlights while retaining original event dates and history.
- Keep daily content and report selections separate; favor official technical reports for mainstream models and products.
<!-- release-summary:en:end -->

- 所有者具体批准2026-10-12 A–D及相关本期速览／总表同步；普通动态、对应档案与技术报告选择分开。新报告优先主流大模型、主流产品官方材料。
- 仅补充已核对象的总览标签和新闻发布时的栏目元数据；不更改榜单数值、历史事件日期或未选报告。无需数据库迁移。
- 日报验证和正式内容结果见[内容验收](docs/validation/2026-10-12-briefing-publication.md)。此前仅内容发布授权下的整站部署被拒绝；所有者随后明确要求「可以 去更新并部署」，批准本批整站更新；保留并行已发布的v1.8.32／33后，以v1.8.34交付。REQ-12-5／6实现、实际验证和最终部署结果见[更新日志验收](docs/validation/2026-10-12-changelog.md)。无需数据库迁移。

<a id="v1.8.33"></a>
## v1.8.33 · 2026-10-12 · MiMo-V2.6 技术报告图文专题

<!-- site-deployed:2026-10-12 -->
<!-- public-title:en:MiMo-V2.6 technical report and original figures -->

<!-- release-summary:zh:start -->
- 发布主人选中的 MiMo-V2.6 报告专题，包含四条核心结论、同号论述与完整双语分析。
- 新增四张原创训练端点、评分、路由和 MOPD2 图表，保留实验条件与来源位置。
- 训练过程与最终检查点、RL 费用与 API 价格分别表达；原始全文仅链接。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Publish the owner-selected MiMo-V2.6 report with four core findings, matching arguments and complete bilingual analysis.
- Add four original figures for training endpoints, grading, routing and MOPD2, with experimental settings and source locations.
- Distinguish training from final checkpoints and RL costs from API prices; link to upstream full text only.
<!-- release-summary:en:end -->

对应REQ-22，选择具体报告即授权整理、预览、验证、发布及必要资源部署。本批从正式v1.8.32接续，不纳入此前待批准的日报栏目／总表代码。无数据库迁移；图像资源及清单随v1.8.33上线，正文D-124已按既有后台双语预览、审核与发布流程公开；正式三宽度图文、定位、放大与AI分享通过。实际结果见[报告验收](docs/validation/2026-10-12-mimo-report.md)。

<a id="v1.8.32"></a>
## v1.8.32 · Codex重置公告补录与英文搜索 · 2026-10-12

<!-- site-deployed:2026-10-12 -->
<!-- public-title:en:Codex reset announcement and English search -->

<!-- release-summary:zh:start -->
- 补录Tibo官方Day 6全球额度重置公告，归北京时间10月11日、日历Day 7；概览、正文及主帖／回复卡片保持一致。
- 重置公告与已生效重置分开判断；保留原帖时间依据和真实头像，不推造套餐、EOD时区或实际生效时刻。
- 修复英文动态搜索读取记录专属已审译文的问题；MCP正常位置接收一条新增，随后空续读，专题24条。
<!-- release-summary:zh:end -->
<!-- release-summary:en:start -->
- Add Tibo's official Day 6 global usage-reset announcement on October 11 Beijing time, calendar Day 7, with matching overview, article and original-post/reply cards.
- Distinguish verified reset announcements from confirmed-effective resets; preserve timestamp evidence and the real avatar without inventing plans, an EOD timezone or an effective time.
- Fix English news search to use each record's reviewed translation; the normal MCP checkpoint receives one addition followed by an empty read, with 24 topic records.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。所有者明确授权重新搜索整理、更新并部署已对齐的Day 6公告；仅D-123为本批新内容，不扩展未来自动发布授权。announcement沿用既有字段，已生效reset校验／计数保持，无数据库迁移或公开接口破坏。源码导出同时保留既有已审生产内容；并行日报的未完成代码在本批隔离工作区之外。85项回归、构建、仓库检查及正式中英三宽度、HTTP／MCP同源与英文搜索通过；v1.8.32已部署，结果见[本批验收](docs/validation/2026-10-12-codex-reset-announcement.md)。北京时间22:00／22:30准点执行仍未通过，不将提示回读或人工发布写成调度修复。

<a id="v1.8.30"></a>
## v1.8.30 · 模型专题入口与初代历史 · 2026-10-12

<!-- site-deployed:2026-10-12 -->
<!-- public-title:en:Model topic links and first-generation history -->

### 更新重点

<!-- release-summary:zh:start -->
- ChatGPT／Claude名称与开发方下增加图标式“进入专题”按钮，沿用现有专题地址，桌面与手机均可使用。
- 两家大事记分别从2018年初代GPT和2023年初代Claude开始，补入40个有官方出处的主要历史节点；模型发布与产品上线分开记录。
- 默认显示初代且详情收起，新增年份跳转及“看最新”，手机时间轴内纵向滚动；价格保留首发口径及必要条件，未核实项为“-”。
- 历史节点与本站独立事件分开，双语HTTP／MCP同源、撤回与修订保护保留；已部署v1.8.30，正式双语HTTP／MCP、资源一致性与数据保持已验；生产浏览器交互仍受超时限制。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add an illustrated Explore link below the ChatGPT/Claude name and developer, using existing topic URLs on desktop and mobile.
- Start the timelines with the original GPT in 2018 and Claude in 2023, adding 40 source-backed historical milestones while separating model releases from product launches.
- Start at the first generation with details collapsed; add year navigation and Latest, with an internally scrolling mobile timeline. Preserve launch pricing and conditions, leaving unverified prices as dashes.
- Keep historical milestones separate from FieldToFit event articles, with shared bilingual HTTP/MCP data and withdrawal/revision protection. Deployed as v1.8.30; production bilingual HTTP/MCP, asset consistency and data preservation checks pass. Production browser interaction remains limited by timeouts.
<!-- release-summary:en:end -->

对应[REQ-6-19／20](FieldToFit-PM.md#watch-overview-evolution-plan)，根据所有者指定的两个专题补充入口及历史，不新增候选主题或独立D-文章。原稳定URL、原始内容、私密草稿和数据库结构保持；历史模型没有商业API时不补零价，当前报价不回填首发价。实际来源、验证和限制见[专题历史验收](docs/validation/2026-10-12-watch-history.md)。

<a id="v1.8.29"></a>
## v1.8.29 · 持续关注总览与模型大事记 · 2026-10-12

<!-- site-deployed:2026-10-12 -->
<!-- public-title:en:Watch overviews and model milestones -->

### 更新重点

<!-- release-summary:zh:start -->
- 实现REQ-6-18至21：五类持续关注增加四列总览，ChatGPT／Claude置顶；通用模型用途为“-”，每项最近事件均保留有效记录和链接。
- 大事记按模型在上、产品在下排列，模型框显示发布时API价格，详情默认收起；手机改为纵向倒序，保留键盘与单节点展开。
- FieldToFit事件按日期倒序展示摘要，解读独立展开，可继续读取全部历史并从完整文章返回阅读位置；旧档案、材料与修订保留。
- 网页与AI接口同源、双语兼容；事件优先级采用近期编辑重点，现无可比较的热度排名。已部署v1.8.29，正式双语接口、三MCP与数据保持已验；线上浏览器交互复验因超时未完成。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Implement REQ-6-18 through 21: four-column overviews for all five watch groups, with ChatGPT/Claude pinned, dashes for generic-model purpose, and a linked record in every recent-event cell.
- Place model milestones above the timeline and products below, with historical launch API prices and initially closed details; mobile uses a newest-first vertical layout with keyboard support and one open node.
- Present dated FieldToFit events with summaries, independent notes, complete history loading and return-to-reading navigation; preserve existing dossiers, materials and revisions.
- Share bilingual reading data across the website and AI API. Recent editorial highlights are used because comparable popularity data is unavailable. Deployed as v1.8.29 with production bilingual API/MCP and data-preservation checks passed; production browser interaction checks remain incomplete after timeouts.
<!-- release-summary:en:end -->

所有者已确认开发并授权更新部署，最终范围见[REQ-6-18至21](FieldToFit-PM.md#watch-overview-evolution-plan)，实际验证见[持续关注验收](docs/validation/2026-10-12-watch-reading.md)。本批使用新增读取字段，不改稳定CW-/D-网址、原始材料和权限；仓库ChatGPT名称保留GPT别名，旧公开修订仍保留其当时名称。新增分类及事件摘要从已审内容整理；参考图只用于布局，没有照抄图中日期或价格。2026-10-12按所有者授权将正式站升级至v1.8.29；无数据库迁移或新内容发布，原公开内容、私密草稿和历史保持。正式环境与验收限制见[部署记录](docs/validation/2026-10-12-watch-reading.md#production-deployment)。

<a id="v1.8.28"></a>
## v1.8.28 · 模型图表自适应原生全屏与持续关注方案 · 2026-10-12

<!-- site-deployed:2026-10-12 -->
<!-- public-title:en:Adaptive fullscreen model charts -->

### 更新重点

<!-- release-summary:zh:start -->
- 修订REQ-6-18至21：总览无实质信息显示“-”，采用四列设计；详情改名ChatGPT／Claude，删除版本路线。
- 第二轮大事记默认仅显示发布日期／型号／价格，点击查看重大更新；重做日期式事件列表，具体视觉与价格口径待对齐。
- 实现REQ-7-7：两张模型图以带展开图标的圆角“全屏查看”按钮替换“放大查看”，原生全屏默认适应屏幕，完整显示名称、坐标、来源与日期；保留筛选并支持退出恢复。
- 图表全屏已部署v1.8.28，正式版本、三MCP及原数据保持已验；持续关注方案保留为独立待交付范围。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Refine REQ-6-18 through 21 with four-column overviews and dashes for uninformative cells; rename the detail views ChatGPT/Claude and remove version routes.
- Show release date, model and price in initially collapsed milestone nodes, with major updates on click; redesign the dated event list for owner alignment.
- Implement REQ-7-7: a rounded View fullscreen button with an expand icon opens either chart in native fullscreen, fitting all model names, axes, attribution and dates to the screen by default, with filters and exit restoration preserved.
- Chart fullscreen is deployed as v1.8.28; production versions, all three MCP endpoints and unchanged public data are verified. Watch-view proposals remain a separate pending delivery.
<!-- release-summary:en:end -->

具体方案、验收条件及本轮核对范围统一记录于[项目管理文档](FieldToFit-PM.md#watch-overview-evolution-plan)。本地代码和既有档案已核对；线上页面读取未成功，不记为生产验收。对话内示意使用既有条目的局部布局样例，不宣称完整历史；参考图片仅作布局参考。现有接口、数据库、凭据、公开内容、历史和日程均保留。本项第二轮方案待对齐，持续关注新功能、补录内容和正式发布尚未执行。第二轮明确采用“-”规则和新命名，取消第一轮版本路线；保留真实历史，价格样例不是当前报价。

新增[REQ-7-7全屏需求与验收](FieldToFit-PM.md#req-7-7-plan)：已替换网页内dialog放大实现，增加原生全屏、默认一屏自适应、按需筛选／缩放、退出位置与焦点恢复以及失败提示。实际浏览器、回归及构建结果见[本地全屏验收](docs/validation/2026-10-11-chart-fullscreen.md)。原坐标域与公开快照保持，无接口或数据迁移。2026-10-12按所有者授权完成正式部署，沿用同批v1.8.28；[正式验收](docs/validation/2026-10-11-chart-fullscreen.md#production-deployment)记录实际环境与范围。

<a id="v1.8.27"></a>
## v1.8.27 · 语言切换等待与失败保护 · 2026-10-11

### 更新重点

<!-- release-summary:zh:start -->
- 补齐REQ-23切换保护：新语言正文读取完成前不显示或导出上一语言数据，失败不回退中文。
- 保留筛选和后台未保存原稿；异步读取后恢复阅读锚点或滚动位置，读者的新操作优先。
- 六类前端状态回归及四秒延迟浏览器场景通过；正式部署与验收结果见同一英文验收记录。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Complete REQ-23 switching guards: pending or failed reads cannot display or export data from the previous language.
- Preserve filters and unsaved canonical editor data; restore the reading anchor or scroll position after the response, with reader actions taking priority.
- Verify six frontend state scenarios and a four-second delayed browser read; production deployment and checks are recorded in the same English validation document.
<!-- release-summary:en:end -->

在v1.8.26首次正式部署的中英切换复验中，发现旧中文资料在英文响应返回前仍可短暂显示或导出。公共读取现在从切换后的第一次渲染起要求数据语言匹配，等待及失败保持明确状态，已取消的旧响应不能覆盖当前语言。私密编辑继续读取原稿，不因界面切换重置未保存输入。此补丁不修改正文、翻译词条、公开修订、数据库表或凭据；继承v1.8.26全量翻译与已验行为。正式health及三个MCP为1.8.27，中英文完整集合HTTP／MCP、25个英文入口与实际档案下载通过，原内容／私密草稿／历史保留。实际结果及保留边界见[全站英文验收](docs/validation/2026-10-11-complete-english.md)。

<a id="v1.8.26"></a>
## v1.8.26 · 全站英文正文与双语发布审核 · 2026-10-11

### 更新重点

<!-- release-summary:zh:start -->
- 完成REQ-23：英文界面、119条动态、51项档案、5篇报告及可访问历史逐项补齐；新增稳定/en分享与服务端英文正文。
- 公开HTTP／MCP、复制、下载及材料包采用同版英文；原始证据、编号、出处和真实日期保留，缺译或过期返回明确错误。
- 新增绑定源稿的英文审核与双语双端预览，覆盖发布、合并、采集及公开说明；完成隔离回归和全量核对；已按所有者授权正式部署，切换保护随后补于v1.8.27。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Implement REQ-23: complete English interface and reviewed translations for 119 developments, 51 profiles, five reports and readable history, with stable /en links and server-rendered English.
- Use the same English revision for public HTTP/MCP, copying, downloads and bundles; preserve original evidence, identities, sources and dates, with explicit errors for missing or stale translations.
- Add source-bound English review and bilingual previews for publication, merging, intake and public notes; complete isolated regression and corpus checks. Deploy this batch with owner authorization; v1.8.27 subsequently adds switching guards.
<!-- release-summary:en:end -->

对应[REQ-23及七子项](FieldToFit-PM.md#req-23)。所有者确认开发验证并选择继续本地逐项翻译。本批保留中文默认接口、公开权限及原文定位，英语使用同一对象的已审修订；草稿变化取消旧审核，历史使用各自译文。仅重新确认相同英文不改变内容更新日期。修复跨条目引用小结的更正入口校验上下文。两张本站报告示意提供英文SVG，上游原图保真。无需新增数据库表或外部翻译服务；账户关闭、案例pending。实际验证及未验范围见[全站英文验收](docs/validation/2026-10-11-complete-english.md)，维护方式见[双语指南](docs/guides/english-content.md)。已按所有者“更新并部署”授权正式部署；线上切换复验发现响应等待期间旧语言数据残留，随后由v1.8.27补齐保护。所有者英文全文最终验收与真实自然日增量流程待验。

<a id="v1.8.25"></a>
## v1.8.25 · 差异处置上线与全站英文需求登记 · 2026-10-11

### 更新重点

<!-- release-summary:zh:start -->
- 发布此前v1.8.24完成的私密差异处置与历史，支持不采纳、证据已撤回、理由恢复及跨日同证据去重。
- 正式数据库先完整备份再幂等新增处置表，保留原公开内容、私密草稿及核对历史。
- 登记REQ-23全站英文完整切换，核对正文、报告、档案和AI取材的中文缺口，提出存量翻译与双语审核方案供所有者确认。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Ship the private difference dispositions and history completed in v1.8.24, including declined or withdrawn evidence, reasoned reopening and cross-day evidence deduplication.
- Back up the production database before an idempotent addition of the disposition table, preserving published content, private drafts and check history.
- Register REQ-23 for complete English site content, audit gaps in reports, profiles and AI materials, and propose reviewed backfills and bilingual publication for owner alignment.
<!-- release-summary:en:end -->

对应[REQ-19／REQ-10](FieldToFit-PM.md#req-19)与新增[REQ-23](FieldToFit-PM.md#req-23)。处置功能沿用v1.8.24已验实现，本批补充需求、版本及正式交付记录；英文切换仅检查和方案登记，未实现翻译或发布新英文正文。新增私密表不改公开HTTP／MCP契约；账户关闭、应用案例pending及新内容逐项确认边界保持。正式交付结果见[部署与英文检查](docs/validation/2026-10-11-deployment-english-audit.md)，正式health及三个MCP均为1.8.25，处置表可用与权限、已发布119条动态／51项档案／5篇报告全文及模型图表保持已验。

<a id="v1.8.24"></a>
## v1.8.24 · 私密核对差异处置与历史 · 2026-10-11

<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 后台核对差异增加“不采纳／证据已撤回”及手动恢复，必填理由与复查条件，原证据和每次处理历史保留。
- 相同证据跨日退出待办，新的实际核对证据重新进入；整页哈希或引用位置变化不自动推翻原决定。
- 更新提案关联当前差异并复核处理版本，防止已关闭或过期差异继续进入草稿；处理记录仅后台可见。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add private difference dispositions for declined or withdrawn evidence and manual reopening, with required reasons, recheck conditions and preserved evidence and action history.
- Keep identical evidence out of the cross-day pending queue and admit newly reviewed evidence; whole-page hashes or quote offsets alone do not overturn a disposition.
- Validate current findings and handling versions before preparing or continuing update proposals and linking drafts; disposition records remain administrator-only.
<!-- release-summary:en:end -->

对应[REQ-19-2／REQ-19-3及REQ-10-1](FieldToFit-PM.md#req-19)。扩展既有私密后台及提案流程，新增一张追加处置表，旧记录派生差异身份并保留原核对历史；现有维护升级幂等建表，备份纳入新表。处置动作不修改公开内容、日期、模型图表或当日核对完成数。公开HTTP／MCP契约保留，注册与应用案例范围保持。具体方案及实际开发、隔离验证与未验范围见[本批验收](docs/validation/2026-10-11-check-decisions.md)；本批源码尚未正式部署，既有站点最近已验版本仍为v1.8.23。

<a id="v1.8.23"></a>
## v1.8.23 · Agent行动边界精选分析 · 2026-10-11

### 更新重点

<!-- release-summary:zh:start -->
- 按所有者选择的报告2，整理Anthropic意外模型行为调查：四个编号观点及对应论述，区分案例、作者判断与本站分析。
- 增加两张本站示意，解释四类行动边界与分层防护；保留10月9日原报告日期、无发生率分母及未独立复现的局限。
- 完成同批A–F发布和Hermes Agent／Claude Agent SDK档案补录，沿用现有审核、稳定入口和网页／AI同源内容。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Curate the owner's selected report 2 on Anthropic's unintended model actions with four numbered findings and arguments, separating observed cases, author judgments and FieldToFit analysis.
- Add two original diagrams on action boundaries and layered defenses, retaining the October 9 source date, missing incidence denominators and independent-verification limits.
- Complete the approved A–F publications and Hermes Agent / Claude Agent SDK profile updates through existing review, stable links and shared web/AI content.
<!-- release-summary:en:end -->

对应[REQ-22](FieldToFit-PM.md#req-22)。普通A–F与所选报告2分别记录真实决定，不扩大到未选报告、待核验线索或榜单。原报告仅链接；上传上游全文的私密检查被自动审批拦截，该回执保留缺口，不伪造通过。无数据库迁移或公开接口修改；实际备份、双端预览、发布、部署与核对见[本批验收](docs/validation/2026-10-11-action-boundaries.md)。

<a id="v1.8.22"></a>
## v1.8.22 · ChatGPT连接Devin专题补录 · 2026-10-11

### 更新重点

<!-- release-summary:zh:start -->
- 按所有者批准发布D-113：ChatGPT个人订阅可连接Devin，保留付费Devin资格、支持模型和额度回退边界。
- 归回10月10日其他OpenAI，附Tibo原帖摘录、真实头像与中英概览；专题23条，网页、API及MCP共享已审修订。
- 同步此前已发布的三条新闻与D-26修订至源码，保留原生产集合、读取材料及既有维护日程。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish owner-approved D-113 on connecting personal ChatGPT plans to Devin, retaining paid-Devin eligibility, supported-model limits and quota fallback.
- File the event under other OpenAI on October 10 with Tibo's excerpt, verified real avatar and bilingual overview; the 23-item topic shares its reviewed revision across web, API and MCP.
- Export three earlier publications and the D-26 revision to source, preserving production content, approved reading materials and existing maintenance schedules.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。仅这一条新候选获明确批准；不把连接写成赠送Devin订阅，不推断地区范围，不增加未确认生效的Day 6重置。源种子同步既有D-109至D-111与D-26已审修订，不重新发布旧记录。无数据库迁移或公开接口变更；实际预览、来源、发布与部署结果见[本批验收](docs/validation/2026-10-11-codex-devin.md)。

<a id="v1.8.21"></a>
## v1.8.21 · SelfSearch精选分析与每日选题机制 · 2026-10-10

### 更新重点

<!-- release-summary:zh:start -->
- 按所有者选择的今日报告1，整理SelfSearch v2：路线全貌、四个编号核心观点及对应论述，展开工具演进、实验费用与跨模型迁移。
- 增加四张本站重绘／示意，保留真实报告日期、模型配置、任务子集和共同成功费用分母，明确反例与未独立复现边界。
- 沉淀每天推荐2–3篇、选择一篇后整理验证发布的机制；普通日报与报告选择分开，沿用既有审核、稳定入口及网页／AI同源内容。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Curate the owner's selection of today's report 1, SelfSearch v2, with a route overview and four numbered findings and arguments on tool evolution, experimental costs and model transfer.
- Add four original redraws and diagrams, retaining genuine report dates, model configurations, task subsets and shared-success cost denominators, with counterexamples and replication limits.
- Document daily recommendations of 2–3 reports and organization, verification and publication after selecting one; separate ordinary news approval from report selection and retain review, stable links and shared web/AI content.
<!-- release-summary:en:end -->

对应[REQ-22](FieldToFit-PM.md#req-22)、[REQ-22-6](FieldToFit-PM.md#req-22-6)及[REQ-22-7](FieldToFit-PM.md#req-22-7)。仅报告1获选择；未选择报告不创建网站草稿。SelfSearch首次为9月29日、v2为9月30日，未核实v2实质差异，不用10月10日整理时间制造新论文日期。图形为本站设计，不将arXiv非独占许可当作原图转载许可。无数据库迁移或公开接口变更；实际验证和发布结果见[本批验收](docs/validation/2026-10-10-selfsearch.md)。

<a id="v1.8.20"></a>
## v1.8.20 · Codex官方Day 5与Windows更新 · 2026-10-10

### 更新重点

<!-- release-summary:zh:start -->
- 按所有者批准的四条增量整理输入预测Pro测试、Dots手机与任务跟进、Windows MXC沙箱及CLI 0.162.1修复，保留各自真实日期与适用条件。
- Dots保留“官方Day 5”并独立归其他OpenAI；修正后台分组对官方编号的限制，其他OpenAI编号须关联同事件已核对的Tibo主公告。
- 沿用真实头像、原帖摘录、双语概览及保存／双端预览／复核／发布流程，网站、API与MCP共享同一已审修订。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Curate four owner-approved updates: the Pro composer-prediction beta, Dots mobile and task follow-ups, the Windows MXC sandbox and CLI 0.162.1 fixes, retaining genuine dates and eligibility.
- Keep Dots' official Day 5 in the separate other-OpenAI group; allow its official number only with a reviewed Tibo primary post for the same event.
- Retain real avatars, original excerpts, bilingual overviews and save/dual-preview/review/publish gates, with the same reviewed revision across the website, API and MCP.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)，仅本批四条获准内容；Windows归10月9日22:59，其余三项归10月10日。没有编号Roundup则不制造5.1／5.2；预测免费不等于发送后的任务免费，MXC保留设备与策略限制。重置证据不足继续留内部。源种子同时补齐此前已正式发布的D-100至D-104及已获批准的读取材料，不重新发布或更改其生产内容。The seed export also catches up five existing publications and their already-approved readable materials without republishing or changing production records. 无数据库迁移、公开接口兼容；实际验收和发布状态见[本批记录](docs/validation/2026-10-10-codex-updates.md)。

<a id="v1.8.19"></a>
## v1.8.19 · a16z消费AI使用与付费分析 · 2026-10-09

### 更新重点

<!-- release-summary:zh:start -->
- 按已对齐的消费AI选题，整理a16z 10月5日第7版报告：四个编号核心观点、对应论述、重点标记与独立本站判断。
- 配三张核验数据重绘图及一张阅读示意，明确美国面板、指标单位、真实报告／数据日期和原始出处；区分购买观察与未来判断。
- 图表放大与后台说明兼容原图、本站重绘和示意；沿用已有审核、稳定网址、修订与网页／AI同源流程。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Curate the owner-aligned October 5 a16z consumer report with four numbered findings, matching arguments, highlights and separate editorial interpretation.
- Add three verified-statistic redraws and one reading diagram, retaining US panel scope, units, genuine report/data dates and sources; separate purchase observations from future hypotheses.
- Make figure enlargement and editor guidance accurate for originals, redraws and diagrams, retaining review, stable links, history and shared web/AI evidence.
<!-- release-summary:en:end -->

对应[REQ-22](FieldToFit-PM.md#req-22)及[REQ-22-7](FieldToFit-PM.md#req-22-7)。仅整理已对齐的首篇消费AI报告，企业使用与Agent缓存仍为后续提案。配图是本站图形设计，不套用a16z开放许可，也不将面板消费写成总营收／全球普及或生产力。新参考文案不会自动导入或发布，无数据库迁移；实际检查与正式上线结果见[本批验收](docs/validation/2026-10-09-a16z-consumer.md)。

<a id="v1.8.18"></a>
## v1.8.18 · 技术报告精选与分析栏目命名 · 2026-10-09
### 更新重点

<!-- release-summary:zh:start -->
- 将近期栏目、目录、报告索引和AI入口统一为“技术报告精选&分析”，同步后台编辑、无脚本页面与双语说明。
- 保留原有稳定网址、图文阅读、公开修订和同源接口；栏目改名不改变已审报告内容。
- 核对a16z 10月5日消费AI报告、9月30日State of Markets II与10月8日OpenRouter补充数据，具体选题待所有者对齐。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Rename the recent section, contents, report index and AI entry to “Selected Technical Reports & Analysis”, with matching editor, no-script pages and bilingual documentation.
- Preserve stable links, illustrated reading, public revisions and shared interfaces; the category rename leaves reviewed reports intact.
- Review the October 5 a16z consumer report, September 30 State of Markets II and October 8 OpenRouter update; proposed topics await owner alignment.
<!-- release-summary:en:end -->

对应[REQ-22](FieldToFit-PM.md#req-22)，沿用原有报告维护与审核流程。近期使用分析区分访问、付费、输出token和缓存token，不从单平台或美国面板外推全球采用或生产力。报告选题与配图方案仅供对齐，未创建新网站草稿／发布；本批标题和兼容验收见[实际记录](docs/validation/2026-10-09-report-selection.md)。

<a id="v1.8.17"></a>
## v1.8.17 · 技术地图结论与图文论述 · 2026-10-09

### 更新重点

<!-- release-summary:zh:start -->
- 落实路线全貌、居中大标题、编号核心结论及同编号展开论述，保留手机连线、图文定位和段落分享入口。
- 正文编辑、原报告图表放大、重点标记和独立编辑判断纳入现有审核与修订；网页、HTTP、MCP和无脚本页面同源。
- 沿用已审Agent in a Bottle入口补齐四观点、原图2／3／4和表1；旧地图、真实报告日期、单位、来源与首次发表记录保持兼容。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Implement route overviews, centered large headings, numbered findings and matching arguments, retaining mobile graph edges, reading navigation and section links.
- Add reviewed text editing, original figure enlargement, highlights and separate editorial judgment to existing publication and revision workflows; share evidence across web, HTTP, MCP and no-script pages.
- Expand the reviewed Agent in a Bottle entry with four findings, figures 2–4 and table 1, preserving older maps, genuine report dates, units, citations and first-publication history.
<!-- release-summary:en:end -->

对应[REQ-22-7](FieldToFit-PM.md#req-22-7)。展示形式与内容字段沉淀到[地图维护指南](docs/guides/technical-maps.md#report-reading)，可选reading配置兼容旧公开协议，无新增数据库表。沿用D-103既有问题，不另建重复地图；PNG保留原图数值／坐标／图例／图注并核对许可与哈希。真实本地与正式结果见[本批验收](docs/validation/2026-10-09-map-reading.md)，正式部署与内容修订状态以该记录为准；真机、屏幕阅读器及目标读者理解效果仍待独立验收。

<a id="v1.8.16"></a>
## v1.8.16 · Codex已审日志与并行展示方案整合 · 2026-10-09

### 更新重点

<!-- release-summary:zh:start -->
- 保留D-98官方Day 4即时纠偏／Sol Ultrafast与D-99 CLI 0.162.0，专题18条、真实10月9日与网页／API／MCP同源保持。
- 整合原报告图表、重点标记及编号结论／对应论述的已提交方案文档，保留原图来源、页码、许可和实际示意验证边界；新展示仍未开发。
- 保留双方完整提交历史，最终以v1.8.16统一前后端、双语README与发布记录；原v1.8.14标签和已审数据库记录保持。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Keep D-98 official Day 4 steering/Ultrafast and D-99 CLI 0.162.0, the 18-log topic, genuine October 9 Beijing dates and aligned web/API/MCP data.
- Integrate the committed report screenshots, highlights and numbered findings/arguments proposals, preserving sources, page numbers, licenses and actual prototype validation boundaries; the new design remains unbuilt.
- Preserve both commit histories and align final v1.8.16 backend/frontend versions, bilingual READMEs and release records; retain the published v1.8.14 tag and reviewed database content.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)及[REQ-22-7](FieldToFit-PM.md#req-22-7)。v1.8.14两条日志已审发布；v1.8.15是本批实际通过复验的中间部署，尚未形成独立整合交付提交。最终直接合并已完成的541c559（含81b1f81）方案历史，避免另建重复v1.8.15交付。并行工作流已发布D-100至D-103及三个持续关注档案修订，保留其生产集合；本聊天不认领其来源核验，新闻源导出由其原流程完成。原专题18条保持，0重置。最终v1.8.16正式部署、75项回归、三宽度／两MCP及正常游标空续读通过，见[实际验收](docs/validation/2026-10-09-codex-updates.md)。

<a id="v1.8.15"></a>
## v1.8.15 · 编号结论与对应论述展示方案 · 2026-10-09
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 按所有者要求将REQ-22-7大标题居中放大，报告正文首先列出编号核心结论，再按相同编号和观点标题展开。
- 将案例重组为四观点与对应论述，多观点使用编号分点；保留原图表、高亮、作者／本站判断区分和图文定位。
- 仅修订对话示意、需求及版本文档；正式展示未开发、未部署，待审报告未发布，正式站最近已验仍为v1.8.11。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Follow the owner's direction to enlarge and center REQ-22-7 headings, lead report text with numbered findings, and expand each under a matching number and title.
- Reorganize the example into four findings and corresponding arguments with numbered supporting points, retaining original figures, highlights, attribution and map/text navigation.
- Revise the conversation example, requirement and version documents only; the redesign remains unbuilt and undeployed, the report is unpublished, and production was last verified at v1.8.11.
<!-- release-summary:en:end -->

对应[REQ-22-7](FieldToFit-PM.md#req-22-7)。本批落实用户对文字展示的四项要求，将原方法／评测／结果栏目改为四个真实核心观点的结论与对应论述；核心结论、编号、原图和段落出处绑定，本站判断单独标注。实际示意与文档检查见[本次记录](FieldToFit-PM.md#req-22-7-review)。正式组件、数据库、公开内容及自动化未改；未部署、未推送发布标签。

<a id="v1.8.14"></a>
## v1.8.14 · Codex官方Day 4与CLI 0.162.0日志发布 · 2026-10-09

### 更新重点

<!-- release-summary:zh:start -->
- 发布D-98官方Day 4双项日志：即时纠偏与GPT-6.1 Sol Ultrafast按原帖顺序展示，保留适用套餐、API范围和速度／计费口径。
- 发布D-99 CLI 0.162.0正式版本日志；两项真实北京时间均归10月9日日历Day 5，原始10月8日日期及官方编号分别保留。
- 专题增至18条（9项Codex／Work、9项其他OpenAI），同步月历、日历条、Tibo原帖／真实头像与HTML/API/MCP及AI交接，不重复统计同一发布或未核实重置。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish D-98 as one official Day 4 log, keeping faster steering before GPT-6.1 Sol Ultrafast and distinguishing plan eligibility, API access, performance claims, and billing.
- Publish the stable CLI 0.162.0 release as D-99. Both genuine Beijing timestamps fall on October 9, calendar Day 5, while retaining the original October 8 dates and separate official numbering.
- Expand the topic to 18 logs, split nine Codex/Work and nine other OpenAI, with calendar, date strip, genuine Tibo portrait/posts, HTML, API, MCP, and AI handoff from one publication source.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。所有者明确批准本批两条文案，通过既有保存→双端预览→提交复核→明确发布流程上线。99条动态、49项持续关注；原97条动态、全部持续关注及模型图表保持。仅内容及版本文档变化，无数据库迁移或公开接口变更。保留已独立提交的v1.8.12／v1.8.13方案文档历史，其地图展示仍未开发／部署。本批真实验收见[记录](docs/validation/2026-10-09-codex-updates.md)；v1.8.14正式部署、75项回归、三宽度／两MCP同源及原位置两项增量／空续读均通过。

<a id="v1.8.13"></a>
## v1.8.13 · 路线全貌与报告重点解读方案修订 · 2026-10-09
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 按所有者选择将REQ-22-7改为路线全貌优先，图下连续整理原技术报告重点，默认读法已对齐，内容密度与交互继续确认。
- 明确方法、测试／比较、关键结果、失败与边界、采用判断五部分，配机制／实验图、条件与原文位置，并提供图和正文双向定位。
- 更新真实报告交互示意与需求／版本文档；网站展示未开发、未部署，正式站最近已验仍为v1.8.11，待审报告没有自动发布。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Follow the owner's selection of a route overview as the REQ-22-7 entry point, followed by continuous technical-report highlights; the reading order is aligned while depth and interactions remain under review.
- Define five sections covering mechanisms, evaluation and baselines, key results, failures and limits, and adoption considerations, with diagrams, conditions, citations and two-way map/text navigation.
- Update the source-backed interactive example and requirement/version documentation only; the website redesign is unbuilt and undeployed, production was last verified at v1.8.11, and the pending report has not been published automatically.
<!-- release-summary:en:end -->

对应[REQ-22-7](FieldToFit-PM.md#req-22-7)。用户确认路线全貌主入口并要求下方整理报告重点，本批落实方案与交互示意，未实现正式组件或改变公开报告内容。作者事实与本站解读、样本／全量、费用估计及章节位置分别保留。实际文档和示意验证见[本次记录](FieldToFit-PM.md#req-22-7-review)；正文深度及交互继续对齐，未部署、未推送发布标签。

<a id="v1.8.12"></a>
## v1.8.12 · 技术地图图文展示需求与方案登记 · 2026-10-09
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 新增REQ-22-7「图文展示与分层阅读」，推荐默认图文解读与可探索路线全貌，保留真实报告日期、配置和原文位置。
- 明确机制缩略图、图文段落、同条件实验图、节点／解释／证据联动和手机路径阅读的首期范围；图片复用与原数据、AI同源兼容纳入验收。
- 仅登记待对齐方案与对话交互示意，同步22项主REQ／141项子REQ和版本文档；网站展示未开发、未部署，正式站最近已验仍为v1.8.11。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add REQ-22-7 for illustrated technical maps and layered reading, proposing a narrative default and an explorable route overview while retaining genuine report dates, configurations and citations.
- Define mechanism thumbnails, illustrated sections, comparable experiment charts, linked nodes/explanations/evidence and mobile path reading; include image reuse and compatibility with reviewed data and AI access in acceptance criteria.
- Record the proposal and an in-conversation interactive example only, synchronize 22 main requirements and 141 children plus version documentation; the website redesign is unbuilt and undeployed, with v1.8.11 the last verified production release.
<!-- release-summary:en:end -->

对应[REQ-22-7](FieldToFit-PM.md#req-22-7)。用户要求新增展示优化REQ并对齐方案，本批保留现有地图功能状态；读法、图文节奏与首期范围待所有者确认。仅需求和版本文档变化，无网站实现、快照、数据库或公开接口变化；未部署、未推送发布标签。实际源码现状、登记及检查见[本次核对](FieldToFit-PM.md#req-22-7-review)，正式界面和读者理解验收待实现后执行。

<a id="v1.8.11"></a>
## v1.8.11 · Codex专题10月8日补录与既有动态补充 · 2026-10-08

### 更新重点

<!-- release-summary:zh:start -->
- 补录CLI 0.161.0、iOS 1.2026.272与Tibo官方Day 3的Cloud加更；保留真实北京时间与来源日期精度，Cloud加更显示在10月8日。
- 新增Teens笔记交互测验，复用D-91补充chat-latest快照与关联原帖；主线7项、其他OpenAI9项，共16条已审日志，不发布范围未明的重置或未来预告。
- 同步紧凑月历、日历条、真实Tibo头像及原帖、HTML/API/MCP与AI交接；Day 2总结的2.1—2.4顺序保持。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Backfill CLI 0.161.0, iOS 1.2026.272 and Tibo's official Day 3 Cloud encore, retaining genuine Beijing timestamps and source-date precision; the encore appears on October 8.
- Add interactive quizzes from teens' notes and reuse D-91 for the chat-latest snapshot and related posts: seven Codex/Work logs and nine other OpenAI logs, with no unsupported resets or future announcements.
- Keep the compact calendar, date strip, genuine Tibo portrait and source posts aligned across HTML, API, MCP and AI handoff; retain the Day 2 roundup's 2.1–2.4 order.
<!-- release-summary:en:end -->

对应REQ-20。用户明确批准末轮核对后发布4条新增与D-91补充，正式内容已通过既有管理保存→双端预览→提交复核→明确发布流程。97条动态、49项持续关注；D-94至D-97新增，D-91同编号修订。无数据库迁移或公开接口变更。发布过程中并行v1.8.10已上线公司多选；本批快进合并其完整提交后继续交付，保留已发布图表功能与历史。实际来源、预览及发布证据见[本批验收](docs/validation/2026-10-08-codex-updates.md)。最终111项回归、正式三宽度及HTML／API／两MCP逐字段复验、客户端5项增量和空续读均通过，v1.8.11已部署。

<a id="v1.8.10"></a>
## v1.8.10 · 模型图表任意公司多选 · 2026-10-08

### 更新重点

<!-- release-summary:zh:start -->
- AA与Arena支持任意公司组合，包含“其他”；按钮独立选中／取消，取消最后一家恢复全部，保留全部公司和各家旗舰快捷入口。
- 多选随网址保存、刷新和来源切换保留；旧单公司／旗舰链接兼容，搜索、数值表及缺项清单同步筛选，固定坐标与来源快照保持。
- 放大窗口提供同一套公司多选、搜索与重置控件；完善REQ-7-6方案，44项回归、生产构建及本地／正式各14组浏览器验收通过，已部署v1.8.10。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- AA and Arena support arbitrary company combinations, including Other. Toggle companies independently, restore all after removing the last, and retain All companies and Company flagships shortcuts.
- Preserve selections in URLs, across reloads and source switches, with legacy company/flagship links supported. Search, values and coverage tables follow the selection while coordinates and reviewed snapshots stay consistent.
- Add shared company, search and reset controls to enlarged charts. Complete the REQ-7-6 design; 44 regression tests, the production build and 14 browser check groups in both local and production environments pass. Version 1.8.10 is deployed.
<!-- release-summary:en:end -->

对应[REQ-7-6](FieldToFit-PM.md#req-7-6)。使用重复的`company`网址参数保存公司集合，保留旧单值及`company=flagship`入口；无数据库迁移或公开接口变化。AA161／Arena94及原配置、来源、数值、单位、日期和旗舰名单保持。实际构建、回归与浏览器结果见[本批验收](docs/validation/2026-10-08-chart-selection.md)。已部署v1.8.10，正式health／三MCP、原公开内容保持、资源及同范围14组生产浏览器验收通过；源码与发布状态收尾属于同一已验批次。

<a id="v1.8.9"></a>
## v1.8.9 · 两张模型图表任意公司多选需求登记 · 2026-10-08
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 新增REQ-7-6：Artificial Analysis 2026与Arena 2026均须支持任意公司组合多选，包含“其他”，保留全部公司与各家旗舰快捷入口。
- 明确独立选中／取消、最后一家取消后恢复全部、搜索与放大图及表格联动、切换来源及URL保存／旧链接兼容的验收条件。
- 核对当前源码仅支持全部／旗舰／单家公司；本批登记需求并同步版本文档，多选仍待开发、验证与上线，正式站最近已验为v1.8.8。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add REQ-7-6 for arbitrary company combinations in Artificial Analysis 2026 and Arena 2026, including Other, while retaining All companies and Company flagships shortcuts.
- Define independent selection/removal, restoring all after removing the last company, linked search/charts/tables, and selection persistence across sources and URLs with legacy-link compatibility.
- Confirm that current source code supports all companies, flagships or one company. This batch records requirements and synchronizes release documentation; multiselect remains unbuilt, unverified and undeployed, with v1.8.8 the last verified production version.
<!-- release-summary:en:end -->

对应[REQ-7-6](FieldToFit-PM.md#req-7-6)。总计22项主REQ、140项子REQ。仅交付需求及版本文档，无图表功能、快照、数据库或公开接口变更；未部署、未推送发布标签。实际源码核对、文档与版本检查见[登记与核对](FieldToFit-PM.md#req-7-6-review)，多选交互验收待实现后执行。

<a id="v1.8.8"></a>
## v1.8.8 · 10月8日内容与双来源模型图表刷新 · 2026-10-08

### 更新重点

<!-- release-summary:zh:start -->
- 新增GPT-6 Intelligent UI、Haiku 5.5与Claude SDK浏览器／电脑工具集三条动态，同步速览；更新GPT、Claude及Claude Code v2.1.293档案，保留历史版本。
- Sonnet旧动态保留9月28日发布价格，追加10月7日缓存读取降价及Haiku已发布说明；官方正文仅链接，MCP可读本站解读与材料范围。
- 完整复核AA与Arena快照：分别161／94个可绘制配置；Arena数据截止10月2日，本站核对10月8日。保留缺值、估计分、配置和两个来源各自单位。
- Arena新增Gemini 4 Argon与Sonnet 5.5配置；官方发布日期与榜单日期分别记录，支持Google和Anthropic两个明确发布域名，不扩大评分或价格来源。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add GPT-6 Intelligent UI, Haiku 5.5 and Claude SDK browser/computer toolsets; refresh the overview and the GPT, Claude and Claude Code v2.1.293 profiles while preserving version history.
- Keep Sonnet's September 28 launch prices and append the October 7 cache-read reduction and Haiku release. Original pages remain linked; MCP exposes our commentary and explicit material coverage.
- Review complete AA and Arena snapshots with 161 and 94 plottable configurations. Arena's data cutoff is October 2, separately from the October 8 review; missing values, estimates, configurations and independent units remain explicit.
- Add Gemini 4 Argon and Sonnet 5.5 configurations to Arena, retaining official launch dates separately and accepting two exact Google/Anthropic launch domains without expanding score or price sources.
<!-- release-summary:en:end -->

对应REQ-4/5/6/8/9/11。用户明确批准10月8日日报A–D及AA／Arena完整刷新；正式93条动态、49项持续关注。不发布未核验线索，不宣称上游性能复测，不把网页可达等同全对象语义核验。无数据库迁移或公开接口变更。112项相关回归、双端正式页面、19次MCP调用与v1.8.8部署通过，见[本批证据](docs/validation/2026-10-08-editorial.md)。

<a id="v1.8.7"></a>
## v1.8.7 · 近期报告驱动的技术演化地图 · 2026-10-07

### 更新重点

<!-- release-summary:zh:start -->
- 近期动态增加按技术问题维护的演化地图、稳定详情入口与历史索引；首张采用已对齐的DeepSeek-V4.1报告，逐节点展示机制、条件、结果、局限和原文位置。
- 网页、关联模型档案与AI共用已审图结构；支持类型明确的关系、分享、公开修订前后对照与后台双端预览，草稿和私密检查保持隔离。
- 接入近30日研究与潜在修订队列、每日10份报告的检查交接及每周整理清单；日期和版本核对后给出具体提案，主人确认再进入草稿与发布。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Extend recent developments with question-based technical maps, stable detail links and a historical index; the aligned DeepSeek-V4.1 case exposes mechanisms, conditions, results, limitations and report locations.
- Share the reviewed graph across the website, related model dossiers and AI, with typed relationships, sharing, public revision comparisons and paired editorial previews; drafts and private checks remain isolated.
- Add a 30-day research and potential-revision queue, daily handoff capped at ten reports and weekly consolidation lists; verified dates and versions feed concrete proposals before owner-approved drafting and publication.
<!-- release-summary:en:end -->

用户2026-10-07认可近期技术报告方向、放置与维护机制后明确批准开发验证，登记REQ-22。作为现有news内容、阅读页面和审核流程的扩展，本批递增patch，不新增第四内容库或改变既有只读协议。新增两张私密检查表、一个幂等研究来源和curated_maps；原精选17工具增至18，兼容26工具增至27，Codex专用工具仍为一项。

2026-10-08用户明确更新并发布，本批v1.8.7及上一批名称追源／十二公告入口已正式部署。完整私密备份与幂等升级保留原数据；D-90经正式双端预览后显式发布，报告日期仍为2026-09-17，地图首次发表为北京时间2026-10-08 01:08。既有07:30／08:00任务已接入新流程，真实连续自然日及首次周整理效果仍待验。发布状态收尾纳入同一版本，未改变应用代码；见[生产验收](docs/validation/2026-10-08-maps-production.md)。

全量520项通过、1项既有可选跳过；最终地图与工作区38项通过。原始报告HTTP读取、五处锚点、公开检查不制造更新、三屏宽浏览器与构建已验。具体结果、范围及剩余项见[验收证据](docs/validation/2026-10-07-technical-maps.md)，运行机制见[维护指南](docs/guides/technical-maps.md)。

<a id="v1.8.6"></a>
## v1.8.6 · 私密名称追源与服务公告接入 · 2026-10-07

<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 近期候选、已选与热门线索按名称及版本建立私密组，保留原文位置；本地AI回传同名划分、官方正文、变化及推荐理由，支持核验历史和撤销。
- 增加豆包iOS／Mac、火山方舟、百炼与MiMo API共12个客户端／服务公告入口，按条目保存日期、型号、地域、停用安排与正文更正；首次历史基线保留原日期。
- HN补扫高讨论线索，再核对AI相关性；每日追源10组、每组3次检索／5份材料，每源5条，失败和积压保留续跑，不自动改公开身份、草稿或发布。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Group recent, selected and hot leads privately by name and version with exact source positions; accept local AI identity partitions, official text, changes and reasons, with review history and reopening.
- Add 12 Doubao iOS/macOS, Volcano Ark, Bailian and MiMo API announcement sources with entry dates, model IDs, regions, deprecation schedules and body corrections; preserve original dates for historical baselines.
- Scan hot HN stories before checking AI relevance; cap investigations at 10 groups, three searches and five materials per group, and five announcements per source, retaining failures and backlogs without public identity or publication writes.
<!-- release-summary:en:end -->

用户2026-10-07批准REQ-2-1／REQ-3-1与REQ-1-1具体方案后开发验证。沿用既有发现、后台及本地AI审阅流程，增加四张私密名称表及幂等来源注册；管理员原启停设置保留，公开API及已发布内容兼容。升级前需备份并执行既有维护升级；本地交接操作见[发现指南](docs/guides/discovery.md)。新增beautifulsoup4用于官方HTML表格与公开嵌入数据解析，不执行来源脚本。

本批2026-10-07本地源码交付；2026-10-08随v1.8.7正式部署，十二入口完成真实首轮采集，晨间交接已接入，见[生产证据](docs/validation/2026-10-08-maps-production.md)。Jev真实官方正文、十二入口实际读取、隔离回归及后台三宽度已验，实际结果和剩余缺口见[验收记录](docs/validation/2026-10-07-discovery-names-sources.md)。连续三个真实自然日、正式新增日流程与豆包Android／Windows／网页日志仍待验或未确认。AI演化地图仅为用户要求的交互case，不新增网站内容或已批准REQ。

<a id="v1.8.5"></a>
## v1.8.5 · 对象核对、原文定位、纠错与公开修订对照 · 2026-10-07

### 更新重点

<!-- release-summary:zh:start -->
- 增加全部已发布CW的每日私密核对台账，冻结清单与官方入口、对照已审档案，保留差异、失败和重试，汇总覆盖并准备更新提案。
- 已审材料支持固定修订的章节、段落及PDF文件页码读取和引用；图像、扫描与公式缺口明确标注，旧字符续读兼容。
- 纠错绑定具体字段或原文位置，后台记录受理至实际发布修复；公开更正说明保留依据，报告、联系与内部备注私密。
- CW详情增加公开修订前后对照、固定链接与下载；网页、API及新增四项只读MCP能力同源，当前撤回权限优先。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add a private daily ledger for all published CW profiles, freezing official entry plans, comparing approved dossiers, retaining findings and retry failures, and preparing update proposals.
- Read and cite revision-bound sections, paragraphs and physical PDF pages, with explicit image, scan and formula gaps and compatible character-offset reads.
- Bind corrections to specific fields or source positions and track verified publication repairs; expose reviewed receipts while keeping reports, contacts and internal notes private.
- Compare public CW dossier revisions through share links and downloads, with matching API and four new read-only MCP tools and current withdrawal permissions.
<!-- release-summary:en:end -->

对应REQ-19-1／2／3／4、REQ-4-2／8-6、REQ-10-4／8、REQ-14-2与新REQ-21-1至4。2026-10-07用户要求先完善总览方案并开发验证。保留原公开契约，增加五张私密台账／纠错表与一个索引；已有环境需先备份并执行幂等维护升级。精选MCP由13增至17项，兼容端点由22增至26项，Codex专题专用工具仍一项。PDF使用已有pypdf，Flask最低版本提升至3.1以单独限制上传大小。

用户随后明确更新并部署：本批已完成生产70表私密备份、五表幂等升级与v1.8.5正式部署；health／三MCP、新增工具对等、旧读取兼容及原公开集合／草稿／图表／历史保护通过。今日台账建立49项未完成清单，不冒充已核对；核对与提案不自动创建网站草稿或发布。正式49对象必要入口逐项核实、08:00实际交付及连续三日全覆盖待验；公共检查日期、OCR／公式解析与D动态修订对照为后续范围。实际测试、浏览器与迁移证据见[本批验收](docs/validation/2026-10-07-reviewed-maintenance.md)。

<a id="v1.8.4"></a>
## v1.8.4 · 官方每日小结与有序日志 · 2026-10-07

### 更新重点

<!-- release-summary:zh:start -->
- 在10月7日日历Day 3详情前加入Tibo官方Day 2小结，按2.1–2.4关联现有四条日志，复用真实头像与完整原帖／译文。
- 当日详情按2.2、2.3、2.4排列；2.1保留10月6日真实日期并标明已发布，API两项保持其他OpenAI分组，小结不增加事件计数。
- 网页、无脚本HTML、API、MCP与AI交接共用同源编号；单日交接带跨日关联资料，范围过滤与撤回不会保留无效日志入口。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add Tibo’s official Day 2 roundup above October 7 calendar Day 3, linking the four existing logs in 2.1–2.4 order with his verified avatar, original post and translation.
- Order that date’s details as 2.2, 2.3 and 2.4; keep 2.1 on its real October 6 date and both API entries in other OpenAI. The roundup adds no extra events.
- Share source-backed numbering across the website, static HTML, API, MCP and AI handoff, including cross-date references and scoped or withdrawn-link handling.
<!-- release-summary:en:end -->

对应[REQ-20-11](FieldToFit-PM.md#req-20-11)。沿用现有动态D-85承载总结原帖与四条已审关联，不另建新闻或公开数据源；原始日期、分组和89条动态／11条专题计数保持。新增可选roundup／roundups／ordered_ids字段，旧接口与数据库结构兼容。用户直接提供总结原帖和2.1–2.4结构要求，范围为本批展示及来源整理；未来新选题仍需具体确认。103项回归、构建、仓库检查、本地及正式三宽度、后台双端、HTML／API／两MCP与原位置增量均通过；晚到小结按真实日期可查且不增加事件。实际证据见[10月7日小结展示验收](docs/validation/2026-10-07-codex-updates.md#official-roundup)。

<a id="v1.8.3"></a>
## v1.8.3 · Codex日志补录与Decisions公测整理 · 2026-10-07

### 更新重点

<!-- release-summary:zh:start -->
- 补录Auto-review免费、Meetings专题公告、API用量等级、Decisions公开测试、ChatGPT音频上传和数学成果公告，专题共11条：4条Codex／Work、7条其他OpenAI。
- 六条新增日志同步中英文概览；有真实关联原帖的五条附Tibo摘录及经当前X身份核对的同款头像，补充回复保持折叠。
- D-55保留9月29日事件和有限预览背景，补记Decisions公测并关联新记录；仅来源日期的两条不推造北京时刻。
- 网页、公开HTML、API及MCP共用发布修订；正式站共89条动态、49项持续关注，日报、历史专题及模型图保留。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Backfill free Auto-review, the Meetings topic announcement, API tiers, Decisions public beta, ChatGPT audio uploads and mathematical results: 11 topic logs, with four Codex / Work entries and seven other OpenAI entries.
- Add bilingual overviews to all six entries and verified Tibo excerpts and current X-profile avatars to the five entries with related posts; keep supplementary replies collapsed.
- Preserve D-55's September 29 limited-preview context while adding its public-beta follow-up and related record; retain source-date precision for the two date-only announcements.
- Keep the website, static HTML, API and MCP on the same published revision: 89 developments and 49 watch profiles, retaining the briefing, earlier topic logs and reviewed charts.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。用户在具体六项提案及D-55补记后明确授权整理并发布；新记录D-84至D-89沿用既有保存、预览、复核和发布流程。Meetings记录专题公告而非首次上线，研究成果不表示内部模型可用；重置因范围与生效时间缺失留内部，不生成占位。无接口或数据库迁移；77项回归、构建及仓库检查、本地与正式三宽度、原位置增量同步、health／两MCP v1.8.3及143项站点地图通过；正式部署与同源验收见[本批证据](docs/validation/2026-10-07-codex-updates.md)。真实定时准点、连续三日及末次收尾尚未通过，不以本次补发冒充。

<a id="v1.8.2"></a>
## v1.8.2 · Mistral Large 4、Cowork及运行工具档案更新 · 2026-10-07

### 更新重点

<!-- release-summary:zh:start -->
- 新增Mistral Large 4公共预览与Claude Cowork云端任务两条动态，并同步本期速览；共83条动态、49项持续关注。
- 更新Ollama v0.40.0、vLLM v0.31.0、Claude Code v2.1.292档案，分别说明运行条件、迁移配置和任务修复，保留历史版本。
- 新增Ollama／vLLM固定README与许可证共四份原文，网页与MCP可读取；其他官方正文保留链接及缺口说明。
- 保留Mistral官方参数口径差异与权重未开放状态；明确Cowork云端任务与本机资源在线条件。AA152／Arena92及原核对日期保持。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add Mistral Large 4 public preview and Claude Cowork cloud-task developments and refresh the overview: 83 developments and 49 watch profiles.
- Update Ollama v0.40.0, vLLM v0.31.0 and Claude Code v2.1.292 profiles with runtime requirements, migration changes and task fixes while retaining historical versions.
- Add four fixed README and license documents for Ollama and vLLM, readable through the website and MCP; other official originals remain linked with explicit coverage gaps.
- Preserve conflicting Mistral parameter descriptions and pending weights, explain Cowork local-resource availability, and retain AA's 152 points, Arena's 92 points and their review dates.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-8/9、REQ-11。用户明确批准10月7日日报A–E；本批无接口或数据库结构修改，保留Codex专题及同步入口。没有运行上游性能或安全复测，REQ-19仍未开发；选题分页核验、全对象内容对照及日报准时交付缺口保留。113项回归、双端正式页面、18次MCP调用及四份原文完整哈希、正式v1.8.2已验，见[本批证据](docs/validation/2026-10-07-editorial.md)。

<a id="v1.8.1"></a>
## v1.8.1 · For your AI补充Codex每日同步入口 · 2026-10-06

### 更新重点

<!-- release-summary:zh:start -->
- 在For your AI页首和连接方式后提供Codex专题入口，复用连接地址、范围选择及每日同步说明。
- 在“接入后，可以这样问”增加首次全量、之后每日新增／更正／撤回的双语示例和专用工具说明；无脚本HTML可读。
- 明确由支持定时任务的AI客户端配置每日北京时间22:30接收，连接本身不创建任务。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add a Codex topic entry in the For your AI header and after connection setup, reusing the connection URL, sync scopes and daily instructions.
- Add a bilingual initial-full/daily-changes example and dedicated-tool guidance under “After connecting, try this,” with readable static HTML.
- Explain that the AI client must configure daily reads at 22:30 Beijing time; connecting alone does not create a scheduled task.
<!-- release-summary:en:end -->

完善[REQ-8-1](FieldToFit-PM.md#req-8-1)与[REQ-20-10](FieldToFit-PM.md#req-20-10)的接入页面发现及示例。通用资料连接与专题连接明确区分，复用现有专题控件；不改MCP契约、公开日志或既有22:00／22:30日程。实际检查见[本批验收](docs/validation/2026-10-06-codex-overview-posts.md#ai-page-sync)。

<a id="v1.8.0"></a>
## v1.8.0 · 紧凑月历与Codex专题每日同步 · 2026-10-06

### 更新重点

<!-- release-summary:zh:start -->
- 月历默认折叠连续空白周，显示一条摘要及剩余项数，支持范围展开、完整月份、今天与视图偏好，保留日历条及所选日志。
- 新增专题MCP连接/api/mcp/codex和单一codex_updates工具，首次全量、之后同步新增／更正／撤回，支持范围、分页、过期恢复与同源出处。
- 专题提供连接地址与每日同步说明；只读客户端完整保存缓存后才推进位置，本聊天已配置每日北京时间22:30接收。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Fold consecutive empty calendar weeks by default, show one summary plus remaining counts, and support range/full-month expansion, today and remembered preferences while preserving strip views and selected logs.
- Add the topic MCP connection /api/mcp/codex with one codex_updates tool for initial full reads and subsequent additions, corrections and removals, including scoped pagination, expiry recovery and shared sources.
- Provide connection and daily-sync instructions plus a read-only client that advances its checkpoint only after saving the complete cache; daily reads at 22:30 Beijing time are configured for this chat.
<!-- release-summary:en:end -->

实现[REQ-20-9](FieldToFit-PM.md#req-20-9)与[REQ-20-10](FieldToFit-PM.md#req-20-10)，用户明确确认v1.8.0。既有MCP及新闻发布集合兼容，无数据库迁移或新闻内容变更；专题同步位置仅保存公开ID／哈希，实际正文每页重新检查当前发布权限。一次窗口合并为最新已发布状态，更正保留原事件日期；恢复全量后替换所选范围缓存。开发、验证、部署与客户端日程的实际结果见[本批验收](docs/validation/2026-10-06-codex-overview-posts.md#compact-mcp-implementation)，配置不冒充连续自然日运行。

<a id="v1.7.4"></a>
## v1.7.4 · 紧凑月历与专题MCP需求登记 · 2026-10-06
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 新增REQ-20-9，提出按整周折叠空白日期、缩短日志格与完整月份展开方案，保留月历／日历条和所选详情。
- 新增REQ-20-10，按用户选择登记AI客户端每日同步：专题专用MCP首次全量，之后接收新增、更正与撤回，保留同源出处和修订。
- 交付两种日历交互预览及接口提案；新功能尚未开发部署，正式站保持v1.7.3，客户端日程尚未配置。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Register REQ-20-9 with a proposal to fold empty calendar weeks, shorten log cells and expand the full month, preserving month/strip views and selected details.
- Register REQ-20-10 for the selected daily AI-client sync: a topic-specific MCP connection reads all logs initially, then additions, corrections and removals with shared sources and revisions.
- Deliver two interactive calendar previews and an interface proposal. The new features remain unbuilt and undeployed; production stays at v1.7.3 and no client schedule is configured.
<!-- release-summary:en:end -->

新增[REQ-20-9](FieldToFit-PM.md#req-20-9)与[REQ-20-10](FieldToFit-PM.md#req-20-10)，总计20项主REQ／128项子REQ。修正文首当前状态与验收导航中的旧描述，保留历史批次证据。本批只修改需求、方案、检查记录及版本元数据；不修改网站组件、生产日志、MCP行为或原22:00任务。候选连接地址及工具未启用，每日主动读取依赖客户端定时能力和保存同步位置。实际预览、协议核查及文档验证见[本批检查](docs/validation/2026-10-06-codex-overview-posts.md#compact-mcp-alignment)。

<a id="v1.7.3"></a>
## v1.7.3 · Codex月历概览与Tibo原帖卡片 · 2026-10-06

### 更新重点

<!-- release-summary:zh:start -->
- 新增月历／日历条切换、每日摘要、跨月和今天导航，保存视图偏好并保持所选日志。
- 在提速日志附上Tibo原帖摘录、中文摘译和真实X头像；英文原文、出处及相关回复可折叠阅读。
- 后台可审核概览、原帖和头像资料，网页、无脚本HTML、API、MCP及AI交接共用同一发布修订。
- 修复构建验收发现的既有source-map-js传递依赖漏洞，采用兼容补丁版1.2.2。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add month-calendar and date-strip views with daily summaries, month and today navigation, remembered preferences and preserved log selection.
- Attach Tibo's original excerpt, Chinese translation and matching X avatar to the speed announcement, with expandable originals, provenance and related posts.
- Review overview, post and avatar data in the existing editor; share one published revision across the website, static HTML, API, MCP and AI handoff.
- Patch the existing source-map-js build dependency to compatible version 1.2.2 after build verification identified its advisory.
<!-- release-summary:en:end -->

实现[REQ-20-7](FieldToFit-PM.md#req-20-7)与[REQ-20-8](FieldToFit-PM.md#req-20-8)，20项主REQ／126项子REQ不变。沿用既有发布集合，无数据库迁移或新增公开接口。仅更新已批准的五项概览及D-78原帖／头像资料，不从示例截图补造重置。头像从官方社区Tibo原帖嵌入核对并缓存，不声称实时读取当前X个人页；正文明确为摘录。162项相关测试、三宽度本地及正式站交互与同源读取通过，v1.7.3已正式部署；22:00提示已同步，未来实际触发仍待验。实际开发、验证与部署状态见[验收记录](docs/validation/2026-10-06-codex-overview-posts.md#implementation)。

<a id="v1.7.2"></a>
## v1.7.2 · Codex月历切换与真实头像方案对齐 · 2026-10-06
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 按用户新要求将REQ-20-7改为可切换的月历／日历条，共享所选日期与日志详情；月历展示完整自然日期，事件标记只来自已审日志。
- 明确REQ-20-8使用Tibo在X的同款真实头像并保存出处；对话预览使用用户原帖截图中的头像，已定位官方社区原帖嵌入的头像来源。
- 修订需求和交互方案，区分自然日期网格与待核实／生效状态，保持同源审核规则；新能力尚未开发部署，正式站仍为v1.7.0。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Revise REQ-20-7 to support month-calendar and date-strip views sharing the selected date and log details. Show complete calendar dates, with event marks drawn only from reviewed logs.
- Require Tibo's matching real X avatar with source provenance in REQ-20-8. The conversation preview uses the avatar from the user's post screenshot; its source has been located in the official community's embedded post.
- Update requirements and interactions, separating calendar structure from unverified or pending-effect states while preserving shared review rules. These additions remain unbuilt and undeployed; production stays at v1.7.0.
<!-- release-summary:en:end -->

对应[REQ-20-7](FieldToFit-PM.md#req-20-7)与[REQ-20-8](FieldToFit-PM.md#req-20-8)，沿用编号与20项主REQ／126项子REQ。用户此次明确允许月历自然日期网格，并要求产品内可切换月历／日历条；旧的按周卡片建议被取代。截图中的额度重置次数及状态不是新增事实，不据此发布。头像已找到官方原帖嵌入出处，X当前个人页直接读取仍受阻，预览复用用户提供的头像快照，不声称实时核对当前头像。仅交付方案修订与文档批次，未修改网站组件、公开接口、生产数据或夜间任务。实际来源和演示检查见[对齐记录](docs/validation/2026-10-06-codex-overview-posts.md#month-avatar-alignment)。

<a id="v1.7.1"></a>
## v1.7.1 · Codex日历概览与原帖卡片需求登记 · 2026-10-06
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 新增REQ-20-7：在每日日志详情前展示日历式概览，每日简述更新／已生效重置，点击日期阅读详情。
- 新增REQ-20-8：在对应事件下附Tibo原帖卡片，区分中文译文、英文原文、主公告与补充回复，并保留X原帖入口。
- 交付需求与交互方案，保留只展示已审真实日志、日期精度和同源审核规则；两项尚未开发、部署，正式站仍为v1.7.0。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add REQ-20-7 for a calendar-style overview before daily details, with concise summaries of updates or effective resets and date-based drill-down.
- Add REQ-20-8 for Tibo source-post cards below related events, separating Chinese translations, English originals, primary announcements and supplementary replies, with links to X.
- Deliver requirements and interaction proposals while retaining reviewed-log, date-precision and shared-publication rules. Both additions remain unbuilt and undeployed; production remains v1.7.0.
<!-- release-summary:en:end -->

对应[REQ-20-7](FieldToFit-PM.md#req-20-7)与[REQ-20-8](FieldToFit-PM.md#req-20-8)。新增两个子REQ，总计20项主REQ、126项子REQ。本批只登记方案并同步版本文档；既有日期导航及来源链接已上线，但尚不具备概览摘要或原帖卡片。用户截图用作界面参考，10月2／3日内容不据此补成10月5日起的专题事件。未修改网站组件、公开接口、生产数据或夜间任务；新方案待对齐。实际文档与演示检查见[登记与检查记录](docs/validation/2026-10-06-codex-overview-posts.md)。

<a id="v1.7.0"></a>
## v1.7.0 · Codex 28天进化日志 · 2026-10-06

### 更新重点

<!-- release-summary:zh:start -->
- 上线「Codex 28天进化日志」，与本期速览、发布与更新同级；提供日期导航、最新日志与倒序时间线，支持手机、明暗主题及AI交接。
- 从北京时间10月5日起算，补录约50%默认提速和CLI 0.160.1修复；其他OpenAI公告独立归组，复用textGrain并新增API HIPAA入口、ChatGPT Ads测量更新。
- 网页、公开HTML、API与MCP共用审核发布记录、修订和来源；增加后台专题编辑、日期精度与重置范围校验，接入22:00夜间准备流程。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Launch Codex: 28 Days of Progress alongside At a glance and Releases & updates, with date navigation, latest logs, a reverse chronological timeline, mobile and theme support, and AI handoff.
- Start on October 5 in Beijing and backfill the announced ~50% default speed improvement and CLI 0.160.1 fix. Group other OpenAI announcements separately, reusing textGrain and adding API HIPAA self-service and ChatGPT Ads measurement updates.
- Share reviewed publication records, revisions and sources across the website, public HTML, API and MCP. Add topic editing and validation of date precision and reset scope, and connect the 22:00 nightly preparation workflow.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。用户确认minor升级至v1.7.0；保留现有公开接口与内容编号，无数据库表迁移。仅公开已审真实日志；来源只给日期时不推造北京时刻，本站日历编号与官方Day分开。约50%是官方声称，本站未实测；免费自动审核原文和免费范围继续留内部补核。22:00为检查触发时间，后续每批新内容仍须具体确认；首次定时执行、连续三日及最终收尾须在实际发生后验收。实现、补录与部署证据见[专题验收](docs/validation/2026-10-06-codex-progress.md)。

<a id="v1.6.6"></a>
## v1.6.6 · Codex夜间安排与历史补录准备 · 2026-10-06
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 按用户对齐结果，为「Codex 28天进化日志」配置北京时间每天22:00的独立检查日程，回查晚到更新；11月2日作末次补查，保留原晨报安排。
- 核对承诺原帖嵌入与帖子ID时间，按北京时间10月5日为Day 1；准备默认提速、CLI修复两项日志及其他OpenAI发布文案，保留官方Day编号和日期精度。
- 更新REQ-20、查询与配置证据及双语文档；免费自动审核原文仍在内部补核。专题未开发、未发布，正式站最近已验仍为v1.6.3。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Configure a separate daily 22:00 Beijing-time check for “Codex: 28 Days of Progress,” including late-arriving updates and a final November 2 catch-up. Preserve the morning editorial schedule.
- Cross-check the pledge's embedded original post and ID-derived timestamp; use October 5 in Beijing as Day 1. Prepare speed and CLI-fix logs plus other OpenAI announcements, preserving official day labels and date precision.
- Update REQ-20, research and schedule evidence, and bilingual documentation. The free Auto-review announcement still needs its primary text. The website section is unbuilt and unpublished; the last verified deployment remains v1.6.3.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)。本批仅交付方案、独立heartbeat日程和可审阅补录文案；未改网站组件、数据库或公开接口，未创建网站内容草稿或部署。承诺与提速通过OpenAI社区的官方原帖嵌入读取；毫秒时间由帖子ID推导并标明方法，未声称X接口返回created_at。首次定时执行、社交公告完整覆盖和网站交互均待验。实际来源、日程回读、准备内容与文档检查见[本批证据](docs/validation/2026-10-06-codex-28-days-proposal.md#nightly-backfill)。

<a id="v1.6.5"></a>
## v1.6.5 · Codex日志展示与发布时间方案修订 · 2026-10-06
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 按用户反馈修订REQ-20：网站只展示已核实的当日更新日志，取消待核实／核对失败状态、空白日占位及兑现评分，改用日期导航＋倒序时间线。
- 核对近期11次Codex CLI正式发布的精确时间，保存UTC、北京／PT换算和官方出处；区分CLI样本与功能／额度重置公告。
- 提出北京时间12:00主核对＋18:00补查及按北京时间归入日志的方案，时点仍待对齐；未改日程、未开发部署，正式站最近已验版本仍为v1.6.3。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Revise REQ-20 to show only verified daily updates. Remove public verification-failure states, unverified or empty-day placeholders and pledge scoring; propose date navigation with a reverse chronological timeline.
- Check precise publication times for 11 recent stable Codex CLI releases and retain UTC, Beijing/Pacific conversions and official sources. Distinguish CLI timing from product and usage-reset announcements.
- Propose a noon main check and 18:00 follow-up in Beijing time, with logs grouped by Beijing publication date. Timing remains under discussion; schedules and production are unchanged, with the last verified deployment at v1.6.3.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)，仅交付方案修订和查询证据，不修改网站组件、数据库或公开接口。11次样本中9次在北京时间02:00–11:00，5次晚于08:00；样本不能作为Tibo或全部Codex更新的固定发布时间。原帖及完整专题公告时段仍未核实。元数据及文档检查见[本次实际记录](docs/validation/2026-10-06-codex-28-days-proposal.md#release-time-alignment)；未配置新的检查时点，未创建网站内容草稿或发布。

<a id="v1.6.4"></a>
## v1.6.4 · Codex 28天专题需求与可视化方案 · 2026-10-06
<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 登记REQ-20及六个子项，推荐「Codex 28天进化日志」，作为近期动态内与本期速览、发布与更新同级的专题。
- 提出28格状态日历＋倒序时间线、每日官方证据核对、日期和额度重置状态、审核后发布及专题收尾方案。
- 本批仅交付需求与文档，专题未开发、未上线，日程未变；正式站保持v1.6.3。原帖正文与28天起算口径仍待核实。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Register REQ-20 and six child requirements for “Codex: 28 Days of Progress,” a peer section to At a glance and Releases & updates within Recent developments.
- Propose a 28-day status calendar with a reverse chronological timeline, daily official-source checks, date and usage-reset states, reviewed publication and an end-of-series recap.
- Deliver requirements and documentation only. The feature is unbuilt and undeployed, schedules are unchanged, and production remains v1.6.3. The original post and campaign start convention still need verification.
<!-- release-summary:en:end -->

对应[REQ-20](FieldToFit-PM.md#req-20)，依赖REQ-2／5／6／8／9／10／11／19；本批不修改公开接口、数据库、前台组件或生产内容。官方日志及CLI 0.160.1发布正文已取得，Tibo原帖直接读取403；不将第三方解释记为官方28天日期，也不将CLI修复记为承诺已兑现。文档及版本检查见[本次实际验证](docs/validation/2026-10-06-codex-28-days-proposal.md)。未部署、未推送发布标签，专题具体方案待对齐。

<a id="v1.6.3"></a>
## v1.6.3 · Beam、Web Search API 与持续关注更新 · 2026-10-06

### 更新重点

<!-- release-summary:zh:start -->
- 新增Beam、Cloudflare Web Search API、OpenAI textGrain三条动态，速览同步；当前77条动态、49项持续关注。
- 新增Cloudflare搜索工具档案，补充GPT水印采用说明，更新ComfyUI 0.39、Pi 1.0.4和Deep Agents SDK 0.7.22版本资料，保留历史版本。
- 增加12份固定原文及许可供网页与MCP读取：Cloudflare文档、Pi README与MCP说明、ComfyUI和Deep Agents README及各自许可。Beam与textGrain官方正文仍仅提供链接。
- Beam权重尚未开放、textGrain分阶段范围和检测局限均明确说明；AA152／Arena92点及来源日期保持。同步中英文README、项目管理和验证记录。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add Beam, Cloudflare Web Search API and OpenAI textGrain developments and refresh the overview: 77 developments and 49 watch profiles.
- Add a Cloudflare search tool profile and GPT watermark adoption notes; update ComfyUI 0.39, Pi 1.0.4 and Deep Agents SDK 0.7.22 while preserving earlier versions.
- Provide 12 fixed source documents and license texts through the website and MCP: Cloudflare documentation, Pi README and MCP guide, and ComfyUI and Deep Agents READMEs with their licenses. Beam and textGrain originals remain links.
- Explain Beam's pending weights and textGrain's rollout and detection limitations. Preserve AA's 152 points, Arena's 92 points and their dates; synchronize bilingual READMEs, project management and verification records.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-8/9、REQ-11；本次为用户批准10月6日日报A–F的内容发布，无数据库结构或API修改。CC BY 4.0、GPL-3.0、MIT材料逐份保留原作者、固定来源和许可，文档源文件未改写；没有安装上游软件或复测性能。REQ-19结构化台账仍未开发。131项回归、双端页面、39次MCP调用与12份原文完整哈希、正式v1.6.3及站点地图均已核对，见[本批验证](docs/validation/2026-10-06-editorial.md)。

<a id="v1.6.2"></a>
## v1.6.2 · Strata 与五项持续关注档案更新 · 2026-10-05

### 更新重点

<!-- release-summary:zh:start -->
- 新增Strata动态与工具档案，说明消费级显卡、量化和内存条件；当前74条动态、48项持续关注。
- 补齐GPT-6 Sol/Luna、GPT-6.1 Sol和Claude Opus/Sonnet 5.5版本表，关联已发布动态，保留历史型号，不重复发新闻。
- 更新Claude Code权限修复、DeepSeek Harness预览能力及Addy Skills执行流程与错误指令修正；增加11份固定原文与许可供网页和MCP读取。
- 修复关联动态事件在缓冲写入后读取数据库导致的发布500；关联快照先读取并参与并发校验，材料观测与关系操作沿用同一修正。
- Claude Code正文再分发许可未确认，保留官方链接与解读；AA152点、Arena92点及核对日期保持。同步中英文README、项目管理与验证记录。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add a Strata development and tool profile with hardware, quantization and memory requirements: 74 developments and 48 watch profiles.
- Bring GPT-6 Sol/Luna, GPT-6.1 Sol and Claude Opus/Sonnet 5.5 into their existing version tables, linking published developments and preserving historical entries without duplicate news.
- Update Claude Code permission fixes, DeepSeek Harness preview capabilities and Addy Skills workflow and instruction corrections. Add 11 fixed source documents and license texts for web and MCP reading.
- Fix publication failures caused by reading related-news context after buffered writes. Snapshot associations before writes and retain concurrency checks across publication, material observations and relationship changes.
- Keep Claude Code originals as links while redistribution rights remain unverified. Preserve AA's 152 points, Arena's 92 points and their dates; synchronize bilingual READMEs, project management and verification records.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-8/9、REQ-11；本次为用户明确批准10月5日日报A–F的内容交付，不代表REQ-19台账功能已实现。无数据库结构或API变更。原始发布日期、订阅记录时间与本站核对日期分开记录。本站未部署上游工具或复测性能/安全修复；115项回归、双端预览和正式页面、35次MCP读取及11份全文哈希、v1.6.2部署已验，见[本批证据](docs/validation/2026-10-05-editorial.md)。

<a id="v1.6.1"></a>
## v1.6.1 · 修正本期速览整列留白 · 2026-10-04

### 更新重点

<!-- release-summary:zh:start -->
- 本期速览改为顶部通栏主精选、下方两列紧凑条目，取消主精选跨四行造成的整列留白。
- 相关图片与所属条目的文字并排；保留出处，完整图注、版本和许可在放大窗口展示，手机按原顺序单列阅读。
- 保留已审正文、精选顺序、关注与动态筛选行为；六种宽度布局检查和25项阅读回归通过，正式域名版本、双端布局与图片交互已验。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Place the lead briefing across the top with a two-column grid beneath, removing the empty column caused by a four-row lead span.
- Keep each image beside its own story and retain its source. Full captions, revision and license details remain in the enlarged view; mobile uses the original reading order in one column.
- Preserve reviewed text, editorial order, follows and archive filters. Six viewport layout checks and 25 reading regressions pass; production version, responsive layout and image interactions are verified.
<!-- release-summary:en:end -->

对应REQ-6-2。仅调整速览布局，不修改公开内容或数据库结构。[布局修正验收](docs/validation/2026-10-04-follow-traffic.md#glance-layout-fix)。

<a id="v1.6.0"></a>
## v1.6.0 · 无账号关注、私有统计与阅读改版 · 2026-10-04

### 更新重点

<!-- release-summary:zh:start -->
- 上线无账号关注、我关注的更新、独立已读／检查进度、导入导出与旧收藏预览迁移；清单留在当前浏览器。
- 为 HTTP/MCP 增加显式包含直接关联动态的变化范围与初始化基线，提供个人 AI 清单交接说明，保留原接口默认语义。
- 新增 UV/PV、内容可见事件、来源、复访和成功导出／取材聚合，以及私有统计后台与 CSV；新增独立统计表，生产增量迁移与部署已验。
- 将既有对象每日官方更新核对加入原日报日程；新增 REQ-19；上线 B 图文速览与媒体审核、紧凑日期列表及分层 overview；保留旧链接和完整详情。D-72官方配图已在正式前台显示；生产备份、增量迁移、云端构建和双端发布验收通过，自然跨日观察仍待完成。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Ship anonymous browser-local follows, unread updates, independent read/check progress, import/export and explicit legacy-save migration previews. Lists remain in the current browser.
- Add opt-in direct-related-news scope and baseline initialization to HTTP/MCP changes, with personal AI handoff guidance and unchanged default API behavior.
- Add aggregate UV/PV, visible content, entry sources, returning browsers and successful exports/source reads, plus a private dashboard and CSV. The additive production migration and deployment are verified.
- Add daily official update checks for existing profiles to the original briefing schedule. Record REQ-19 and implement the image-led briefing with reviewed media, date-grouped release lists and layered section overviews; preserve detail links and existing reads. Display D-72’s reviewed official image in production. Verify the backup, additive migration, cloud build and desktop/mobile deployment; natural cross-day observation remains pending.
<!-- release-summary:en:end -->

对应 REQ-6-12、REQ-9-5/8、REQ-17-1至4、REQ-14-3。用户于2026-10-04确认完整模块的minor升级至v1.6.0；账号和自动同步仍关闭。数据库迁移仅新增统计表，原累计次数和内容保留；关闭详细分析开关可回退到既有计数。真实AI连接回执、生产连续三日及独立客户端跨日仍待完成。保留73条动态／47项持续关注的正文与图表快照，仅为D-72补充已审配图。本地与正式部署验证、日程配置和待验边界见[验收记录](docs/validation/2026-10-04-follow-traffic.md)，已按[部署指南](docs/guides/deployment.md)完成本批上线。

<a id="v1.5.24"></a>
## v1.5.24 · Kolibri、昇腾工具与科研和交互资源 · 2026-10-04

### 更新重点

<!-- release-summary:zh:start -->
- 发布Kolibri、DeepSeek昇腾工具、BootLoops、AG-UI 1.0、Supabase/Turso五条动态，同步本期速览；当前73条动态、47项持续关注。
- 新增Kolibri模型、BootLoops Harness与AG-UI工具档案；为DeepSeek补充昇腾计算和专家通信资料，保留旧内容。
- 网页与MCP共享九份新增固定原文与许可，说明模型内存门槛、硬件配套、科研验证与SDK迁移条件；DeepEP许可未核实，保留链接。
- AA152点、Arena92点及核对日期保持；同步中英文README、项目管理总览与实际发布证据。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish five developments covering Kolibri, DeepSeek Ascend tools, BootLoops, AG-UI 1.0 and Supabase/Turso, refreshing the overview: 73 developments and 47 watch profiles.
- Add Kolibri, BootLoops and AG-UI profiles; extend DeepSeek with Ascend computation and expert communication material while preserving previous content.
- Share nine new fixed originals and license texts through web and MCP. Explain model memory, hardware availability, research verification and SDK migration limits; retain DeepEP as links while licensing remains unverified.
- Preserve AA's 152 points, Arena's 92 points and their review dates. Synchronize bilingual READMEs, project management and publication evidence.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-8-9、REQ-9、REQ-11。无数据库结构或接口变更。发布日期与本站核对日期分别记录，不将9月30日资源补录冒充10月4日首发。原文许可逐份保留，未运行上游模型、科研工具或硬件。56项回归、双端预览与正式页面、34次MCP读取、九份完整原文及v1.5.24部署已验，见[验收记录](docs/validation/2026-10-04-editorial.md)。

<a id="v1.5.23"></a>
## v1.5.23 · 五项动态、Muse Gadgets 与 AstaBrief · 2026-10-03

### 更新重点

<!-- release-summary:zh:start -->
- 发布FLUX 3 Image、Muse Gadgets、llama.cpp决策模型、AstaBrief、微软MAI语音模型五项动态，并同步本期速览；当前68条动态、44项持续关注。
- 新增Muse Gadgets工具与AstaBrief模型档案；为Laya补充llama.cpp接入说明，保留旧版本和原文。
- 网页与MCP共享八份新增固定文档与许可：Muse设备SDK、Linux说明，llama.cpp服务器接口和AstaBrief模型卡；明确权限、支持范围、检查点与许可差异。
- AA152点、Arena92点及各自核对日期保持；同步中英文README、项目管理总览和实际发布验收。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish five developments covering FLUX 3 Image, Muse Gadgets, decision models in llama.cpp, AstaBrief and Microsoft MAI audio models, and refresh the overview: 68 developments and 44 watch profiles.
- Add Muse Gadgets and AstaBrief profiles; extend Laya with llama.cpp integration material while preserving existing versions and originals.
- Share eight new fixed documents and license texts through web and MCP, including device SDK, Linux permissions, server API and model-card guidance. Explain support, checkpoint and licensing boundaries.
- Preserve AA's 152 points, Arena's 92 points and their review dates. Synchronize bilingual READMEs, project management and publication evidence.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-8-9、REQ-9、REQ-11。无数据库结构或API变更。Muse官网未标精确发布日，事件日期按仓库创建时间说明；AstaBrief技术介绍日期不等于仓库创建日；llama.cpp本次尚不支持Clef。85项回归、双端预览／正式页面、31次MCP协议调用、完整原文回读与v1.5.23部署已核对，见[验收记录](docs/validation/2026-10-03-editorial.md)。独立客户端跨日及连续全来源验收仍待完成。

<a id="v1.5.22"></a>
## v1.5.22 · 六项动态、固定原文与 AA 完整快照 · 2026-10-02

### 更新重点

<!-- release-summary:zh:start -->
- 发布 Gemini 4 Argon、Pi 1.0、Clef、Google Skills、Data Agent Kit 和 Olmo-core 3 六条动态，速览同步前五项；当前63条动态、42项持续关注。
- 更新 Gemini、Pi；新增 Clef、Data Agent Kit、Olmo-core，网页与MCP共享十份新增固定原文及MIT/Apache-2.0许可。
- AA完整快照更新为152个可绘制配置，306个2026年配置中154个缺坐标；修复releaseSlug发布日期映射，保留原始名称与空值；Arena92点及原日期保持。
- Google旗舰更新为Argon；Arena旧快照未收录该系列时明确显示缺项。同步双语README、项目管理总览及真实验收记录。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish six developments: Gemini 4 Argon, Pi 1.0, Clef, Google Skills, Data Agent Kit and Olmo-core 3; feature the first five in the overview: 63 developments and 42 watch profiles.
- Update Gemini and Pi; add Clef, Data Agent Kit and Olmo-core. Share ten new fixed originals with MIT/Apache-2.0 license text through web and MCP.
- Refresh the complete AA snapshot: 152 plotted configurations and 154 missing coordinates among 306 releases from 2026. Resolve releaseSlug date references and retain source names/nulls; preserve Arena's 92 points and dates.
- Select Argon as Google's flagship and explicitly show its absence in the unchanged Arena snapshot. Synchronize bilingual READMEs, project management and validation evidence.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-7、REQ-8-9、REQ-9、REQ-11。图表只采用本次整批来源值，不混用旧分数；AA榜单标示v4.3，Argon详情方法页细分v4.3.2，页面说明保留此区别。无数据库结构或API变更。发布、93项回归、47次MCP协议调用、双端页面及v1.5.22正式部署已核对，见[验收记录](docs/validation/2026-10-02-editorial.md)。独立AI客户端跨日验收和连续全来源成功仍未完成。

<a id="v1.5.21"></a>
## v1.5.21 · 五项动态与 Kumo Tabular 固定原文 · 2026-09-30

### 更新重点

<!-- release-summary:zh:start -->
- 发布 GPT-6.1 Sol、Dots、DevDay 开发工具、Muse for Small Business、Kumo Tabular 五条动态，本期速览同步五项。
- 持续关注新增 Kumo Tabular：表格上下文分类与回归、采用入口、版本及限制；当前57条动态、39项持续关注。
- 网页与MCP提供 Kumo 的固定模型卡、代码README、第三方许可说明、Apache-2.0及OpenMDW-1.1全文，保留版本、署名与许可。
- 明确Sol缓存／长上下文价格、Dots权限及额度、MCP Events提案、Decisions有限预览与Muse地区边界；AA133／Arena92图表保持既有快照。同步双语README、项目管理总览与验收记录。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish five developments: GPT-6.1 Sol, Dots, DevDay developer tools, Muse for Small Business and Kumo Tabular; refresh all five overview entries.
- Add Kumo Tabular to Model watch profiles with tabular in-context prediction, adoption requirements and limitations: 57 developments and 39 watch profiles.
- Share five fixed Kumo originals via web and MCP: model card, code README, third-party license statement, Apache-2.0 and OpenMDW-1.1 licenses, preserving revisions and attribution.
- Clarify Sol cache/long-context pricing, Dots permissions and usage, proposed MCP Events, limited Decisions preview and Muse availability. Preserve AA133/Arena92 snapshots and update bilingual READMEs, project management and validation.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-8-9、REQ-9、REQ-11。仅内容与版本交付，不改变数据库结构和接口。实际状态见[本批验收](docs/validation/2026-09-30-editorial.md)。准时日报、连续全来源成功及Jev官方全文缺口仍未关闭。

<a id="v1.5.20"></a>
## v1.5.20 · 五项资料与 Kitesurf 接入原文 · 2026-09-29

### 更新重点

<!-- release-summary:zh:start -->
- 发布 Sonnet 5.5、Holo4、Cloudflare cf／Forge、YODAS v3 四条动态，并同步本期速览；保留原始日期、版本与采用限制。
- 持续关注新增 Kitesurf，介绍 WebMCP、Browser Run 接入、终端查看与兼容边界；当前52条动态、38项持续关注。
- 网页与MCP同步六份固定原文：Forge README与Apache-2.0许可；Kitesurf采用文档、Cloudflare授权声明、CC-BY-4.0与MIT许可证。
- 区分Sonnet单token价格与任务成本、Holo4两型号许可、YODAS标注覆盖以及Kitesurf不同日期的文档数据；AA133／Arena92保持。同步中英文README、项目管理总览与验收记录。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish Sonnet 5.5, Holo4, Cloudflare cf/Forge and YODAS v3, and refresh the overview while preserving original dates, versions and adoption limits.
- Add Kitesurf to Tool watch profiles, covering WebMCP, Browser Run access, terminal rendering and compatibility: 52 developments and 38 watch profiles.
- Share six fixed originals through web and MCP: Forge README and Apache-2.0 license; Kitesurf adoption documentation, Cloudflare attribution statement, CC-BY-4.0 and MIT licenses.
- Distinguish Sonnet token pricing from task cost, Holo4 model licenses, YODAS annotation coverage and dated Kitesurf documentation. Keep AA133/Arena92; update bilingual READMEs, project management and validation.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-8-9、REQ-9、REQ-11。内容及版本交付，不改变数据库结构、接口或账户权限。实际结果见[本批验收](docs/validation/2026-09-29-editorial.md)。准时日报、连续全来源成功及Jev官方全文缺口仍未关闭。

<a id="v1.5.19"></a>
## v1.5.19 · 六项资料与 relore 原文 · 2026-09-28

### 更新重点

<!-- release-summary:zh:start -->
- 发布 Copilot 本地沙箱、Nemotron 3 Diarization、LeRobot 人形机器人流程、Ember-1 和 DeepSeek DSec 五条动态，同步本期速览；原始发布日期与本站核对日分别保留。
- 持续关注新增 relore，说明已有修复检索、历史决定追溯与当前代码核验；当前48条动态、37项持续关注。
- 网页与MCP共享 relore 同一固定提交的README、部署说明、使用说明、版本记录与Apache-2.0许可证五份原文；其他材料按已核实范围提供链接。
- 保留 Ember 训练支持说明差异、DSec 未确认整体开源与各项未复测边界；AA133点／Arena92点保持。同步中英文README、项目管理总览与发布验收。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish five developments: Copilot local sandboxing, Nemotron 3 Diarization, LeRobot humanoids, Ember-1 and DeepSeek DSec. Refresh the overview while keeping original publication and review dates distinct.
- Add relore to the Tool watch category, covering work-in-progress discovery, historical decisions and verification against current code: 48 developments and 37 watch profiles.
- Share five originals from one fixed relore commit through web and MCP: README, operations, CLI guide, changelog and Apache-2.0 license. Other materials retain verified source links.
- Disclose conflicting Ember training availability, unconfirmed DSec platform open-source availability and untested claims. Keep the 133-point AA and 92-point Arena snapshots; update bilingual READMEs, project management and validation.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-8-9、REQ-9、REQ-11。修正三处随公开资料增长而失效的测试数据隔离，74项相关回归通过。内容与版本交付，不改变接口、数据库结构、注册或执行权限。实际结果见[本批验收](docs/validation/2026-09-28-editorial.md)。日报准时送达、连续全来源成功和Jev官方正文缺口未关闭。

<a id="v1.5.18"></a>
## v1.5.18 · Muse 实时形象与三项持续关注 · 2026-09-27

### 更新重点

<!-- release-summary:zh:start -->
- 发布 Muse Realtime Avatar 技术动态并同步本期速览；明确实时形象与 Muse Spark 文本模型的区别，保留官方指标与开放范围。
- 持续关注新增 Ollaya、Whiteboard、AgentRun，按工具／Harness展示用途、采用入口及限制；当前43条动态、36项持续关注。
- 为网页与MCP补充三个项目共10份固定提交原文，包括README、API／采用说明、版本记录、许可证和NOTICE；保留署名与SHA-256。
- 两张模型图表保留已审核AA133点、Arena92点及真实日期。同步中英文README、项目管理总览与实际发布验收。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish the Muse Realtime Avatar technical announcement and refresh the overview, distinguishing real-time embodiment from Muse Spark text-model scores and documenting reported metrics and availability limits.
- Add Ollaya, Whiteboard and AgentRun to the Tool/Harness watch categories with adoption paths and limitations, reaching 43 developments and 36 watch profiles.
- Provide 10 fixed-revision originals through web and MCP: READMEs, API/adoption guides, changelog, licenses and NOTICE, preserving attribution and SHA-256 hashes.
- Retain the reviewed 133-point AA and 92-point Arena snapshots and their genuine dates. Update both READMEs, the project overview and release verification evidence.
<!-- release-summary:en:end -->

对应REQ-4、REQ-6、REQ-8-9、REQ-9、REQ-11。内容发布，不改变数据库结构、注册或执行权限；MCP读取资料不会自动安装工具。实际验证见[本批验收](docs/validation/2026-09-27-editorial.md)。准时日报、连续来源成功与Jev官方正文等缺口未关闭。

<a id="v1.5.17"></a>
## v1.5.17 · 三项动态与 Arena 最新快照 · 2026-09-26

### 更新重点

<!-- release-summary:zh:start -->
- 发布已确认的 LFM2.5-VL-DSpark、Transformers GGUF 与 Gemini Connected Apps；42 条动态、33 项持续关注，本期速览同步，保留 Muse 与 Live Avatar。
- Arena 采用 9 月 25 日来源数据、9 月 26 日核对：92 个可绘制配置，新增 Muse Spark 1.3、Opus 5.5、MiMo V2.6 等点；旗舰筛选同步至 9 个有完整坐标的系列。
- AA 保留此前 133 点及原核对日期；Muse Spark 1.3 max／xhigh 已在其中。两站评分、价格单位和缺项分别展示，不互相替代。
- 为网页与 MCP 提供固定提交的 Transformers GGUF 文档及 Apache-2.0 许可证全文；其余官网材料保持仅链接，性能数字保留作者实测与本站未复测边界。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish the approved LFM2.5-VL-DSpark, Transformers GGUF and Gemini Connected Apps developments: 42 news items and 33 watch profiles, with an updated overview retaining Muse and Live Avatar.
- Refresh Arena using September 25 source data reviewed on September 26: 92 plotted configurations, including Muse Spark 1.3, Opus 5.5 and MiMo V2.6; nine flagship series now have complete coordinates.
- Preserve the existing 133-point AA snapshot and its review date, including Muse Spark 1.3 max/xhigh. Keep each source’s score, price unit and missing-data disclosures separate.
- Share fixed-revision Transformers GGUF documentation and its Apache-2.0 license through web and MCP. Other announcements remain link-only, and reported benchmarks are not presented as independent FieldToFit tests.
<!-- release-summary:en:end -->

对应 REQ-4、REQ-6-2、REQ-7、REQ-8-9、REQ-9、REQ-11。修复长模型版本号撑破手机动态卡片的问题。日期证据校验新增官方模型卡域名 huggingface.co，仍限制 HTTPS、精确域名和安全 URL。未变更数据库结构、凭据、注册或执行权限。实际验证及部署状态见[本批验收](docs/validation/2026-09-26-editorial.md)。

<a id="v1.5.16"></a>
## v1.5.16 · 六项动态与 Strands Harness 材料更新 · 2026-09-25

### 更新重点

<!-- release-summary:zh:start -->
- 发布用户确认的 A–F：Gemini 3.8 TTS、Antigravity SDK 本地模型、Meta Muse、Strands Harness、FLUX 3 Action 与 Gemini Live Avatar；当前 39 条动态、33 项持续关注。
- 本期速览同步五项新动态；Strands 同时加入持续关注的 Harness 分类，以表格说明默认机制、采用入口及限制。既有动态仍保留。
- Antigravity、Strands 与 FLUX 提供 10 份去重后的固定版本原文，包括 README、采用说明、许可证及 NOTICE；网页和 MCP 共享材料，未取得再分发许可的公告仍仅链接。
- 保留真实原文日期、本站核对日及使用边界；FLUX 代码文档的 Apache-2.0 不替代模型权重的自定义许可。两张模型图表保持此前已审核快照。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish the approved A–F topics: Gemini 3.8 TTS, local models in Antigravity SDK, Meta Muse, Strands Harness, FLUX 3 Action and Gemini Live Avatar, reaching 39 developments and 33 watch profiles.
- Refresh the five-item overview and add Strands to the Harness watch category, documenting default mechanisms, adoption paths and limitations while retaining earlier developments.
- Provide 10 distinct fixed-revision originals from Antigravity, Strands and FLUX, including READMEs, adoption guides, licenses and NOTICE files. Web and MCP share these materials; unlicensed announcements remain link-only.
- Preserve original dates, review dates and availability boundaries. Apache-2.0 for FLUX repository code and documentation does not replace the model weights’ custom license. Existing reviewed model chart snapshots are retained.
<!-- release-summary:en:end -->

对应 REQ-4、REQ-6-2、REQ-8-9、REQ-9、REQ-11。未变更数据库结构、接口、注册或执行权限；MCP读取材料不安装或执行外部工具。各项真实验证与部署状态见[本批验收](docs/validation/2026-09-25-editorial.md)。

<a id="v1.5.15"></a>
## v1.5.15 · 站点地图读取提速 · 2026-09-23

### 更新重点

<!-- release-summary:zh:start -->
- 站点地图改为一次只读事务获取公开集合、归并关系和真实更新时间，省去重复的远程维护状态查询；正式响应从约 8.7–9.1 秒降至 2.11–2.67 秒。
- 保留同源公开校验、草稿与下架排除、归并排除和无缓存规则；现有介绍及正文不改写。
- Google 域名 DNS 验证已完成，地图已提交且实际网址测试通过；地图报告仍显示无法抓取，尚未确认成功读取或收录。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Read published collections, reviewed merges and genuine modification dates in one read-only transaction for the sitemap, removing repeated remote maintenance lookups; production responses improved from about 8.7–9.1 seconds to 2.11–2.67 seconds.
- Preserve shared public validation, draft/withdrawal/merge exclusions and no-cache behavior without rewriting existing introductions or content.
- Google domain DNS verification is complete, and the submitted sitemap passed a live URL test; its report still shows a fetch failure, with successful processing and indexing unconfirmed.
<!-- release-summary:en:end -->

对应 REQ-18-4/5/6。合入 v1.5.14 最新内容，保留全部 70 个地图网址和日期。34 项相关测试、远端构建、正式单次 Turso 读取及健康／MCP 版本通过。实测原地图响应约 8.7 秒；本批解决已确认的读取开销，不将其推断为 Google 失败的确定原因。不新增数据库或缓存，不变更公开 API/MCP。实际验证与上线结果见[搜索验收记录](docs/validation/2026-09-22-search.md)。

<a id="v1.5.14"></a>
## v1.5.14 · 五项动态与模型图表更新 · 2026-09-23

### 更新重点

<!-- release-summary:zh:start -->
- 发布 Opus 5.5、GPT-6 Sol/Luna、Step 5 Preview、阿里云 AI 路线图及 rabbitOS 3 五项确认内容；速览加入前两项，保留原有动态，当前 33 条动态、32 项持续关注。
- 更新 AA / Arena 两张能力与价格图至本站 9 月 23 日核对快照，分别绘制 133 / 84 个配置；保留各自单位、评分区间及缺项，Arena 来源截止日为 9 月 13 日。
- 旗舰名单更新 Opus 5.5、Grok 4.7 和 MiMo V2.6 Pro；未进入 Arena 或缺价格的系列明确说明，不拿旧系列代替。兼容 AA 新数值成本字段，避免误用 token 单价。
- 网页与 AI 同源资料保留原始出处、日期和限制；新增五项的官网正文均仅链接，不声称已提供原文全文。实际验收与部署状态见本批证据。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish the five approved developments on Opus 5.5, GPT-6 Sol/Luna, Step 5 Preview, Alibaba’s AI roadmap and rabbitOS 3; feature the first two while retaining earlier news, for 33 developments and 32 profiles.
- Refresh AA and Arena snapshots reviewed on September 23, plotting 133 and 84 configurations with independent units, score intervals and explicit gaps. Arena’s source cutoff is September 13.
- Select Opus 5.5, Grok 4.7 and MiMo V2.6 Pro as current flagship representatives; show missing Arena listings or prices without substituting older series. Support AA’s numeric task-cost field without substituting token prices.
- Preserve source links, original dates and limitations in shared web and AI content. The five new developments provide links to official materials, not licensed full-text copies. Verification and deployment status are recorded below.
<!-- release-summary:en:end -->

对应 REQ-6-2、REQ-7-2/3/4/5、REQ-8-9、REQ-11。公开接口和数据库结构不变；每日来源检查仍不自动发布图表。实际数据、双端预览、回归及正式部署以[本批验收](docs/validation/2026-09-23-editorial.md)为准。

<a id="v1.5.13"></a>
## v1.5.13 · 搜索页面发布配置修正 · 2026-09-23

### 更新重点

<!-- release-summary:zh:start -->
- 纳入 v1.5.12 的搜索可读主入口、已发布内容独立页、逐页信息及自动站点地图；既有标题、介绍和正文保持原样。
- 修正 Vercel 上传排除规则，只排除根目录维护脚本，保留生成搜索页面外壳所必需的前端构建脚本；首页及 index.html 永久跳转到 For you，避免静态空壳抢先响应。
- 保留旧长页链接、公开 API/MCP 和累计访问数据；正式 65 个页面、双端 40 项检查及健康／MCP 版本通过，站长账号验证及搜索提交仍待执行。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Include v1.5.12's crawlable main pages, published detail URLs, page metadata and automatic sitemap while preserving existing titles, introductions and body copy.
- Fix the Vercel upload exclusion to omit only root maintenance scripts and retain the frontend script required to generate the search HTML shell; permanently redirect the root and index.html to For you before static-file handling.
- Preserve long-page links, public API/MCP and cumulative visits. Production verification passed for all 65 pages, 40 browser checks and health/MCP versions; webmaster verification and search submission remain pending.
<!-- release-summary:en:end -->

v1.5.12 首次远端构建因 `scripts/` 规则同时排除 `frontend/scripts/` 而失败，未替换当时的 v1.5.11 正式站。本批将规则限定为 `/scripts/`，新增修复交付按项目规则递增补丁版本；不改数据库或发布内容。初次 v1.5.13 验收另发现静态根页面抢先响应，本批追加 Vercel 根入口永久跳转并于 2026-09-23 完成线上复验。实际远端构建、正式接口与网页结果见[搜索页面验收](docs/validation/2026-09-22-search.md)。

<a id="v1.5.12"></a>
## v1.5.12 · 搜索可读页面与已发布内容独立页 · 2026-09-22

<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 保留现有主入口标题、介绍和正文；抽取同一份既有介绍供初始 HTML 与网页读取，没有改写宣传文案。
- 已发布动态与持续关注拥有独立网址，复用原有阅读、资料交接和访问计数组件；新分享和目录使用独立页，旧长页锚点继续可用。
- 增加同源公开 HTML、逐页搜索信息、robots 和自动 sitemap；草稿不公开，下架立即移除，归并仅跳转到公开目标，错误页返回真实状态。
- 本批开发与隔离验收记录见下方；正式站仍为 v1.5.11，尚未部署搜索功能，也未执行搜索平台验证或提交。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Preserve existing main-page titles, introductions and body copy; share the same existing introductions between initial HTML and the client without rewriting promotional text.
- Add stable URLs for published news and ongoing-watch profiles, reusing reading, handoff and visit counting; new shares and directory links open details while old long-page anchors remain valid.
- Add public HTML, page-specific metadata, robots and an automatic sitemap; exclude drafts, remove withdrawn content immediately, redirect merged identities only to public targets and return real error statuses.
- Development and isolated verification are recorded below. Production remains v1.5.11; search features have not been deployed and webmaster verification/submission has not been performed.
<!-- release-summary:en:end -->

该源码批次随后纳入 v1.5.13 正式发布，未单独创建 v1.5.12 发布标签。对应 REQ-18-1 至 4；按用户补充约束保留既有文案，REQ-18-5/6 的平台提交和效果观察仍待执行。API/MCP 内容契约与生产数据库不变；详情页不缓存，站点地图仅从公开集合生成，更新日期仅取实际发布内容变化，种子／静态页面无可靠修改日时省略。详情路由纳入现有 30 分钟访问会话。实际验收、部署准备与未验范围见[搜索页面验收](docs/validation/2026-09-22-search.md)。

<a id="v1.5.11"></a>
## v1.5.11 · 公共页脚全站累计访问次数 · 2026-09-22

### 更新重点

<!-- release-summary:zh:start -->
- 在公共页脚显示全站累计访问次数与真实统计起始日，支持手机、英文、深色主题及不可用提示。
- 按 30 分钟浏览器访问会话计数，刷新、换页、多标签页和重试不重复累加；数据库事务保证并发一致，累计值跨重启、迁移和明细清理保留。
- 提供统计说明与退出，排除隐私信号、管理、测试和已知机器人；只存短期摘要标识，不存浏览历史或完整 IP。
- 增加增量建表、启停配置和过期清理；正式站 v1.5.11、真实 Turso 迁移／事务及双端页脚已验，连续三日观察待验，搜索发现仍待开发。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Show cumulative site visits and the genuine start date in the public footer, including mobile, English, dark mode and unavailable states.
- Count 30-minute browser sessions without duplicate visits from refreshes, navigation, tabs or retries; atomic writes preserve totals through concurrency, restarts, migrations and identifier cleanup.
- Add an explanation and opt-out, respecting privacy signals and excluding administration, tests and known bots; retain only short-lived hashed identifiers, without browsing histories or full IP addresses.
- Add additive migration, collection controls and expiry cleanup; production v1.5.11, live Turso migration/transactions and desktop/mobile footers are verified. Three-day observation remains pending; search discovery is still unimplemented.
<!-- release-summary:en:end -->

对应 REQ-17-7 与 REQ-17-1/2/5/6 的首期范围。新增独立统计表及 `/api/analytics/total`、`/api/analytics/visit`；现有业务接口不变。默认停采，迁移与正式启用按[部署指南](docs/guides/deployment.md#全站访问次数)进行；不修改既有内容数据或公开账户策略。部署前合入 v1.5.10 内容提交，保留两批历史和最新公开内容。用户已对齐 REQ-18 首期为主入口与已发布内容独立页，本轮仅登记该范围，不执行 SEO 开发或提交。实际验证与未验边界见[访问次数验收](docs/validation/2026-09-22-visits.md)。

<a id="v1.5.10"></a>
## v1.5.10 · MiMo、Grok、Tokenizers 与 Laya · 2026-09-22

### 更新重点

<!-- release-summary:zh:start -->
- 发布获确认的 MiMo V2.6、Grok 4.7、Tokenizers v1 候选版三条动态，并新增 Laya 持续关注模型；MiMo 与 Grok 同步本期速览，较早动态保留。
- For your AI 新增八份可分段读取的固定材料：MiMo Pro/Flash 模型卡、Tokenizers README/发布记录/许可、Laya README/模型卡/许可；保留原文、出处、版本与再分发说明。
- 明确 MiMo 9B 的许可缺口、Grok 官方材料仅链接、Tokenizers 候选版及基准范围、Laya 任务微调与判断错误边界；未运行模型或更改图表快照。
- 更新真实日报、MCP 跨日读取及周维护证据；来源延后、失败、积压和 Jev 官方正文缺失仍明确保留。访问统计与搜索发现需求文档继续保留，功能未开发。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish the approved MiMo V2.6, Grok 4.7 and Tokenizers v1 release-candidate developments, add the Laya model profile, and feature MiMo and Grok in the quick overview while retaining earlier news.
- Add eight pinned readable materials for personal AI: MiMo Pro/Flash model cards, Tokenizers README/release notes/license, and Laya README/model card/license, preserving original text, sources, revisions and redistribution notices.
- State the MiMo 9B license gap, link-only Grok sources, Tokenizers prerelease and benchmark scope, and Laya fine-tuning and decision-error limitations; no model execution or chart-snapshot updates.
- Record actual briefing delivery, cross-day MCP reading and the weekly maintenance review, retaining unresolved collection failures, deferrals, backlog and missing Jev source bodies. Traffic and search-discovery requirements remain documented, without implementation.
<!-- release-summary:en:end -->

对应 REQ-4、REQ-5、REQ-6-2、REQ-8-9、REQ-9-6、REQ-11、REQ-15-5。当前内容与正式部署以[本批验收](docs/validation/2026-09-22-editorial.md)为准；无应用功能或数据库迁移变化。此前 v1.5.8/v1.5.9 文档提交保留，不覆盖其版本记录。

<a id="v1.5.9"></a>
## v1.5.9 · 全站累计访问次数需求对齐 · 2026-09-22

<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 将 REQ-17 首期对齐为在公共页脚展示全站累计访问次数，新增 REQ-17-7 的位置、文案及双端验收要求。
- 明确按访问会话累计、30 分钟内刷新和换页不重复计数，保留真实起始日、持久累计及故障提示。
- 详细访客、内容、来源、复访和私有后台调整为后续范围；本批仅更新需求，功能尚未开发或部署。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Align the first phase of REQ-17 with a public footer showing cumulative site visits, adding REQ-17-7 for placement, wording and desktop/mobile acceptance.
- Define session-based counting without duplicate visits from refreshes or navigation within 30 minutes, with a genuine start date, persistent totals and failure states.
- Defer detailed visitor, content, acquisition, return-visit and private dashboard analytics; this batch updates requirements only, without implementation or deployment.
<!-- release-summary:en:end -->

对应 REQ-17-7、REQ-17 首期范围与相关分期；REQ-18 搜索发现方案保留。无功能、公开 API 或数据库迁移变化。文档与版本核对见[当日需求核对记录](docs/validation/2026-09-22-traffic-search.md)。

<a id="v1.5.8"></a>
## v1.5.8 · 访问统计与搜索发现需求方案 · 2026-09-22

<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 新增 REQ-17：明确独立访客、浏览量、会话、内容曝光、来源与复访口径，设计站内采集和私有流量后台。
- 新增 REQ-18：规划独立内容网址、可抓取正文、逐页元数据、站点地图，以及 Google、Bing、百度验证与提交。
- 记录分期、隐私控制、兼容方案、验收条件及真实现状；本批仅交付需求文档，功能未开发、未部署，未提交搜索引擎。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add REQ-17 with definitions for unique visitors, page views, sessions, visible content, acquisition and return visits, plus first-party collection and a private dashboard design.
- Add REQ-18 covering stable content URLs, crawlable HTML, per-page metadata, sitemaps, and verification and submission for Google, Bing and Baidu.
- Record phases, privacy controls, compatibility, acceptance criteria and observed baselines; this batch delivers requirements only, without feature implementation, deployment or search-engine submission.
<!-- release-summary:en:end -->

对应 REQ-17-1 至 REQ-17-6、REQ-18-1 至 REQ-18-6，并关联 REQ-14-3/4。无功能、API 或数据库迁移变化；公开账号继续关闭，应用案例仍暂缓。源码文档批次 v1.5.8 与正式站版本分开记录；仓库检查及只读核对的实际结果见[本批证据](docs/validation/2026-09-22-traffic-search.md)。

<a id="v1.5.7"></a>
## v1.5.7 · 热门线索核验与日报漏项检查 · 2026-09-21

### 更新重点

<!-- release-summary:zh:start -->
- 修复旧候选指标或材料变化后未重评的问题，保存真实来源观测时间，保留人工分组与用户处理决定。
- 每日审阅增加独立“优先核验”入口与理由；高讨论不自动变成可信材料，累计 Star 不冒充增长。
- 日报增加选题检查、逐项或批量编辑记录及准备前漏项检查；明确当天处理容量、剩余积压和无变化记录复用。
- 本地安排接入同一检查与记录流程；用 Jev 发布前真实快照验证漏报修复，公开资料与发布权限不变。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Reassess existing candidates when metrics or source material change, retain actual observation times, and preserve manual groups and owner decisions.
- Add a separate investigation-priority view with reasons; discussion signals do not establish factual quality, and cumulative stars are not growth.
- Add briefing selection checks, individual or bulk editorial records, and a preparation gate, with explicit daily capacity, backlog and unchanged-evidence reuse.
- Connect the existing local briefing workflow to these checks and replay the missed Jev lead from a prepublication snapshot without changing public content or publication permissions.
<!-- release-summary:en:end -->

对应 REQ-2-1/3/4/5、REQ-11-1。沿用既有私密表和公开接口，无数据库迁移。327项回归通过、1项跳过；最终50项针对性回归、桌面／手机、生产版本和公开内容不变已核对；既有每日安排已更新。状态与真实验收见[本批记录](docs/validation/2026-09-21-selection.md)；未来自然日的主动选题质量与准时日报需继续观察。

<a id="v1.5.6"></a>
## v1.5.6 · 图像、同传与 Jev 决策模型 · 2026-09-21

### 更新重点

<!-- release-summary:zh:start -->
- 发布确认的 Qwen-Image-2.1、Qwen3.8-LiveTranslate 与 Jev 三条动态，同步本期速览；OpenClaw 表补充 v2026.9.5 并保留旧版本。
- 图像模型单列研究许可；同传区分语音与文字覆盖、API与博客日期；Jev区分结构化输出与判断正确性，保留Vercel采用数据的统计范围。
- 网页与 MCP 共用公开介绍、逐点解读和来源清单；本批新增官方材料仅链接，不声称取得全文许可或运行模型。
- 排查 Jev 漏报：9月16日官方发布已入候选，但优先级未跟随指标刷新，社区线索未追溯至官方；改进方案列入项目管理总览，尚未开发。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish the approved Qwen-Image-2.1, Qwen3.8-LiveTranslate and Jev developments, refresh the quick overview, and add OpenClaw v2026.9.5 while retaining earlier versions.
- Highlight the image model's research license, distinguish translation modalities and source dates, and separate Jev's typed output from decision correctness and Vercel-specific adoption figures.
- Share introductions, editorial notes and source inventories through the website and MCP; new official materials remain links, without claims of full-text redistribution rights or execution tests.
- Audit the missed Jev recommendation: its official announcement entered the inbox on September 16, but priority data went stale and related community leads were not followed; proposed improvements are recorded, not implemented.
<!-- release-summary:en:end -->

对应 REQ-2-3/4/5、REQ-5、REQ-6-2、REQ-8-9、REQ-9、REQ-10/11、REQ-15。D-23／D-24／D-25 与 CW-A06 已发布，当前 25 条动态、31 项持续关注。81 项相关回归、构建、双端页面和公开 MCP 同源检查通过。正式站和 MCP 已核对 v1.5.6；源码发布回执见[本批验收](docs/validation/2026-09-21-editorial.md)。无应用功能、数据库迁移或采集配置变更；采集连续成功和日报准时交付仍未通过。

<a id="v1.5.5"></a>
## v1.5.5 · 多模态模型、开发客户端与 Harness 研究 · 2026-09-20

### 更新重点

<!-- release-summary:zh:start -->
- 发布用户确认的四项日报内容：Qwen3.8-Omni-Flash、Kimi Code Desktop、Copilot 开发流程更新，以及 Harness 计划与验收研究。
- 本期速览同步四条动态；Qwen 模型表补充 Omni-Flash 分支，保留旧版本、原文日期、采用条件和未实测边界。
- 在动态和 Qwen 资料中提供同一固定提交的 README、安装说明和 Apache-2.0 许可证；其余官方材料明确为来源链接，网页与 MCP 同源读取。
- 记录真实日报补发、内容发布与读取验收；每日采集仍有延期或获取问题，不将本批内容发布写成连续运行验收通过。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish four approved briefing items: Qwen3.8-Omni-Flash, Kimi Code Desktop, Copilot workflow updates, and research on harness planning and verification.
- Refresh the quick overview and add the Omni-Flash branch to the Qwen table, retaining earlier versions, original source dates, adoption requirements and untested boundaries.
- Provide the README, installation guide and Apache-2.0 license from one pinned commit in both the development and Qwen profile; identify other official materials as links, shared by the website and MCP.
- Record actual late briefing delivery, publication and reading checks; outstanding collection failures and deferred sources remain separate from this content release.
<!-- release-summary:en:end -->

对应 REQ-4、REQ-6-2、REQ-8-9、REQ-9、REQ-10/11、REQ-15。D-19／D-20／D-21／D-22 及 CW-M07 已发布，当前 22 条动态、31 项持续关注；三份独立原文共 25,982 字符。81 项回归、构建、双端网页、原文重建与资料包通过；正式站及 MCP 已核对 v1.5.5。实际结果见[本批验收](docs/validation/2026-09-20-editorial.md)。本批沿用既有发布接口，无新增功能、数据库迁移或采集配置变化；不安装或运行所介绍的工具。

<a id="v1.5.4"></a>
## v1.5.4 · Word 与接口生成工具动态 · 2026-09-18

### 更新重点

<!-- release-summary:zh:start -->
- 发布用户确认的 ChatGPT for Word 与 Speakeasy 接口生成工具两条动态，分别说明文档内编辑、SDK／CLI 与两类 MCP 的用途及使用边界。
- 本期速览与两条动态同步，保留 9 月 17 日原文日期、9 月 18 日核对日期、具体解读和既有对象关联；持续关注不重复新增对象。
- 区分官方页面链接与获准收录的固定版本原文；Speakeasy 公告和仓库的生成产物许可描述差异逐项保留，不宣称安装或生成实测。
- 同步版本与项目管理记录：三日采集记录已齐，连续成功和 08:00 准时日报未通过；9 次真实 MCP 调用有证据，客户端最终回答未完成。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish the approved ChatGPT for Word and Speakeasy API-generation developments, explaining in-document editing, SDK/CLI output, two MCP uses and adoption boundaries.
- Update the quick overview with both developments, retaining September 17 source dates, September 18 review dates, specific notes and existing-object links without duplicating watch profiles.
- Distinguish official source links from licensed, pinned source text; preserve the difference between Speakeasy announcement and repository descriptions of generated-code licensing, without claiming installation or generation tests.
- Synchronize release and project records: three days of collection records are complete, continuous success and 08:00 briefing punctuality did not pass, and nine real MCP calls are evidenced without a completed final client answer.
<!-- release-summary:en:end -->

对应 REQ-4、REQ-6-2、REQ-8-9、REQ-9-3/6、REQ-11、REQ-15-1/5。D-17 ChatGPT for Word 与 D-18 Speakeasy 已发布，本期速览同步；当前 18 条动态、31 项持续关注。Speakeasy 三份固定原文共 47,095 字符，原文重建、资料包、桌面／手机、81 项相关回归和构建通过；正式站与 MCP 均为 v1.5.4。见[本批内容与运行验收](docs/validation/2026-09-18-editorial.md)。不新增 MCP 工具，不涉及数据库迁移或采集配置修改。

<a id="v1.5.3"></a>
## v1.5.3 · Diagram Design Skill 与固定原文 · 2026-09-17

### 更新重点

<!-- release-summary:zh:start -->
- 持续关注 → Skill 新增 Diagram Design，说明技术解释图的选型、可编辑 HTML／SVG、导出方式及使用边界。
- 同一固定提交收录 README、核心 Skill、导出说明、MIT 许可、第三方许可及插件清单六份完整文件，供 MCP 检索、分段读取与资料包下载。
- 保留插件版本与 Skill 元数据的区别，说明 README 与核心图形目录计数差异；未安装、执行或宣称生成效果实测。
- 同步 v1.5.3 中英文 README、版本记录、唯一项目管理总览和实际验收结果；沿用现有发布流程及 MCP 接口。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add Diagram Design under ongoing-watch Skills, explaining diagram selection, editable HTML/SVG, export behavior and adoption boundaries.
- Publish six complete files from one pinned commit: README, core Skill, export guide, MIT license, third-party notices and plugin manifest, available through MCP search, segmented reading and bundles.
- Distinguish plugin and Skill metadata versions and disclose the README/type-directory count mismatch; no installation, execution or diagram-generation result is claimed.
- Synchronize the v1.5.3 bilingual READMEs, changelog, single project-management overview and validation evidence using the existing publication and MCP interfaces.
<!-- release-summary:en:end -->

对应 REQ-4、REQ-6、REQ-8-9、REQ-9、REQ-10。CW-S05 已发布；正式站与 MCP 均为 v1.5.3，共 16 条动态、31 项持续关注。81 项相关回归、构建、桌面／手机和六份原文逐字重建验证通过。实际网页、MCP 原文和应用部署结果见[Skill 内容验收](docs/validation/2026-09-17-diagram-design.md)。无数据库迁移，不安装项目或执行其脚本。

<a id="v1.5.2"></a>
## v1.5.2 · Gemini Live 动态与原文取材 · 2026-09-17

### 更新重点

<!-- release-summary:zh:start -->
- 新增 Gemini 3.8 Live 动态，分别说明异步工具调用、Extended Thinking 和接入材料；保留 9 月 15 日发布日期与 9 月 17 日核验日期。
- Gemini 持续关注表补充两款 Live 分支，保留 Flash 版本；两份 Google 官方文档按许可保存正文、链接、代码及固定快照，网页与 MCP 同源读取。
- 记录 Hermes 原文取材对照实验与无账号关注更新方案；Hermes 候选正文尚未发布，关注功能尚未开发，不把计划写成已上线。
- 同步中英文 README、唯一项目管理总览与发布验收记录，继续使用既有审核、资料包和 MCP 接口。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add the Gemini 3.8 Live development with source-backed notes on asynchronous tools, Extended Thinking and adoption materials; distinguish the September 15 announcement from the September 17 review.
- Extend the Gemini watch table with both Live variants while retaining Flash; preserve two licensed Google documentation snapshots with text, code and links, shared by the website and MCP.
- Record the Hermes source-reading comparison and the approved account-free following plan; the Hermes candidate remains unpublished and following remains unimplemented.
- Synchronize both READMEs, the single project-management overview and publication evidence while retaining the existing review, bundle and MCP interfaces.
<!-- release-summary:en:end -->

对应 REQ-4、REQ-6、REQ-8-9、REQ-9、REQ-10/11。D-16 与 CW-M03 已发布，正式站与 MCP 均为 v1.5.2；当前 16 条动态、30 项持续关注。81 项相关回归、前端构建、桌面／手机及公开 MCP 分段原文校验通过。无数据库迁移，无新 MCP 工具。部署和真实验证结果见[内容验收](docs/validation/2026-09-17-editorial.md)；[Hermes 实验](docs/validation/2026-09-17-hermes-materials.md)不代表候选已上站。

<a id="v1.5.1"></a>
## v1.5.1 · 日报三项内容发布 · 2026-09-16

### 更新重点

<!-- release-summary:zh:start -->
- 发布用户确认的 Salesforce in Claude 与 Agent 开发／CI 工程实践两条动态，保留原文日期、逐点解读与关联资料。
- 持续关注新增 Hermes Agent，提供 v0.21.3 固定版本、运行方式与稳定性修复表；原文覆盖明确标为仅链接，不冒充运行实测。
- 同步 For you、For your AI 与统一 MCP 检索，记录私密提案确认、双端预览和发布过程；中英文 README、项目管理总览及版本记录同步更新。
- 补录真实 Codex 客户端的 8 次 MCP 跨日读取证据；无变化修订与固定原文末段续读通过，连续三日和准时日报仍未验收通过。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish the approved Salesforce in Claude and agentic-coding/CI developments, preserving source dates, specific editorial notes and related profiles.
- Add Hermes Agent to ongoing watch with the fixed v0.21.3 release, operating details and stability fixes; explicitly label source links and untested runtime claims.
- Share the reviewed content across For you, For your AI and unified MCP lookup; record proposal approval, dual previews and publication, and synchronize both READMEs and the project overview.
- Record eight real Codex MCP calls for next-day revision checks and fixed-revision continuation; three-day operation and punctual briefing delivery remain unverified.
<!-- release-summary:en:end -->

对应 REQ-6、REQ-8-9、REQ-9-3/6、REQ-10、REQ-11。已发布 D-14、D-15、CW-A08，正式站运行 v1.5.1，共 15 条动态、30 项持续关注。311 项回归、前端构建、桌面／手机双端预览和生产 MCP/API 同源取材通过；结果见[内容与跨日取材验收](docs/validation/2026-09-16-editorial.md)。无数据库迁移，不改变采集周期、账户或模型图表。

<a id="v1.5.0"></a>
## v1.5.0 · 统一取材入口 · 2026-09-15

### 更新重点

<!-- release-summary:zh:start -->
- 新增 `curated_lookup` 与同源 HTTP 入口，一次检索已发布动态、持续关注和公开原文，返回命中原因、片段、出处、版本、覆盖与精确续读参数。
- 动态和持续关注支持审核别名，保存不公开、发布后可检索；归并保留旧编号、合并别名并支持撤销，现有 MCP 地址与工具继续兼容。
- For your AI 新增搜索预览、范围与类型筛选、复制交接及新旧材料混合资料包；游标固定顺序，逐页重新核对权限，撤回正文不从旧结果泄露。
- 完成 311 项本地回归、桌面／手机浏览器及 HTTP MCP 分段原文哈希验证；同步唯一项目管理总览、中英文 README 和接入指南。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add `curated_lookup` and a shared HTTP endpoint to discover published developments, ongoing-watch profiles and public stored text, with match reasons, excerpts, sources, versions, coverage and exact reading arguments.
- Add reviewed aliases to current content: drafts remain private until publication; merges retain old IDs and aliases with undo support, preserving the existing MCP URL and tools.
- Add search previews, scope/type filters, copy handoff and mixed-source packages to For your AI; cursor pages preserve order and recheck live permissions without exposing withdrawn text.
- Validate 311 local regression tests, desktop/mobile browsers and HTTP MCP source reconstruction by hash; synchronize the single project-management overview, bilingual READMEs and connection guides.
<!-- release-summary:en:end -->

对应 REQ-8-9，关联别名审核、MCP 兼容及资料包。已部署至 fieldtofit.top：13 项精选工具、跨内容检索和桌面／手机取材通过；13 条动态与 29 项持续关注的内容修订保持不变。无新增数据库表、索引迁移或内容发布。生产原文按 5 段重建哈希通过；实际验收见[验收记录](docs/validation/2026-09-15-unified-lookup.md)，需求状态见[项目管理总览](FieldToFit-PM.md#req-8-9)。

<a id="v1.4.1"></a>
## v1.4.1 · 生产迁移兼容修复 · 2026-09-15

<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 修复六张维护表在 Turso 上的增量升级：使用单次服务端原子事务；本地 SQLite 同样显式开启事务，重复执行不改写既有数据。
- 包含 v1.4.0 的对象归并、关系和材料维护功能；部署前已验证生产备份，公开内容继续保留原修订。
- 新增远程增量升级的原子调用和重复执行回归测试，同步中英文 README 与唯一项目管理总览。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Fix incremental maintenance-table upgrades on Turso with a single atomic server-side transaction; use an explicit SQLite transaction and preserve existing data on repeat upgrades.
- Include v1.4.0 identity review, relationships and material maintenance. The production backup was verified before upgrading; published content retains its revisions.
- Add regression coverage for atomic remote upgrades and repeat execution; synchronize both READMEs and the single project-management overview.
<!-- release-summary:en:end -->

部署检查发现 v1.4.0 的远程增量升级未开启事务，未完成切站；本补丁按既定 z 递增规则修复后发布。对应 REQ-15 及 REQ-3/5/9/10，已部署至 fieldtofit.top，健康接口和 MCP 均为 v1.4.1；管理只读、桌面／手机和新旧变化读取通过，公开 13 条动态／29 项持续关注修订不变。验证与部署状态见[同批验收](docs/validation/2026-09-15-stewardship.md)。

<a id="v1.4.0"></a>
## v1.4.0 · 对象归并与材料持续维护 · 2026-09-15

<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 内容管理新增私密候选归组、对象／事件归并预览、冲突字段确认和撤销记录；保留旧编号与原始材料，后续编辑不会被撤销操作覆盖。
- 新增带来源和适用版本的双向关系，网页、MCP 与资料包读取同一维护状态；旧链接显示归并去向。
- 每日检查材料访问，连续三个自然日失败进入复核、七天提升优先级；记录变化、恢复、延期及公开复核说明，不自动发布或删除正文。
- MCP 的 curated_changes 新增 scope=workspace，读取当前动态、持续关注及材料变化，保持旧 scope=legacy 和各自游标兼容。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add private candidate grouping, reviewed object/event merge previews, explicit conflict choices and reversible merge records; retain identities and source materials without overwriting later edits.
- Publish source-backed, version-scoped bidirectional relationships and shared maintenance metadata across web, MCP and packages, with old-ID guidance.
- Check material access daily; three consecutive failed calendar days trigger review and seven raise priority. Track changes, recovery, deferral and reviewed notes without automatically publishing or deleting text.
- Add scope=workspace to curated_changes for current news, watch profiles and material events while preserving legacy scope and separate continuation cursors.
<!-- release-summary:en:end -->

用户已确认使用 v1.4.0。对应 REQ-3-1/3/4、REQ-10-3、REQ-5-8、REQ-9-5/7，关联 REQ-8。首轮为本地开发验收；部署时补充远程升级兼容修复，全部功能随 v1.4.1 上线。新增维护表需升级，原有公开资料未作实际归并或发布；真实对象操作仍须逐项确认。验收：292 项回归通过、1 项默认跳过，前端构建与隔离桌面／手机流程通过；见[本批验收](docs/validation/2026-09-15-stewardship.md)与[项目管理总览](FieldToFit-PM.md)。

<a id="v1.3.3"></a>
## v1.3.3 · 手机「更多」导航 · 2026-09-15

<!-- release-tag:unpublished -->

### 更新重点

<!-- release-summary:zh:start -->
- 手机底部新增「更多」，与 For you、For your AI 并列；展开后可进入关于 FieldToFit、社区、数据来源和内容管理。
- 四行导航展示简短说明与当前页面标识，支持点击背景、关闭按钮、再次点击及 Escape 收起；页内目录与更多面板互斥。
- 适配窄屏、横屏、底部安全区域、中英文和深浅色；继续使用现有管理登录。同步 REQ-6-17、项目管理总览与双语 README。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add More beside For you and For your AI in mobile navigation, opening links to About FieldToFit, Community, Sources, and Content management.
- Show descriptions and current-page indicators. Dismiss with the backdrop, close button, repeated tap, or Escape; More and the page contents drawer cannot remain open together.
- Support narrow and landscape layouts, bottom safe areas, both languages and themes while retaining existing admin authentication. Update REQ-6-17, project management, and bilingual READMEs.
<!-- release-summary:en:end -->

对应 REQ-6-17，关联 REQ-6-14。本批源码已同步至开发分支和 main，v1.3.3 已部署到 https://fieldtofit.top；正式站手机导航、管理登录、API 与 MCP 版本复验通过。不涉及数据库迁移、资料发布或权限规则修改。验收结果见[手机导航验收](docs/validation/2026-09-15-mobile-navigation.md)。

<a id="v1.3.2"></a>
## v1.3.2 · 来源阶段统计、问题待办与运行验收 · 2026-09-15

### 更新重点

<!-- release-summary:zh:start -->
- 内容管理新增按来源的当日检查、发现、获取、提交复核及发布统计，分开当前积压、最长等待和历史未记录时间，点击数量可查看对应事项。
- 每日审阅新增自动问题清单：来源失败/待续、缺必要字段、缺材料、待复核和来源变化；可打开对应草稿、重试来源或登记复查日期，延期不算解决。
- 修复 Meta 目录分页混入文章队列与小预算下积压不推进，先处理已存文章再扩页；arXiv 检索失败时尝试官方 cs.AI 摘要补充，保留失败及原分页，不冒充检索恢复。
- 本地日报调整为 07:30 准备、08:00 交付；真实 Codex 客户端已完成线上检索、五段全文读取、带出处回答及隔离故障恢复，连续自然日和周维护仍待实际观察。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add per-source daily checks, discoveries, material coverage, review submissions and publication counts, separately showing current backlog, longest waits and unrecorded historical timestamps with drilldowns.
- Add actionable editorial issues for failed or unfinished sources, missing fields/materials, review queues and changed evidence. Open drafts, retry sources or defer with a review date; deferral never means resolved.
- Separate Meta directory pagination from articles and drain saved articles before expanding further pages, including single-slot runs. When arXiv search fails, try the official cs.AI abstract feed while preserving the failure and search cursor.
- Prepare local briefings at 07:30 and deliver at 08:00. A real Codex client passed live retrieval, five-chunk reading and cited answers, plus isolated failure recovery; natural-day and weekly checks remain pending.
<!-- release-summary:en:end -->

对应 REQ-15-2、REQ-10-1、REQ-2-1/2、REQ-11-4、REQ-9-2/3。新增两张私密表，保留现有数据库和公开内容；阶段动作从启用日起记录，旧动作不倒推。完整连续三日、跨日实际客户端续读、每周维护不由本日测试替代。当前实采、部署与限制见[验收记录](docs/validation/2026-09-15-operations.md)。

<a id="v1.3.1"></a>
## v1.3.1 · Agents API 与 GPT-Live-1 日报补录 · 2026-09-15

### 更新重点

<!-- release-summary:zh:start -->
- 发布经用户确认的两项日报内容：OpenAI Agents API 与 GPT-Live-1；各保留三点解读、官方发布页及开发文档入口。
- 明确两项来源发布日期均为 2026-09-10，本站于 9 月 15 日核对补录；分别关联 Codex、GPT 模型族。
- 近期动态由 11 条增至 13 条，持续关注保持 29 项；For you、For your AI 与 MCP 共用公开修订，官方原文标明仅链接。
- 推荐批次记录用户确认、草稿关联与真实发布结果；同步项目管理总览、中英文 README 和版本记录。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Publish the two owner-approved briefing topics: OpenAI Agents API and GPT-Live-1, each with three editorial points and links to the official announcement and developer guide.
- Preserve the September 10, 2026 source dates and mark September 15 as the review and backfill date; link to the existing Codex and GPT profiles.
- Increase news from 11 to 13 items while retaining 29 ongoing-watch profiles. Web and MCP share the published revision; official originals remain explicitly link-only.
- Record approval, draft linkage and actual publication in the editorial batch; synchronize project management, bilingual READMEs and release history.
<!-- release-summary:en:end -->

对应 REQ-5、REQ-6、REQ-8、REQ-10、REQ-11。沿用已确认的每日提案文案，不新增重复的持续关注对象；没有把官方客户陈述当成本项目实测，也未调整图表数值或原有五条速览。发布与双端读取证据见[本批验收](docs/validation/2026-09-15-v1.3.1.md)。准时日报、连续自然日运行与日常 AI 客户端自主回答仍待验。

<a id="v1.3.0"></a>
## v1.3.0 · 推荐批次、可读材料与官方变化采集 · 2026-09-15

### 更新重点

<!-- release-summary:zh:start -->
- 运行管理新增更新批次：汇总本地推荐与网站选中项，记录继续／稍后／不采用、证据变化、草稿去向及发布记录；无新证据不重复推荐。
- 日报分开记录整理中、正文已准备、交付已核实和失败，保留交付凭据；本地 08:00 安排接入记录流程，准时交付仍须真实观察。
- 新闻与持续关注新增已审核材料清单、许可、缺失原因和正文阅读；MCP 沿用十二项工具，支持固定材料修订续读和有大小限制的资料包。
- 为已确认选题补齐材料：Artemis 与 Agent Skills 的七份开源文件保留固定提交和许可；DeepSeek、Perplexity/Astra 标明仅链接范围。
- 扩展九家公司官方发布入口，保留同网址变化前的材料；采集周期仍为 1 天，失败、待续与真正取得正文分别登记。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add private editorial batches for local recommendations and website selections, with continue/later/decline decisions, evidence changes, draft links and publication records.
- Distinguish preparing, prepared, verified delivery and failure for briefings; preserve delivery receipts and connect the existing 08:00 local routine. On-time delivery still requires observation.
- Add reviewed material manifests, licenses, missing-coverage reasons and source reading to news and watch profiles; retain twelve MCP tools with frozen material revisions and bounded bundles.
- Include seven version-pinned open-source files for the approved Artemis and Agent Skills topics. DeepSeek and Perplexity/Astra retain explicit link-only coverage.
- Extend official discovery to nine additional companies, preserving earlier material when a URL changes. Keep daily checks and distinguish failed, queued and retrieved sources.
<!-- release-summary:en:end -->

用户已确认本次中等版本升级。对应 REQ-1-1、REQ-2-1/5、REQ-4-1/4、REQ-5-6、REQ-8-5、REQ-11-1/3/5。新增私密表使用显式增量迁移；保留已有数据、旧整数修订接口和历史标签。公开全文只来自逐份确认的材料，不自动将采集正文转为公开内容。`content_revision` 用于 D-/CW- 材料，旧资源继续用整数 `revision`；两者可在同一资料包读取。网页新增材料阅读不代表执行过上游工具。

实际测试、逐源结果、发布环境及未通过事项见[本次验收](docs/validation/2026-09-14-v1.3.0.md)。连续自然日、日常 AI 客户端自主回答和全部资料的全文覆盖均不能由本轮接口测试代替。

<a id="v1.2.1"></a>
## v1.2.1 · 日报内容发布与资料补全 · 2026-09-14

### 更新重点

<!-- release-summary:zh:start -->
- 更新 DeepSeek 动态与模型族资料：补充 V4.1 Flash 官方 API 发布日期、调用别名，以及 V4 Pro 继续提供服务的最新说明。
- 新增 Perplexity 使用 GPT-6 Astra 生成端到端测试的官方案例动态，区分客户自述与独立验证。
- 持续关注新增 Google Artemis 和 Addy Osmani Agent Skills，提供用途、使用条件、具体技能与固定提交版本的材料链接。
- 近期动态增至 11 条、持续关注增至 29 项；通过统一后台审核发布，For you、For your AI 与 MCP 读取同一公开修订。同步中英文 README 与晨报交付状态。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Update DeepSeek news and its model profile with the V4.1 Flash API release date, aliases and the current notice retaining V4 Pro service.
- Add OpenAI’s Perplexity/Astra end-to-end testing case, distinguishing customer statements from independent verification.
- Add Google Artemis and Addy Osmani Agent Skills with usage requirements, specific skills and source links pinned to commit revisions.
- Expand to 11 news items and 29 ongoing-watch profiles, published through the shared editorial workflow for For you, For your AI and MCP; synchronize bilingual READMEs and briefing-delivery status.
<!-- release-summary:en:end -->

对应 REQ-5、REQ-6、REQ-8、REQ-10 与 REQ-11。用户确认四项选题后，更新两条已有记录、新增三条记录；保留旧版本、图表和其他已发布资料。公开出处保持 `link_only`：可读取结构化解读及原始材料链接，不冒充已托管全文或完成实机验证。应用案例专题继续 pending。部署检查同步移除旧的“10 条动态”常量，按当前快照数量与 Web/MCP 一致性验证。

9 月 14 日晨报实际收到触发但未及时交付，后经补发、用户确认进入本批发布；已强化现有每日安排的交付检查，不能将补发记为准时运行通过。跨入口批次决定账本与连续定时交付仍待完成。[内容与发布验收](docs/validation/2026-09-14-editorial.md)。

<a id="v1.2.0"></a>
## v1.2.0 · 来源覆盖与每日优先审阅 · 2026-09-14

### 更新重点

<!-- release-summary:zh:start -->
- 新增来源双表：12 个重点公司／团队、实际渠道、接入与检查状态，以及关联的已发布内容；管理端可启停与检查。
- 新增 19 项正式日采集配置，覆盖官方订阅、文章列表、模型卡、仓库发现、社区线索与论文；私密材料保留原文、日期、分页和失败信息。
- 每日审阅新增优先查看、值得关注、待核实分组，展示材料依据与观测信号，支持手动调整和跨日待整理队列；选中不发布。
- 日调度配置改为北京时间 06:30，使用自然日去重与受预算限制的并行检查；现有公开资料和只读 MCP 保持不变。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Add source coverage tables for 12 organizations, showing actual channels, connection and check states, and linked published content; administrators can enable, pause and check sources.
- Add 19 daily source configurations for official feeds, article indexes, model cards, repository discovery, discussions and papers, with private materials, dates, pagination and failure records.
- Add priority, follow-up and verification groups with material-backed reasons, dated attention signals, manual overrides and a cross-day selected queue; selection never publishes.
- Schedule daily checks at 06:30 Beijing time with calendar-day claims and bounded parallel collection; existing public content and read-only MCP remain unchanged.
<!-- release-summary:en:end -->

经用户确认使用 minor 版本 v1.2.0。对应 REQ-1-1、REQ-1-2、REQ-2-1、REQ-2-3、REQ-2-4；兼顾 REQ-2-2 的失败保留。本批不实现 REQ-2-5 跨日提醒账本或 REQ-11 的批次决定记录。

2026-09-14 按用户授权部署 v1.2.0 并完成逐源生产验收：19 项新增来源中 13 项本轮成功、5 项有已取材料及待续项、arXiv 未通过；27 个已发布仓库维护检查全部成功。发布验收修复远程事务时限和连接复用问题，并验证同日去重。剩余真实访问失败及未完成分页见[验收记录](docs/validation/2026-09-14-discovery.md)。完整范围与缺口以[项目管理总览](FieldToFit-PM.md)为准。公开动态、持续关注、图表没有新增或替换内容。连续三个真实日周期尚未通过，已纳入 9 月 15–17 日的本地 08:00 晨报复查；复查不代替服务器调度。

<a id="v1.1.2"></a>
## v1.1.2 · 项目管理总览与每日选题方案 · 2026-09-13

### 更新重点

<!-- release-summary:zh:start -->
- 项目管理统一到根目录 FieldToFit-PM.md，使用 REQ-1 / REQ-1-1 编号，逐项列出开发、验证、已上线和未上线能力。
- 合并旧需求、目标、验收总表及路线图，保留 91 个旧子项和历史编号的映射，当前为 16 项主需求、99 个子项。
- 明确本地主动搜索和网站候选接续两种流程、质量与关注度排序、每日 08:00 提案格式及先与用户对齐的发布边界。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Consolidate project management in root-level FieldToFit-PM.md, using REQ-1 / REQ-1-1 IDs and explicit development, verification and shipped-feature states.
- Merge the old requirements, goals, acceptance overview and roadmap, retaining mappings for 91 previous subrequirements; the current plan has 16 requirements and 99 subrequirements.
- Define proactive local research, selected-candidate handoff, quality and attention ranking, the daily 08:00 proposal format and owner alignment before website changes.
<!-- release-summary:en:end -->

本批交付项目管理文档、引用与校验更新；本机对话安排已单独配置，不属于网站部署功能。网站来源双表、优先级与提醒账本仍未实现。2026-09-14 按用户确认发布此前完成的 v1.1.2，不因推送与部署额外递增版本；公开资料与网站业务不变。见[项目管理总览](FieldToFit-PM.md)及[整理验收](docs/validation/2026-09-13-pm.md)。

<a id="v1.1.1"></a>
## v1.1.1 · 文档统一与双语项目首页 · 2026-09-12

### 更新重点

<!-- release-summary:zh:start -->
- 版本历史统一到 CHANGELOG，合并七份逐版说明；Metis 验收证据归入历史目录，保留日期和适用范围。
- 中英文 README 采用对应结构，补全社区愿景、开发者投稿、参与入口与 MCP 接入方式。
- 版本号和双语更新摘要统一同步；发布检查验证两版 README、最新记录及前后端版本一致。
<!-- release-summary:zh:end -->

### Release highlights

<!-- release-summary:en:start -->
- Consolidate version history in CHANGELOG and merge seven release-note files; archive Metis evidence with its original dates and scope.
- Align Chinese and English READMEs, including the community, developer submissions, contribution channels and MCP access.
- Synchronize version metadata and bilingual highlights, with checks for both READMEs, the latest changelog entry and application versions.
<!-- release-summary:en:end -->

对应 REQ-O-03（发布与维护）及 REQ-C-01（社区介绍）；需求范围和既有功能状态不变。关于页版本区改为指向统一更新记录，避免重复维护易过期的摘要。本版不迁移数据库，不更改公开资料、管理权限或接口。历史标签不移动。

本批源码版本为 v1.1.1；正式站点实际运行版本以 `/api/health` 为准。[本版验证与部署记录](docs/validation/2026-09-12-v1.1.1.md)。后续仅在本文件追加版本记录，GitHub Release 正文从对应段落提取；[发布指南](docs/guides/releasing.md)。

<a id="v1.1.0"></a>
## v1.1.0 · 统一内容管理 · 2026-09-12

- 经用户确认升级 minor：单一内容管理入口，整合每日审阅、内容库、需求反馈、来源与运行（REQ-O-05.01）。
- 候选按发现日期/来源/类型/状态分页；加入待整理只创建或关联私密草稿。逐点解读、版本表、本地 AI 导入导出、冲突保护（.02/.03）。
- 预览两端后明确发布，同源 Web/MCP；可下架、恢复历史到草稿，保留原因和版本（.04）。
- 管理近期动态、五类持续关注、AA/Arena 数值与旗舰名单、开发者投稿；反馈分页、处理与候选登记（.05）。
- 版本文件原样迁入三个共享集合，幂等原子写入，保留标识、真实来源日期和旧资料；私密备份及回退说明（.06）。
- 22 项 REQ / 91 子项；12 项精选 MCP 不变。[验收与部署](docs/validation/2026-09-12-v1.1.0.md)。

<a id="v1.0.5"></a>

首次迁移基线为 10 条动态、27 项持续关注及双来源 190 个图点；管理验收未向生产新增测试材料。数据库发布成为内容权威，旧版本文件保留为基线。回退必须考虑迁移后的发布及下架数据，不能直接恢复只读旧文件的代码。操作、备份和迁移说明见[内容管理指南](docs/guides/management.md)。共享管理员不等于多人实名审计；连续真实日运营、完整原文及真实投稿仍待验。

## v1.0.5 · 社区卡片与投稿说明 · 2026-09-12

- REQ-AB-01：社区邀请改为完整内边距、细边框和主题适配的卡片，修复色块贴边问题。
- REQ-C-01.02：在投稿介绍下明确 GitHub Issue / fieldtofit@163.com 两种方式；可直接打开包含六项模板的 Issue 或邮件草稿，现有表单保留。
- REQ-O-04：说明反馈进入后台，由维护者处理，不自动发邮件或创建 GitHub Issue；记录现有保存/处理流程与后续运营建议。
- 版本同步 v1.0.5；资料数据与接口行为保持既有版本。[验收记录](docs/validation/2026-09-12-v1.0.5.md)。

<a id="v1.0.4"></a>

当时为 21 项 REQ / 85 个子项，12 项精选 MCP。未修改公开资料、数据库结构或反馈接口；自动提醒及回执未实现。构建、1440px/390px 浅深色界面及两项反馈测试通过。见[投稿方式](docs/guides/project-submissions.md)和[反馈流程](docs/guides/feedback.md)。

## v1.0.4 · 社区、开发者投稿与阅读目录 · 2026-09-11

- 阅读目录默认两级、明细单组展开、数量右对齐；手机使用可关闭并定位正文的抽屉（REQ-Y-04）。
- 关于页保留品牌开头，重组使用、收录、维护、社区及版本段落；新增关于页下方的社区导航，移除账户菜单（REQ-AB-01）。
- 新增 REQ-C-01：社区与六项开发者投稿表单，通过 GitHub / fieldtofit@163.com 由用户自行发送；审核后使用既有资料流程发布。
- For you / For your AI / 社区读取同源已审投稿，curated_watch 增加 origin 过滤；当前真实项目为空。需求更新为 21 项 / 85 子项，工具数仍为 12。[验收](docs/validation/2026-09-11-v1.0.4.md)。

<a id="v1.0.3"></a>

不新增账户、论坛或独立投稿数据库；旧账户路由保留兼容。五类 27 主体、10 条动态、190 个图点未修改，没有发送测试投稿。本地 208 项后端测试通过、1 项跳过；桌面/手机和公开 MCP 同源检查通过。首批真实投稿、邮箱实际收信及每周处理记录尚待验证。操作见[投稿维护](docs/guides/project-submissions.md)。无数据库迁移，回退使用相容数据及上一提交。

## v1.0.3 · 各家旗舰模型 · 2026-09-11

- 新增 REQ-Y-05.05：“各家旗舰模型”筛选，位于“全部公司”旁；AA 展示 11 家代表配置，Arena 展示 8 家，精确使用原名与坐标。
- 独立维护 11 家旗舰系列名单、依据与核验日期；对未收录或缺价格的系列明确说明，避免以旧系列替代。选择可以随 URL 分享、刷新恢复及跨来源保留；搜索、数值表、缺项表和放大图同步。
- 运行版本、当前文档和 REQ 同步至 v1.0.3；现有 20 项 REQ / 81 个子 REQ。[验收](docs/validation/2026-09-11-v1.0.3.md)。

<a id="v1.0.2"></a>

每个旗舰系列只展示一个来源配置，缺型号或价格明确说明。原有 190 点、来源日期、价格口径与数据库保持不变；MCP 仍为 12 项工具。

## v1.0.2 · 2026 模型图表与公司配色 · 2026-09-11

- 仅保留 Artificial Analysis 和 Arena；移除 Epoch 页签、当前数据与日检查。两图沿用原有评分与价格口径，Arena 明示 Text Overall 的 Style Control 设置（REQ-Y-05.01/.02）。
- 按 OpenAI、Anthropic、Google、xAI、Meta、Kimi、GLM、Qwen、MIMO、MiniMax、DeepSeek、其他固定配色；模型直接沿用来源名称标在点旁，连线只连接名称；加入公司筛选、名称搜索、固定坐标域、100–200% 放大和来源数值表。
- AA 读取 646 个条目，263 个日期属于 2026 年，其中 107 个可绘制；Arena 读取 400 个条目，96 个确认属于 2026 年，其中 83 个可绘制。169 个缺坐标条目与 182 个 Arena 日期待确认条目保留在折叠清单中；不补造评分、价格或日期（REQ-Y-05.02/.03）。
- 新增离线候选快照生成工具、Arena 日期依据清单和来源页面指纹；每日仍只检查两个榜单可用性，审核与发布独立（REQ-Y-05.04）。
- 应用与当前文档同步 v1.0.2；历史 v1.0.1 说明保留原貌。[验证与部署记录](docs/validation/2026-09-11-v1.0.2.md)。

<a id="v1.0.1"></a>

仅绘制 2026 年且评分与正价格齐全的来源配置，不跨来源混用价格。旧 Epoch 参数回退 AA；坐标区间保留。无数据库迁移或新凭据，当时可按 v1.0.1 提交回退，不能据此跳过后续版本的迁移约束。

## v1.0.1 · 内容、阅读与模型图表 · 2026-09-11

- For you 增加页面导读，近期动态前加入 Artificial Analysis / Arena / Epoch AI 三来源图表切换、数值与出处、真实核验日期、放大和可折叠说明（REQ-Y-05）。首版为 22 个已核对数据点的摘录，不是完整榜单。
- 新闻与持续关注默认展示前两条完整解读，更多观点、版本表和关联材料按需展开；移除页面上的旧概览归档及历史资料库入口。
- For your AI 增加 MCP 接入说明一键复制、服务地址、配置示例与资料下载；测试服务连通不冒充用户客户端已连接。
- 图表来源纳入每日可用性检查，检查结果单独记入运营记录；不自动改写数据快照与日期，数值仍经审核后随版本发布。
- 前后端、关于页和当前文档统一 v1.0.1；明确每次交付提交递增 z，y/x 升级须先获用户确认，规则见[版本规则](docs/guides/releasing.md)。

以下两批改动此前在 v1.0.0 运行，本次统一归入 v1.0.1 的交付说明；原验收文件保留当时版本，不改写历史。新验收见[本版验收](docs/validation/2026-09-11-v1.0.1.md)。

### 持续关注 CW1

- 27 个已确认主体按五类展示；补齐模型版本、工具 / Agent 更新、Skill 关注度与代表技能、Harness 运行机制。
- 同源 curated_watch / HTTP 读取、正文搜索与类型筛选、目录定位、JSON 下载与 AI 交接；原有原文库折叠保留。
- 草稿/撤回/私有字段隔离，来源覆盖与未知项明确；精选 MCP 共 12 项。[验收与部署状态](docs/validation/2026-09-11-continuous-watch.md)。

### 内容与阅读更新

- For you 改为近期动态（速览/发布与更新）和资源档案；完整解读逐点展示，减少重复内容。
- 新增页内目录，桌面固定、手机折叠，支持阅读定位、分享展开及筛选/分页同步（REQ-Y-04）。
- 加入包含 DeepSeek-V4.1-Flash 的 10 条首发动态；新增 curated_news 与同源 API，共 11 项精选 MCP 工具。
- 新闻通过版本化文件审核发布，原文仅链接；旧资源/期次/原文接口保留。验证见[阅读验收](docs/validation/2026-09-11-reading.md)。

### 前次文件整理

- 2026-09-11：整理当前文档、归档 Metis 历史，公开品牌图片收敛为网站实际使用的 5 份。
- 文件整理阶段先记录候选内容；随后根据用户确认合并为近期动态与资源档案，本次交付范围见上文。
- FieldToFit 标签采用 `fieldtofit-vX.Y.Z`；旧 Metis 标签保留。

<a id="v1.0.0"></a>

交付对应：双页导读与默认解读为 REQ-Y-01.01/Y-02.02；目录与深链接为 Y-04；图表、口径与来源为 Y-05.01–.03；每日可用性为 Y-05.04/F-04；MCP 交接为 AI-01/AI-03；版本规则为 O-03。AA/Arena 各 8 点、Epoch 6 点，Epoch 为本站配对绘图；未知日期保留。图表不新增 MCP 工具，不提供第三方完整数据库分发。

本版无数据库迁移或新增运行依赖；每日检查只执行无凭据公开 GET，限制响应体与超时，不跟随跳转，结果进入工作流运行表。当时可回退前一部署，内容快照留在版本控制；这不替代 v1.1.0 迁库之后的回退要求。

## v1.0.0 · FieldToFit · 2026-09-10

- 项目品牌更名为 **FieldToFit**，视觉表达为 **FIELD → FIT**；以人与 AI 共享的动态 AI 地图说明项目立意。
- 接入提供的深浅色 Logo、浏览器图标、触屏图标和分享图；关于页先展示 Field / To / Fit，再保留双端使用方式、来源与维护说明。
- 统一网页、MCP 身份、README、开发与部署文档中的项目名称；前后端运行版本均为 1.0.0。
- 兼容读取旧环境变量、浏览器收藏和 SQLite 数据；旧协议标识与历史证据保留用于升级兼容。
- fieldtofit.top 已完成 DNS 与生产绑定；品牌、健康、27 项资料及 10 项 MCP 工具通过公网实测。公开列表和资料包采用请求内批量读取，后续请求重新检查撤回，修复远程写锁超时与逐条查询延迟。
- 首批内容已扩展为 27 项、62 份材料；本地整理稿导出/导入、引文预览与审核发布已实现。公网部署及连续日运行仍单独验收。

这是品牌版本的新起点；以下旧版本编号保留历史顺序，不代表从 v1.1 降级数据。

升级兼容：新配置使用 `FIELDTOFIT_*`，继续接受旧 `METIS_*`；新安装默认 `fieldtofit.db`，已有 `metis.db` 继续读取。浏览器将旧收藏和设置复制到新前缀而不删除原值。旧列名、协议 schema、不可变原文及历史验证保留。首批 62 份材料合计 501,355 字符；完整性和公开读取见[品牌验收](docs/validation/2026-09-10-fieldtofit-brand.md)。品牌版本重新起算不代表迁移或降级数据库。

## 附录：Metis 历史更新记录

以下保留当时日期、版本和名称，仅用于追溯。早期 beta 编号不代表 FieldToFit 当前版本；历史 Unreleased 阶段已结束，不继续作为当前待发布清单。旧 `v1.0.0` 标签指向 Metis 2026-08-30，不能用来下载当前 FieldToFit。

## Metis 转型开发记录 · 2026-09-08～10

### 公开修订历史与网页补验 · 2026-09-10

- 详情和 AI 页面增加截至所选修订的公开历史，展示首次发布、修订字段、待复核和撤回；可打开旧修订，管理员审核备注不公开（REQ-Y-03.01、AI-02.03）。
- 新增 `curated_history` 和对象历史接口，固定快照分页；JSON/Markdown 原文包包含历史，超过 20 条给出继续读取参数，当前共 19 项 MCP 工具（REQ-AI-03.01）。
- 修复从筛选列表进入详情或旧修订后丢失筛选条件的问题；补验来源、UTC 日期区间、清除、刷新恢复、AI 页面选对象及 390px 手机布局（REQ-Y-02.03/.04、Y-03.01、AI-01.03）。
- 完整测试 154 项通过、1 项跳过，官方 SDK HTTP/stdio 及真实修订 6/3 对应历史验证通过。没有新增数据表、生产部署或正式版本标签。

证据：[公开历史与网页补验](docs/validation/2026-09-10-platform-history.md)。逐材料检查、有依据的对象关系、真实日运营和用户验收仍待完成。

### 精选来源检查与日期筛选 · 2026-09-10

- 精选索引支持采集来源 ID、UTC 精选发布日期首尾筛选，筛选条件绑定稳定游标；旧无筛选游标保留兼容（REQ-Y-02.03、AI-01.03）。
- 当前精选来源提供最后尝试、最后成功、失败/部分成功/停用/逾期/未登记状态；不把记录整理时间或采集源运行冒充逐份文档复核，不公开源配置和私有错误（REQ-F-04.01/.03、AI-04.03）。
- 新发布保存来源身份；历史发布缺失字段时从对应历史记录读取，不跟随当前来源改动。原文包携带同一来源检查说明。
- 新增 `curated_sources`，共 18 项 MCP 工具。17 项新测试通过，完整测试 148 项通过、1 项跳过；官方 SDK 双传输通过。页面已接通，完整筛选交互因工具额度拦截尚待补验。

证据：[来源与筛选验收](docs/validation/2026-09-10-platform-sources.md)。不新增表，不改生产库或自动发布旧资料。应用版本仍为 beta.2，尚未正式发布。

### 多对象含原文资料包 · 2026-09-10

- For you 可手选最多 10 个对象，跨搜索/分页保留所选发布修订；详情与 For your AI 可预览、下载 JSON/Markdown 原文包（REQ-Y-03.03、AI-01.04）。
- 新增 `curated_bundle` 与 HTTP POST `/api/v1/platform/bundle`；把档案、实际所存正文、来源、许可证、未知项和缺口一起交接。默认 20 万、最大 50 万正文字符，超限保留准确续读参数（REQ-AI-02.03）。
- 撤回/缺失对象不静默丢弃，历史修订不自动替换；同一事务读取，逐份核对哈希，外部正文保持字面引用数据（REQ-AI-02.02～.04）。
- MCP 现为 17 项；官方 SDK HTTP/stdio 的完整包、限长续读和 Markdown 检查通过。本轮不新增数据表、不改生产库或自动精选旧记录。

证据与边界见[原文包验收](docs/validation/2026-09-10-platform-bundles.md)。关系/历史材料、真实日常 AI 客户端与正式运营仍待验；应用版本未递增。

### 概览期次与可靠续读 · 2026-09-09

- For you 增加人工审核的独立期次、固定修订直达与往期归档；草稿修改不覆盖公开版本，来源变化/不可用逐项提示（REQ-Y-01.02～.04、F-03.04）。
- 精选索引与归档使用固定快照，新增内容留到下一批，撤回位置脱敏保留；游标绑定查询、页大小并设 7 天期限（REQ-AI-01.03、AI-04.02）。
- 提供精选新增、修订、待复核、撤回事件及跨窗口检查点；源下架和归并进入变化记录，私有草稿及审核备注不公开（REQ-AI-04、O-01）。
- 新增 `curated_changes`、`curated_editions`、`curated_edition`，共 16 项 MCP 工具；后台增加概览草稿、原句核查、排序、并发发布及撤回（REQ-AI-03、O-01）。
- 增加三个增量表，保留已有数据；新版盘点脚本覆盖平台六张表。生产部署、连续日运营及真实用户验收仍未完成。

证据与实际边界见[期次及增量检查](docs/validation/2026-09-09-platform-updates.md)。应用版本暂不递增，仍为本地 Unreleased 工作。


### 精选平台基础与三页 · 2026-09-09

- 新增 For you、For your AI、About；主导航收敛为两项，旧入口兼容跳转（REQ-Y-01～Y-03、AI-01、AB-01、X-01.01）。
- 增加精选角色/别名/关注依据、来源引文门槛、材料清单和固定发布修订；审核与发布有并发校验和事务保护，资料变化进入复核（REQ-F-01～F-03、F-05、O-01）。
- 增加 4 项只读 curated MCP 工具和同源 HTTP 接口；原文按修订续读，中性清单可复制/下载，旧 9 项工具保留（REQ-AI-01～AI-03、X-01.03）。
- 增量三张表、只读 SQLite 盘点/一致备份；检查器覆盖 18/72 新编号及 42 历史锚点（REQ-X-01、O-03）。
- 真实 Deep Agents 官方材料仅用于隔离预览，不自动发布存量。独立概览期次、精选变化流、更多资料及正式运行验收仍待完成。

验证与升级边界见[平台检查](docs/validation/2026-09-09-platform-foundation.md)及[使用指南](docs/guides/platform.md)。应用版本未递增，未部署生产。

### 文档与产品规划 · P1 · 2026-09-08

- 重新明确平台立意：给人提供结构化精选内容，给个人 AI 提供详细、有来源的材料；网站代做比较、场景和任务方案退出新主线。
- 写明 For you、For your AI 与辅助“关于 Metis”页面方案、拟用文案及共用资料契约（REQ-Y-01～Y-03、AI-01～AI-04、AB-01）。
- 将现行需求展开为 18 个 REQ / 72 个子 REQ，逐项记录用途、方案、验收、依赖及状态；保留旧 42 项映射和调整前快照（REQ-X-01.04）。
- 同步中英文 README、导航、路线图、运营和版本维护说明；验收改为精选质量、人读理解、AI 取材及持续维护。
- 案例继续 pending，账户待开放，自动检查保持每 1 天。旧数量目标取消。

**此条仅记录 2026-09-08 的文档阶段：当时未修改功能代码或应用版本。** 后续实现见上方 2026-09-09 条目。 后续开发见 [ROADMAP](FieldToFit-PM.md#项目管理规则与下一步)。

---

## [v1.1.0-beta.2] — 2026-09-08 · 开发候选，尚未发布

- 收录作者仓库中的 Skill 和选定 Agent 框架，保存提交版本、原始材料和附属文件入口；不自动运行仓库代码。
- 网页、API、MCP 增加独立能力筛选；资源类型和能力条件随任务资料包与导出保留。
- 管理端增加审核事项、状态筛选与分页，展示重复候选，由维护者选择主记录并填写依据后归并。
- 记录处理批次和完整日流程，展示积压、等待天数与延迟样本；有限批次不把未完成队列报为全部成功。
- 归并、撤销、冲突解决使用事务，远程批量写入失败关闭流并回滚，不自动重放不确定的提交。
- 阅读导出包含提纲、顺序、条件比较、实验事实状态、原文入口和 BibTeX；无模型时保留基础整理。
- 公开账户和产品主案例继续暂缓。真实日周期、生产 Turso / 容器、在线模型与真实用户效果仍待验收。

详细范围、真实采集和检查结果：[本版说明](docs/archive/metis/releases/v1.1.0-beta.2.md)。

## [v1.1.0-beta.1] — 2026-09-07 · 开发候选，尚未发布

本版将 Metis 从旧工具发现/策展流程扩展为有来源的 AI 知识工作台，并整理代码、文档与版本展示。版本号对应当前源码候选，不代表已创建公开 Release 或完成生产验收。

### Added

- 信息、论文、应用资源档案，共用事实、证据、版本、关系和历史（D-05～D-08、I-01、A-01）。
- 每日知识库流程、原文分段、双语整理与简报、任务条件和材料、研究引用、本地关注以及 9 项只读 MCP 工具（AI-01～AI-05、M-01）。
- 当前目标、唯一的 42 项 REQ 状态表、使用指南、架构说明、验证索引、ROADMAP 和逐版说明模板。
- 仓库检查脚本，核对前后端版本、文档链接、相对导入与 REQ ID；纳入 CI。

### Changed

- README 改为中文首页与独立英文版，展示当前真实页面和明确的开发状态。
- 旧策展的 9 个文件移入 frontend/src/legacy；10 个未引用的旧页面及组件移除；/admin/curation 与旧路由兼容保留。
- 7 个脚本按安装、运行、历史维护分类，原路径保留兼容包装；后端依赖入口统一引用根清单。
- 旧设计、阶段计划和交付快照归档；现行状态集中到 docs/product/requirements.md。
- 前后端源码版本同步为 1.1.0-beta.1，健康检查读取统一后端版本。
- 隔离启动显式禁用 dotenv 时，兼容启动脚本也不再载入实际 .env。

### Known limitations

- **A-05 / AI-03 / V-01 主案例 pending**。旧 PDF 样例作为技术回归保留，不再作为产品价值案例；本版没有开发替代案例。
- 公开注册、登录和同步保持关闭（H-03）。资料建设、研究/学习流程、部分管理功能及任务条件订阅仍不完整。
- 容器、生产 Turso、连续日周期、真实在线模型服务切换和用户效果待验收；远程多步事务与完整运行隔离仍有缺口。

详细重点、升级影响与验证：[本版说明](docs/archive/metis/releases/v1.1.0-beta.1.md)。

---

## [v1.0.0] — 2026-08-30

Metis 首个正式开源版本。此版本将完整的数据发现、AI 增强、人工策展、
双语展示和 Newsletter 工作流作为稳定基线发布。

### Added
- 使用 MIT License 正式开源，并发布首个稳定版本
- 新增中英文 README、项目截图、Quick Start、部署、安全和贡献指南
- 新增 GitHub Actions CI、Dependabot 和 GitHub 密钥扫描保护
- 支持 GPT、Claude、MiniMax、GLM、DeepSeek 等 AI 模型的扩展方向；
  当前参考实现默认使用 MiniMax

### Security
- 管理、通讯、翻译、生成和监控接口现在统一要求管理员鉴权
- 未配置 `CRON_SECRET` 时定时任务接口默认拒绝访问
- 移除临时数据库和 MiniMax 诊断接口
- 通讯 HTML 对不可信字段进行转义
- Community 页面明确提示昵称、留言内容和日期会公开展示
- 清理公开文档中的本机绝对路径和旧 GitHub 仓库链接
- 移除存在供应链安全公告的 `deep-translator`；翻译改为显式配置的
  LibreTranslate 兼容端点，默认不外发文本

### Changed
- 启动脚本改为仓库相对路径，不再包含本机绝对路径
- 启动脚本恢复可执行权限，Quick Start 已在干净环境完成安装和启动验证
- Flask 后端统一使用 Gunicorn，并更新部署说明
- README 新增项目截图和完整中文版
- 新增 CI、贡献指南、安全报告流程和隔离的集成测试

---

## [v0.4.0] — 2026-04-13

### Added

| 功能 | 说明 |
|------|------|
| RSS 新闻爬虫 | 新增第 4 个数据源 `RSSNewsScraper`，抓取 8 个 AI 新闻 RSS 源（The Verge AI / TechCrunch AI / Ars Technica / MIT Technology Review / VentureBeat AI / Wired AI / OpenAI Blog / Google AI Blog），仅保留最近 48 小时文章，httpx + feedparser 解析 |
| AI 每日新闻 | `generate_daily_news()` 从当日 AI 相关条目中筛选最多 80 条，调用 MiniMax 生成结构化日报：3-5 条 headlines（含标签：模型发布/融资/开源/产品/政策/研究/工具）、3-6 条 quick_bites、编辑视角分析，中英双语 |
| DailyNews 前端页面 | `/daily-news` 路由，含 12 月年历概览（可点击已发布日期）、日期导航（跳转到相邻已发布期）、带彩色标签的 headlines、Quick Bites、Editor's Take 渐变卡片 |
| 暗色/亮色主题 | CSS 变量驱动的全局主题系统，`theme.ts` 管理状态，localStorage 持久化偏好，所有页面和组件适配 |
| Cron 任务拆分 | 原单一 `/api/cron` 拆分为 4 个独立 Vercel Serverless Function：`cron_scrape`（600s）、`cron_daily_news`（300s）、`cron_classify`（600s）、`cron_digest`（300s），各自独立调度互不阻塞 |
| Cron 执行日志 | 新增 `cron_logs` 表，记录每次定时任务的 run_date、task_name、status、各步骤详情（JSON）、耗时、错误信息；`GET /api/cron-logs` 端点支持按 task 过滤查询 |
| 每日新闻二次生成 | 每日 06:00 UTC 再次触发 `/api/cron/daily-news`，用更多后续素材补充日报内容 |
| `feedparser` 依赖 | `requirements.txt` 新增 `feedparser>=6.0.0` 用于 RSS 解析 |

### Changed

| 变更项 | 变更内容 |
|--------|----------|
| Cron 调度时间 | 调整为北京时间白天执行：爬虫 08:00 → 日报 08:30 → 分类 09:00 → 摘要 09:30 → 日报补充 14:00 |
| 分类流水线优先级 | `task_classify()` 重排优先级：先跑 discovery_category + short_summary（依赖 MiniMax），再跑 content_type/domain（本地规则）+ 翻译 |
| MiniMax API 超时 | 从 300s 降为 120s，减少长时间挂起风险 |
| 发现模块布局 | 本周发现从 3 列网格改为全宽堆叠布局 |
| week_tools 查询 | 修复 N+1 查询，改为单次查询返回 `discovery_category` + `short_summary` 字段 |

### Fixed

| 问题 | 修复方式 |
|------|----------|
| MiniMax API 错误静默吞没 | 错误信息现在正确传播到 `cron_logs`，便于排查 |
| 分类空转死循环 | 无新内容可处理时 `task_classify()` 提前 break，不再空耗 550s 时间预算 |
| Turso 浮点参数编码 | 修复 `duration_seconds` REAL 类型参数在 Turso 上的编码问题 |
| MiniMax 400 错误 | 修复批量分类时 prompt 过长导致的请求拒绝 |
| 爬虫跳过逻辑 | 修复已存在内容的 source 合并逻辑 |

---

## [v0.3.0] — 2026-04-05

### Added

| 功能 | 说明 |
|------|------|
| 三模块分区 | 本周发现按 `discovery_category` 拆分为三区：📰 AI 动态（`news`）/ 🔧 AI 工具（`ai_tool`）/ 🌐 其他（`other`） |
| AI 智能摘要 | MiniMax 为每条内容生成 `short_summary`（英文 ≤60 字符）和 `short_summary_zh`（中文 ≤20 字符），格式「名称 — 一句话功能描述」，批量处理每批 20 条 |
| 自动分类触发 | 爬虫发现新内容后自动调用 MiniMax 完成 discovery_category 分类（50 条/批）和摘要生成 |
| `discovery_category` 列 | `tools` 表新增字段，由 MiniMax 分类，取值 news / ai_tool / other |
| `short_summary` / `short_summary_zh` 列 | `tools` 表新增字段，AI 生成的一句话摘要 |

### Changed

| 变更项 | 变更内容 |
|--------|----------|
| AI 推荐运行方式 | 从手动触发改为每日自动运行，爬虫完成后自动生成 |

---

## [v0.2.0] — 2026-03

### Added

| 功能 | 说明 |
|------|------|
| 社区页 | `/community` 路由，用户留言入口，支持可选昵称，数据存入 `user_messages` 表 |
| 本周发现 | `GET /api/discover/week` 返回最近 7 天内容，按热度指标降序排列 |
| Daily Digest | MiniMax 每日从发现中选出 3 个工具推荐 + 2 条热点新闻，附中英文一句话摘要，结果缓存在 `daily_digest` 表 |
| AI 推荐 TOP 5 | MiniMax 分析当日最多 50 条内容，选出 TOP 5 并输出中英文推荐理由（2-3 句）、适用场景（2-3 个）、评分 1-10，结果存入 `ai_recommendations` 表 |
| Carousel 组件 | 优选榜和 AI 推荐支持平滑滚动 + 方向箭头导航 |
| AI 推荐速览 | 推荐列表上方展示「名称 — 一行理由」快速预览条 |

---

## [v0.1.0] — 2026-02 ~ 2026-03

### Added

| 功能 | 说明 |
|------|------|
| GitHub Trending 爬虫 | 解析 `github.com/trending/{lang}` 页面（Python / TypeScript / JavaScript / Rust / Go / 全部），httpx + 正则提取，GitHub REST API 获取精确 star 数 |
| Hacker News 爬虫 | Firebase API 抓取 `showstories` + `topstories`，每端点前 50 条，过滤 `points < 10`，Show HN 自动清理标题前缀 |
| Product Hunt 爬虫 | GraphQL API 按投票数取前 30 个产品，Bearer Token 认证 |
| URL 去重 | 两级 `dedup_key` 策略：GitHub URL → `github:{owner}/{repo}`，其他 → `url:{normalized}`（去 query/fragment/www/尾部斜杠） |
| 规则分类器 | 零 API 开销，正则关键词匹配评分：`content_type`（tool/library/model/api/article/other）× `domain`（ai/web/devops/data/security/design/general） |
| 中英翻译 | `deep-translator` 调用 Google Translate，标题+描述 → 中文；Take → 英文反向翻译 |
| Discover 页 | `/discover` 四板块：优选榜（`is_featured`）、Metis 推荐（`is_metis_pick`）、AI 推荐（`ai_recommendations`）、今日发现 |
| Admin 后台 | 密码保护，工具审核（approve/skip/defer/archive/unapprove）、设置 featured/fieldtofit-pick、编辑 Take、合并重复项，操作记录到 `curation_log` 表 |
| Newsletter 发送 | `issues` 表管理期刊（draft → sent），HTML 模板 + Buttondown API 分发，防重复发送 |
| Landing page | `/` 品牌主页，介绍 Metis 定位 |
| 中英文切换 | 前端 i18n，localStorage 持久化语言偏好 |
| 爬虫健康监控 | `scrape_runs` 表记录每次运行的 source、status、found/new/deduped 计数、耗时 |
| 部署架构 | Vercel（前端 + Serverless Functions）+ SQLite/Turso + Cloudflare Tunnel（Mac mini）+ MiniMax + Buttondown + Google Translate |
