# FieldToFit 目录与兼容清单

当前功能与历史材料分开管理。以下目录仍有运行、发布或兼容用途。

| 路径 | 用途与处理 |
| --- | --- |
| `frontend/` | 公开阅读与 AI 资料交接、社区、内容管理、兼容路由和构建资源 |
| `backend/knowledge/platform*` | 现行精选、原文、来源、期次、维护与资料包 |
| `api/` | Vercel 兼容入口及定时路由，实际运行环境见[部署指南](../guides/deployment.md) |
| `content/` | 既有导入名单与整理稿；新首发建议在文档中，未写入这些数据文件 |
| `FieldToFit-PM.md` | 唯一项目管理总览：范围、编号、方案、开发、验证、网站状态与下一步 |
| `docs/product/` | 页面、资料契约、具体内容及图表设计；不再维护独立 REQ/目标/验收状态表 |
| `CHANGELOG.md` | 唯一更新历史，逐版说明已合并；Metis 更新位于末尾附录 |
| `docs/guides/releasing.md` | 唯一发布指南；版本同步工具与双语 README 规则 |
| `docs/archive/metis/` | Metis 旧版本、规划、设计与截图 |
| `docs/validation/` | 真实证据，索引区分现版与历史 |
| `examples/`、`tests/` | 技术样例与回归，旧案例不作为新产品成果 |
| `data/`、根目录旧数据库、`output/` | 数据与私有备份；不因名称旧就移走或删除 |
| `.env`、`.vercel/` | 本地凭据与部署关联，保留且不提交 |
| `.venv/`、`node_modules/`、构建及缓存 | 本地运行所需或可重建产物，保持忽略，不重新提交 |

## 仍在使用的旧模块

- `frontend/src/legacy/`：旧页面兼容组件；`/admin/curation` 已跳转统一内容管理，按实际引用保留组件。
- `TaskWorkbench`、`KnowledgeReading`、旧资源与比较页面：App 的兼容路由仍有引用，不以退出主线等同死代码。
- `/api/mcp` 保留兼容工具，`/api/mcp/curated` 仅公开精选工具，`/api/mcp/codex` 服务独立专题。工具名、参数与注解见 [mcp_contract.py](../../backend/knowledge/mcp_contract.py)，运行实例可用 `tools/list` 核对。
- `scripts/start-backend.sh`、`scrape.sh` 等包装：转交 runtime 或 maintenance 实现，仍供已有启动方式使用。
- `backend/requirements.txt`：仅引用根依赖清单，属于兼容入口。
- 旧环境变量、`metis.db` 回退、数据库列及历史 schema：升级兼容；不能机械改名导致空库或客户端失效。

v1.1.0 新增六张内容管理表并原样迁入三个公开集合；保留旧数据库、定时配置、管理员凭证与兼容 API，没有批量删除 Python/前端代码。资料保留是否必要需由调用链和运行证据决定，不能只搜索旧名称。
