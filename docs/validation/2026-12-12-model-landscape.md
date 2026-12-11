# 12 月 12 日模型能力与价格核验

正式站基线为 v1.22.13，图表修订 workspace-06bbd2e04d11fdc9。生产库 89 张表已在隔离目录恢复并通过完整性检查。中英文候选预演通过，图表修订为 workspace-23be8659d75579e0。

[Artificial Analysis](https://artificialanalysis.ai/leaderboards/models?status=all) v5.0.2 全榜 798 项，2026 年 415 项，161 项可绘，254 项缺评分或正任务成本。新增 21 个配置，18 个可绘，更新 30 个既有配置的评测成本。GPT-6.3 Astra Max 为 OpenAI 代表配置。每任务成本与[厂商 API 费率](https://developers.openai.com/api/docs/models/gpt-6.3-astra)分别核对。Arena 完整表格返回 HTTP 403，保留 10 月 26 日审核、投票截至 10 月 22 日的 99 个点。

本地私有证据位于 `output/operations/models-2026-12-12-review/`。

## 正式站验收

北京时间 12 月 12 日 04:27，香港 ECS 已从 v1.22.13 切换至 v1.22.14。六个文件与基线匹配，发布包摘要核对通过，上一应用版本已保留。前端构建及图表交互测试通过。生产后台已发表 workspace-23be8659d75579e0，中英文公开接口与审核预览逐字段一致。健康接口与三个 MCP 入口均确认 v1.22.14。

[中文图表](https://fieldtofit.top/for-you/models)和[英文图表](https://fieldtofit.top/en/for-you/models)均返回 HTTP 200。浏览器实测中文桌面 1440px 和英文手机宽度 390px，AA 161 个点和 Arena 99 个点的 ID 与预演逐一一致。搜索 GPT-6.3 Astra 显示 6 个配置，旗舰筛选显示 11 个代表配置，包含 OpenAI Max。核验回执见私有目录内的 final-verification.json、browser-results.json 和 public-pages.json。

本批模型图表、内容工作区、审核维护及任务流程的 107 项回归测试全部通过。仓库一致性检查零错误。
