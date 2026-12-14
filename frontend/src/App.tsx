import { ReadingSession } from './components/workspace/ReadingSession';
import { readingSectionNames, readingSections } from './components/workspace/readingSections';
import { ForYou } from './pages/ForYou';
import { PageMetadata, searchPages } from './search';
import { SiteVisits, VisitConfigProvider } from "./components/workspace/SiteVisits";
import { MobileNavigation } from "./components/workspace/MobileNavigation";
import { OpenSourceLink } from "./components/workspace/OpenSourceLink";
import { lazy, Suspense } from "react";
import {
  BrowserRouter,
  Link,
  Navigate,
  NavLink,
  Route,
  Routes,
  useLocation,
} from "@fieldtofit/locale/router";
import {
  Icon,
  WorkspaceProvider,
  useWorkspace,
} from "./components/workspace/UI";
import "./workspace.css";

const ForYouSection = lazy(() => import("./pages/ForYouSection").then(m => ({ default: m.ForYouSection })));
const MapsPage = lazy(() => import("./components/workspace/TechnicalMaps").then(m => ({ default: m.MapsPage })));
const PublishedDetail = lazy(() => import("./pages/PublishedDetail").then(m => ({ default: m.PublishedDetail })));
const Community = lazy(() => import("./pages/Community").then(m => ({ default: m.Community })));
const ForAI = lazy(() => import("./pages/ForAI").then(m => ({ default: m.ForAI })));
const AboutFieldToFit = lazy(() => import("./pages/Platform").then(m => ({ default: m.AboutFieldToFit })));
const LegacyPlatformEntry = lazy(() => import("./pages/Platform").then(m => ({ default: m.LegacyPlatformEntry })));
const Evolution = lazy(() => import("./features/evolution/Evolution"));
const Manage = lazy(() => import("./pages/ContentManagement"));
const DailyJournal = lazy(() => import("./pages/DailyJournal"));
const Changelog = lazy(() => import("./pages/Changelog"));
const Explore = lazy(() => import("./pages/Explore"));
const Dossier = lazy(() => import("./pages/Dossier"));
const TaskWorkbench = lazy(() => import("./pages/TaskWorkbench"));
const DailyBriefs = lazy(() => import("./pages/KnowledgeReading").then(m => ({ default: m.DailyBriefs })));
const Account = lazy(() => import("./pages/WorkspacePages").then(m => ({ default: m.Account })));
const Cases = lazy(() => import("./pages/WorkspacePages").then(m => ({ default: m.Cases })));
const Collection = lazy(() => import("./pages/WorkspacePages").then(m => ({ default: m.Collection })));
const Compare = lazy(() => import("./pages/WorkspacePages").then(m => ({ default: m.Compare })));
const Feedback = lazy(() => import("./pages/WorkspacePages").then(m => ({ default: m.Feedback })));
const NotFound = lazy(() => import("./pages/WorkspacePages").then(m => ({ default: m.NotFound })));
const Sources = lazy(() => import("./pages/WorkspacePages").then(m => ({ default: m.Sources })));

