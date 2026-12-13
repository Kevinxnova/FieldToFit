# 12 月 13 日模型能力与价格核验

正式站基线为 v1.22.15，图表修订 workspace-23be8659d75579e0。中英文公开数据与上次发布的预览逐字段相同。生产库 89 张表已恢复到隔离目录并通过完整性检查。隔离副本预演修订为 workspace-395cea495b0b1b7d。

[Artificial Analysis 全榜](https://artificialanalysis.ai/leaderboards/models?status=all)维持 v5.0.2。800 个配置中，417 个归入 2026 年，161 个可绘，256 个缺项。新收录的 Nex N3-Flash-Preview (max) 和 Beam 2.0 (Pre-RL Checkpoint) 均采用 AA 的 12 月 11 日记录日期，分别为 30.32 和 31.42 分，缺任务成本。[上海创智学院](https://nex.sii.edu.cn/)于 12 月 12 日公告 Nex N3。[Beam 2.0 评测](https://artificialanalysis.ai/articles/beam-2-0-pre-rl-checkpoint)对应强化学习前的检查点。

按 UUID 核对后保留 Nex-N2-Pro 的站内 ID 和原日期，更新来源机构。GPT-6.2 Astra 五个配置的旧版本标记仅代表 AA 的分类。已有坐标、11 家旗舰均不变。Arena 完整榜单返回 403，保留 10 月 26 日核验、投票截至 10 月 22 日的 99 个点。

自 v1.22.0 以来的内容、资源及编辑发布优化未改变主要阅读流程、架构与接口。本批按兼容补丁处理。私有证据位于 `output/operations/models-2026-12-13-review/`。

## 部署和验证

模型图表、内容工作区与任务流程共 86 项回归测试通过。前端构建、图表交互测试和仓库一致性检查通过。生产后台中英文预览与隔离副本、仓库快照一致。

北京时间 12 月 13 日 17:19:47，香港 ECS 从 v1.22.15 切换至 v1.22.16。包摘要及六项文件基线核对通过，保留上一版以供回滚。应用与 Caddy 均正常运行，正式域名健康检查返回 v1.22.16。

图表已发表，正式域名中英文接口与审核预览逐字段相符，均为 workspace-395cea495b0b1b7d。三个 MCP 入口返回 1.22.16。[中文页面](https://fieldtofit.top/for-you/models)和[英文页面](https://fieldtofit.top/en/for-you/models)均返回 HTTP 200。浏览器实测中文 1440px、英文 390px 下均有 256 条缺项，两条新增评测的评分、空价格与缺项原因正确，Nex-N2-Pro 来源机构已更新。GPT-6.2 Astra 五个配置均可查到旧版本标记。GPT-6.3 Astra 搜索、11 家旗舰筛选以及 AA 161 点和 Arena 99 点的 ID 对比均通过。回执见本批私有目录 final-verification.json、public-pages.json 和 browser-results.json。
