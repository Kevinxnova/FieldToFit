# 本地开发与浏览

首页为 `/for-you`，AI 页为 `/for-your-ai`，辅助介绍为 `/about`。使用前端开发服务，或由 Flask 提供构建后的静态资源。精选样本与迁移见[平台指南](platform.md)。

环境：Python 3.12/3.13、Node.js 20+。默认使用本地 SQLite；浏览已有资料、基础检索和 MCP 读取不需要生成模型凭证。

## 安装

从 main 取得当前源码；已有项目请先保存自己的改动。旧 v1.0.0 标签属于 Metis，新品牌标签采用 fieldtofit-vX.Y.Z。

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

已有 `.env` 时保留原配置。按需填写不同的管理员密码和定时任务密钥；保持 `FIELDTOFIT_PUBLIC_ACCOUNTS=0`。本地试用无需填写 Turso 或模型密钥。

## 启动

第一个终端，在仓库根目录：

```bash
./scripts/start-backend.sh
```

第二个终端：

```bash
cd frontend
npm run dev
```

打开 [本地工作台](http://localhost:5173/for-you)。后台为 `/admin`，旧策展兼容入口为 `/admin/curation`；公开账户没有登录表单。

```bash
curl http://127.0.0.1:8000/api/health
```

检查 `status` 为 `ok` 并核对 `version` 与 [当前源码版本](../../backend/__init__.py) 一致。

## 第一次没有资料

新数据库为空是正常状态。可以显式导入仓库中的六条短引用和 GPT 整理样本：

```bash
source .venv/bin/activate
python -m examples.editorial.load
```

这是样本导入，不是全量真实运营数据。旧 PDF 技术样例不作为产品价值案例；主案例仍 pending。要采集真实来源，见 [内容维护](content.md)。

## 隔离验收，保留自己的数据

在新的终端设置以下变量，再启动后端或导入样本：

```bash
export PYTHON_DOTENV_DISABLED=1
export TURSO_DATABASE_URL=''
export TURSO_AUTH_TOKEN=''
export MINIMAX_API_KEY=''
export FIELDTOFIT_MODEL_API_KEY=''
export FIELDTOFIT_DATA_DIR="$(mktemp -d /tmp/fieldtofit-preview.XXXXXX)"
```

本版启动兼容脚本会遵守 `PYTHON_DOTENV_DISABLED=1`，不会重新载入仓库 `.env`。如需管理验收，另外在这个终端设置临时 `ADMIN_PASSWORD`。不要把验收数据目录与自己的运行目录混用。

## 检查

首次检出或前端变更后，先在当前工作目录构建前端。页面测试使用构建生成的 HTML，缺少入口时会返回 503。GitHub 的两个任务有独立的工作目录，后端测试也需要构建入口。

```bash
source .venv/bin/activate
cd frontend
npm ci
npm run test:behavior
npm run build
cd ..
test -s frontend/dist/index.html && cmp frontend/dist/index.html backend/seo/client.html
PYTHON_DOTENV_DISABLED=1 TURSO_DATABASE_URL='' TURSO_AUTH_TOKEN='' pytest
python scripts/maintenance/check_repository.py
```

真实 Turso / MiniMax 集成检查默认跳过，需要单独配置受控环境并显式启用。MCP 和技术运行脚本见 [examples 导航](../../examples/README.md)。

### 阅读工作台浏览器回归

生产构建完成后，在仓库根目录运行 `python -B tests/browser/reading-workspace-server.py`。该服务绑定本机 18169 端口，使用临时 SQLite 和两条相互关联的测试研究。结束后用 Ctrl+C 关闭服务。

在另一个终端运行以下命令。需要本机已有 Playwright 和 Chromium。非默认安装可用 `PLAYWRIGHT_MODULE` 指定 Playwright 的模块路径，用 `READING_CHROMIUM` 指定浏览器可执行文件。设置 `READING_OUTPUT` 为已有目录可保存工作台截图。

```bash
node tests/browser/reading-workspace.cjs
node tests/browser/reading-motion.cjs
node tests/browser/editorial-workspace.cjs
```

第一组从双语页面复制研究读取参数，并在本地 MCP 核对分段和哈希。第二组使用模拟响应检查手机导航、焦点、动效与异常恢复。第三组使用临时站中的合成研究，覆盖编辑关联、预览失效、审核、发布、下载回执与权限失效。三组都不需要连接正式站。


### 首页首次打开与复访

生产构建会按 Vite 清单去重统计中文入口 JS、CSS 及内联代码。gzip 合计超过 200,000 字节时构建失败。完整英文词库按需加载，单独记录体积。首页基准需要在仓库根目录运行，先按上节配置浏览器，再用一个终端启动隔离样刊站。

```bash
PYTHON_DOTENV_DISABLED=1 TURSO_DATABASE_URL='' TURSO_AUTH_TOKEN='' python -B tests/browser/daily-preview_server.py
```

另开终端进行测量。脚本只访问本机 18065 端口或本地构建。需要留存结果时，将 `READING_OUTPUT` 指向已建好的临时目录。

```bash
node tests/browser/home-performance.cjs
HOME_ACTION_RUNS=10 node tests/browser/home-first-read.cjs
node tests/browser/language-chunks.cjs
python tests/reading_benchmark.py . /for-you
python tests/reading_benchmark.py . /en/for-you
```

首个脚本默认中英文、两种视口、首访与复访各 10 次，数组依次为中位数、P75 和最大值。复访保留 HTTP 缓存，不能用会禁用缓存的请求拦截替代。对旧版测试站加 `--baseline` 仅采样。第二个脚本单独验证实际操作、首屏内容在延迟加载期间的位置、无脚本链接、动效和模拟弱网，第三个脚本拦截英文词库请求验证失败恢复。隔离样刊站使用临时 SQLite，默认响应未压缩，不能据此推算正式站耗时。结束后用 Ctrl+C 停止测试站。

### 内容质量与双语直达性能

```sh
python -m pytest -q tests/test_briefing_handoff.py tests/test_editorial_quality.py tests/test_publication_readback.py
python tests/reading_benchmark.py . /for-your-ai
python tests/reading_benchmark.py . /en/for-your-ai
```

质量样例基于仓库内已审内容与合成异常，按案例追溯来源、双语事实及发布范围。基准脚本使用临时 SQLite，记录一次首读、五次重复读取、查询数、连接数和无脚本主体哈希。对比不同版本时将第一个参数换成对应源码目录。使用相同数据、解释器和页面地址，分别启动新进程。结果只反映本机渲染路径。