function Shell() {
  const { pick, zh, dark, loadingEnglish, toggleLang, toggleTheme, compare, clearCompare } =
    useWorkspace();
  const location = useLocation();
  const links = [
    ["/for-you", "news", "For you", "For you"],
    ["/for-your-ai", "code", "For your AI", "For your AI"],
  ];
  const active = [
    ...links,
    ["/about", "info", "关于 FieldToFit", "About FieldToFit"],
    ["/changelog", "clock", "更新日志", "Changelog"],
    ["/community", "source", "FieldToFit 社区", "FieldToFit Community"],
    ["/collection", "bookmark", "我的收藏", "My collection"],
    ["/tasks", "book", "任务工作台", "Task workbench"],
    ["/briefs", "news", "每日简报", "Daily briefs"],
    ["/sources", "source", "数据来源", "Sources"],
    ["/admin", "settings", "内容管理", "Content management"],
    ["/account", "user", "我的账户", "Account"],
    ["/feedback", "flag", "反馈需求", "Feedback"],
  ].find((x) => location.pathname === x[0] || location.pathname.startsWith(x[0] + "/"));

  return (
    <div className="workspace">
      {!/^\/(news|watch)\//.test(location.pathname) && !location.pathname.startsWith('/for-you/daily') && !location.pathname.startsWith('/for-you/evolution') && <PageMetadata
        title={searchPages[location.pathname] ? pick(...searchPages[location.pathname].title) : `FieldToFit · ${active ? pick(active[2],active[3]) : pick('资料详情','Dossier')}`}
        description={searchPages[location.pathname] ? pick(...searchPages[location.pathname].description) : ''}
        path={location.pathname} index={!!searchPages[location.pathname] && !(location.pathname === "/for-you" && new URLSearchParams(location.search).has("object"))}/>}

      <a className="skip-link" href="#main-content">
        {pick("跳到主要内容", "Skip to content")}
      </a>
      <aside className="sidebar">
        <Link to="/for-you" className="brand" aria-label="FieldToFit">
          <img className="brand-logo brand-light" src="/brand/logo-horizontal-ink.svg" alt="FieldToFit" />
          <img className="brand-logo brand-dark" src="/brand/logo-horizontal-paper.svg" alt="FieldToFit" />
        </Link>
        <div className="brand-caption">
          {pick("给你看，也给你的 AI 用", "For you. For your AI.")}
        </div>
        <div className="nav-label">READ & CONNECT</div>
        <nav
          className="primary-nav"
          aria-label={pick("主导航", "Main navigation")}
        >
          {links.map(([url, icon, cn, en]) => (
            <NavLink key={url} to={url}>
              <Icon name={icon} size={19} />
              <span>{pick(cn, en)}</span>
              <small>{url === "/for-you" ? pick("给你看", "READ") : pick("给 AI 用", "MCP")}</small>
            </NavLink>
          ))}
        </nav>
        <div className="sidebar-note">
          <span className="note-star">✳</span>
          <p>
            {pick(
              "读懂重点，\n保留依据。",
              "Read the essentials.\nKeep the sources.",
            )}
          </p>
          <Link to="/feedback">
            {pick("分享你的真实需求", "Share a real need")}
            <Icon name="up" size={14} />
          </Link>
        </div>
        <nav
          className="secondary-nav"
          aria-label={pick("辅助导航", "More navigation")}
        >
          <NavLink to="/about"><Icon name="info" size={18} />{pick("关于 FieldToFit", "About FieldToFit")}</NavLink>
          <NavLink to="/changelog"><Icon name="clock" size={18} />{pick("更新日志", "Changelog")}</NavLink>
          <NavLink to="/community"><Icon name="source" size={18} />{pick("FieldToFit 社区", "FieldToFit Community")}</NavLink>
          <NavLink to="/collection"><Icon name="bookmark" size={18} />{pick("本地收藏", "Local bookmarks")}</NavLink>
          <NavLink to="/sources">
            <Icon name="source" size={18} />
            {pick("数据来源", "Sources")}
          </NavLink>
          <NavLink to="/admin">
            <Icon name="settings" size={18} />
            {pick("内容管理", "Content management")}
          </NavLink>

        </nav>
        <OpenSourceLink />
        <div className="sidebar-footer">
          <span className="status-dot" />
          OPEN KNOWLEDGE · DAILY
        </div>
      </aside>
      <div className="workspace-main">
        <header className="topbar">
          <div className="breadcrumb">
            <span>FieldToFit</span>
            <span>/</span>
            <strong>
              {active
                ? pick(active[2], active[3])
                : pick("资料详情", "Dossier")}
            </strong>
          </div>
          <div className="topbar-actions">
            <span className="update-badge">
              <Icon name="clock" size={14} />
              {pick("每 1 天检查", "Checked daily")}
            </span>
            <button
              className="icon-button"
              aria-label={pick(
                dark ? "切换浅色" : "切换深色",
                dark ? "Light theme" : "Dark theme",
              )}
              onClick={toggleTheme}
            >
              <Icon name={dark ? "sun" : "moon"} size={18} />
            </button>
            <button className="language-button" onClick={toggleLang}
              aria-busy={loadingEnglish} aria-label={loadingEnglish ? "取消加载英文界面" : undefined}>
              {loadingEnglish ? "…" : zh ? "EN" : "中文"}
            </button>
            <Link
              to="/collection"
              className="avatar"
              aria-label={pick("我的资料", "My library")}
            >
              M
            </Link>
          </div>
        </header>
        <main tabIndex={-1} id="main-content" className="page-content"><ReadingSession/>
          {[/^\/legacy\//, /^\/(tasks|compare|cases|briefs|records)(\/|$)/].some(pattern => pattern.test(location.pathname)) && <p className="platform-notice">{pick("这是保留的兼容页面。新主入口是 For you 与 For your AI；案例仍暂缓。", "This is a compatibility page. Use For you and For your AI for the new platform; cases remain pending.")} <Link to="/for-you">For you →</Link></p>}
          <Suspense fallback={<p role="status">{pick("正在载入页面…", "Loading page…")}</p>}>
          <Routes>
            <Route path="/" element={<Navigate to="/for-you" replace />} />
            <Route path="/maps" element={<MapsPage/>} /><Route path="/maps/:slug" element={<MapsPage/>} />
            <Route path="/news/:id" element={<PublishedDetail kind="news" />} />
            <Route path="/watch/:id" element={<PublishedDetail kind="watch" />} />
            <Route path="/for-you" element={<ForYou />} />
            {readingSectionNames.map(section => (
              <Route key={section} path={readingSections[section].path} element={<ForYouSection key={section} section={section}/>}/>
            ))}
            <Route path="/for-you/evolution/questions/:id" element={<Suspense fallback={<p role="status">{pick("载入解析…","Loading explanation…")}</p>}><Evolution/></Suspense>} />
            <Route path="/for-you/evolution/*" element={<Suspense fallback={<p role="status">{pick("载入专题…","Loading topic…")}</p>}><Evolution/></Suspense>} />
            <Route path="/for-you/daily" element={<DailyJournal/>} />
            <Route path="/for-you/daily/archive" element={<DailyJournal archiveOnly/>} />
            <Route path="/for-you/daily/:day" element={<DailyJournal/>} />
            <Route path="/for-your-ai" element={<ForAI />} />
            <Route path="/about" element={<AboutFieldToFit />} />
            <Route path="/changelog" element={<Changelog />} />
            <Route path="/tasks" element={<TaskWorkbench />} />
            <Route path="/briefs" element={<DailyBriefs />} />
            <Route
              path="/information"
              element={<LegacyPlatformEntry />}
            />
            <Route path="/apps" element={<LegacyPlatformEntry />} />
            <Route path="/legacy/information" element={<Explore mode="information" />} />
            <Route path="/legacy/apps" element={<Explore mode="resource" />} />
            <Route path="/records/:id" element={<Dossier />} />
            <Route path="/collection" element={<Collection />} />
            <Route path="/compare" element={<Compare />} />
            <Route path="/sources" element={<Sources />} />
            <Route path="/connect" element={<Navigate to="/for-your-ai" replace />} />
            <Route path="/cases" element={<Cases />} />
            <Route path="/account" element={<Account />} />
            <Route path="/feedback" element={<Feedback />} />
            <Route path="/admin" element={<Suspense fallback={<p role="status">正在载入内容管理…</p>}><Manage /></Suspense>} />
            <Route
              path="/admin/curation"
              element={<Navigate to="/admin?section=daily" replace />}
            />
            <Route path="/discover" element={<Navigate to="/apps" replace />} />
            <Route
              path="/daily-news"
              element={<Navigate to="/information?kind=event" replace />}
            />
            <Route
              path="/community"
              element={<Community />}
            />
            <Route path="*" element={<NotFound />} />
          </Routes>
          </Suspense>
          <footer className="page-footer">
            <Link to="/about">{pick("关于 FieldToFit", "About FieldToFit")}</Link>
            <Link to="/changelog">{pick("更新日志", "Changelog")}</Link>
            <Link to="/community">{pick("FieldToFit 社区", "Community")}</Link>
            <p>
              {pick(
                "让知识有来处，让行动有依据。",
                "Knowledge with sources. Decisions with evidence.",
              )}
            </p>
            <Link to="/feedback">
              {pick("反馈与建议", "Feedback")}
              <Icon name="up" size={13} />
            </Link>
            <SiteVisits />
          </footer>
        </main>
      </div>
      <MobileNavigation />
      {compare.length > 0 && !location.pathname.startsWith("/for-you/daily") && !["/for-you", "/for-your-ai", "/about", "/changelog", "/community"].includes(location.pathname) && (
        <div className="compare-tray">
          <Icon name="compare" />
          <span>
            {pick(`已选择 ${compare.length} 项`, `${compare.length} selected`)}
          </span>
          <Link
            className={`button primary ${compare.length < 2 ? "disabled-link" : ""}`}
            to={`/compare?ids=${compare.join(",")}`}
            aria-disabled={compare.length < 2}
            onClick={(e) => {
              if (compare.length < 2) e.preventDefault();
            }}
          >
            {pick("查看对比", "Compare")}
            <Icon name="arrow" size={16} />
          </Link>
          <button
            className="icon-button"
            aria-label={pick("清空对比", "Clear selection")}
            onClick={clearCompare}
          >
            <Icon name="close" size={17} />
          </button>
        </div>
      )}
    </div>
  );
}
export default function App() {
  return (
    <WorkspaceProvider>
      <BrowserRouter>
        <VisitConfigProvider><Shell /></VisitConfigProvider>
      </BrowserRouter>
    </WorkspaceProvider>
  );
}
