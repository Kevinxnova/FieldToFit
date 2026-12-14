"""Flask application entry point."""

import os
from functools import wraps
from dotenv import load_dotenv
load_dotenv()

from flask import Flask, request, jsonify, send_from_directory, Response, abort

from backend.config import FRONTEND_URL
from backend.api.assets import immutable_chunk
from backend.db import init_db
from backend.db.queries import (
    get_tools, get_tool, update_tool_status, log_curation, merge_tools,
    get_category_counts, set_featured, set_metis_pick,
    get_featured_tools, get_metis_picks, get_today_tools, get_random_tool,
    get_week_tools, save_user_message, get_user_messages,
    get_daily_digest,
    get_issues, get_issue, create_issue, mark_issue_sent,
    get_latest_scrape_runs, get_untranslated_tools, save_translation,
    get_daily_news, get_daily_news_list,
)
from backend.translate import translate_tool
from backend.email.sender import compose_email, send_via_buttondown
from backend.ai_recommend import generate_recommendations, get_cached_recommendations
from backend.security import secret_is_configured, secret_matches, allowed_origins

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 2_500_000
from backend.knowledge.api import bp as knowledge_bp
from backend.knowledge.mcp import bp as mcp_bp
app.register_blueprint(knowledge_bp)
from backend.daily_briefing.api import bp as daily_briefing_bp
app.register_blueprint(daily_briefing_bp)
app.register_blueprint(mcp_bp)
from backend.analytics import bp as analytics_bp
app.register_blueprint(analytics_bp)
from backend.traffic import bp as traffic_bp
app.register_blueprint(traffic_bp)
from backend.seo import bp as search_bp
app.register_blueprint(search_bp)
from backend.site_changelog import bp as changelog_bp
app.register_blueprint(changelog_bp)
from backend.llm_evolution import bp as evolution_bp
app.register_blueprint(evolution_bp)

ALLOWED_ORIGINS = allowed_origins()


@app.after_request
def cors(response):
    origin = request.headers.get("Origin", "")
    if origin and origin in ALLOWED_ORIGINS:
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Vary"] = "Origin"
    elif "*" in ALLOWED_ORIGINS:
        response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PATCH, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, X-Admin-Password, Authorization, MCP-Protocol-Version"
    if origin and origin in ALLOWED_ORIGINS:
        response.headers['Access-Control-Allow-Credentials'] = 'true'
    return response


@app.before_request
def handle_preflight():
    if request.method == "OPTIONS":
        return "", 204


# --- Auth ---

def admin_required(view):
    """Require the configured admin password in the X-Admin-Password header."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not secret_is_configured("ADMIN_PASSWORD"):
            return jsonify({"detail": "Admin access is not configured"}), 503
        if not secret_matches(request.headers.get("X-Admin-Password"), "ADMIN_PASSWORD"):
            return jsonify({"detail": "Unauthorized"}), 401
        return view(*args, **kwargs)

    return wrapped


@app.route("/api/admin/verify", methods=["POST"])
def admin_verify():
    data = request.get_json() or {}
    if not secret_is_configured("ADMIN_PASSWORD"):
        return jsonify({"ok": False, "detail": "Admin access is not configured"}), 503
    if secret_matches(data.get("password"), "ADMIN_PASSWORD"):
        return jsonify({"ok": True})
    return jsonify({"ok": False, "detail": "Wrong password"}), 401


# --- Health ---

@app.route("/api/health")
def health():
    from backend import __version__
    return jsonify({"status": "ok", "version": "v" + __version__})


@app.route("/api/health/scrapes")
@admin_required
def scrape_status():
    return jsonify({"scrapes": get_latest_scrape_runs()})


# --- Tools ---

@app.route("/api/tools")
@admin_required
def list_tools():
    return jsonify(get_tools(
        status=request.args.get("status"),
        content_type=request.args.get("content_type"),
        domain=request.args.get("domain"),
        limit=int(request.args.get("limit", 100)),
        offset=int(request.args.get("offset", 0)),
    ))


@app.route("/api/tools/categories")
@admin_required
def categories():
    return jsonify(get_category_counts())


@app.route("/api/tools/<int:tool_id>")
@admin_required
def get_tool_detail(tool_id):
    tool = get_tool(tool_id)
    if not tool:
        return jsonify({"detail": "Tool not found"}), 404
    return jsonify(tool)


@app.route("/api/tools/<int:tool_id>", methods=["PATCH"])
@admin_required
def update_tool(tool_id):
    tool = get_tool(tool_id)
    if not tool:
        return jsonify({"detail": "Tool not found"}), 404

    data = request.get_json()
    valid = {"approve": "approved", "skip": "skipped", "defer": "deferred",
             "archive": "archived", "unapprove": "pending"}
    action = data.get("status")
    new_status = valid.get(action)
    if not new_status:
        return jsonify({"detail": f"Invalid action: {action}"}), 400

    update_tool_status(tool_id, new_status)
    log_curation(tool_id=tool_id, action=action, take_text=data.get("take_text"))
    if data.get("take_text") and action != "skip":
        log_curation(tool_id=tool_id, action="edit_take", take_text=data["take_text"])
        # Auto-translate take to English
        try:
            from backend.translate import translate_take_to_en
            from backend.db.queries import save_take_en
            en = translate_take_to_en(data["take_text"])
            if en:
                save_take_en(tool_id, en)
        except Exception:
            pass

    return jsonify({"ok": True, "status": new_status})


@app.route("/api/tools/<int:tool_id>/merge", methods=["POST"])
@admin_required
def merge_tool(tool_id):
    data = request.get_json()
    merge_into = data.get("merge_into_id")
    if tool_id == merge_into:
        return jsonify({"detail": "Cannot merge tool into itself"}), 400
    if not merge_tools(keep_id=merge_into, merge_id=tool_id):
        return jsonify({"detail": "One or both tools not found"}), 404
    log_curation(tool_id=tool_id, action="merge", metadata={"merged_into": merge_into})
    return jsonify({"ok": True, "merged_into": merge_into})


@app.route("/api/tools/<int:tool_id>/featured", methods=["POST"])
@admin_required
def toggle_featured(tool_id):
    tool = get_tool(tool_id)
    if not tool:
        return jsonify({"detail": "Tool not found"}), 404
    on = request.args.get("on", "true").lower() == "true"
    set_featured(tool_id, on)
    return jsonify({"ok": True, "is_featured": on})


@app.route("/api/tools/<int:tool_id>/fieldtofit-pick", methods=["POST"])
@admin_required
def toggle_metis_pick(tool_id):
    tool = get_tool(tool_id)
    if not tool:
        return jsonify({"detail": "Tool not found"}), 404
    on = request.args.get("on", "true").lower() == "true"
    set_metis_pick(tool_id, on)
    return jsonify({"ok": True, "is_metis_pick": on})


# --- Issues ---

@app.route("/api/issues")
@admin_required
def list_issues():
    return jsonify(get_issues())


@app.route("/api/issues/<int:issue_number>")
@admin_required
def get_issue_detail(issue_number):
    issue = get_issue(issue_number)
    if not issue:
        return jsonify({"detail": "Issue not found"}), 404
    return jsonify(issue)


@app.route("/api/issues", methods=["POST"])
@admin_required
def new_issue():
    data = request.get_json() or {}
    approved = get_tools(status="approved")
    if not approved:
        return jsonify({"detail": "No approved tools"}), 400
    num = create_issue(title=data.get("title"))
    return jsonify({"ok": True, "issue_number": num})


# --- Send ---

@app.route("/api/send/<int:issue_number>", methods=["POST"])
@admin_required
def send_issue(issue_number):
    issue = get_issue(issue_number)
    if not issue:
        return jsonify({"detail": "Issue not found"}), 404
    if issue["status"] == "sent":
        return jsonify({"detail": "Issue already sent"}), 409
    if not issue.get("tools"):
        return jsonify({"detail": "Issue has no tools"}), 400
    subject, html_body = compose_email(issue)
    try:
        send_via_buttondown(subject=subject, body=html_body)
    except Exception as e:
        return jsonify({"detail": f"Buttondown send failed: {e}"}), 502
    mark_issue_sent(issue_number)
    return jsonify({"ok": True, "issue_number": issue_number, "status": "sent"})


# --- Translate ---

@app.route("/api/translate/batch", methods=["POST"])
@admin_required
def translate_batch():
    limit = int(request.args.get("limit", 20))
    untranslated = get_untranslated_tools(limit=limit)
    translated = 0
    for tool in untranslated:
        result = translate_tool(tool)
        save_translation(tool["id"], result.get("title_zh", ""), result.get("description_zh", ""))
        translated += 1
    return jsonify({"translated": translated, "remaining": len(get_untranslated_tools(limit=1))})


# --- Discover ---

@app.route("/api/discover/featured")
def featured():
    return jsonify(get_featured_tools())


@app.route("/api/discover/fieldtofit-picks")
def metis_picks():
    return jsonify(get_metis_picks())


@app.route("/api/discover/ai-picks")
def ai_picks():
    return jsonify(get_cached_recommendations())


@app.route("/api/discover/ai-picks/generate", methods=["POST"])
@admin_required
def generate_ai_picks():
    results = generate_recommendations()
    return jsonify({"count": len(results), "picks": results})


@app.route("/api/discover/today")
def today():
    return jsonify(get_today_tools())


@app.route("/api/discover/week")
def week():
    return jsonify(get_week_tools())


@app.route("/api/discover/digest")
def digest():
    return jsonify(get_daily_digest())


@app.route("/api/discover/random")
def random_tool():
    tool = get_random_tool()
    if not tool:
        return jsonify({"detail": "No tools found"}), 404
    return jsonify(tool)


# --- User Messages ---

@app.route("/api/messages", methods=["POST"])
def post_message():
    data = request.get_json() or {}
    content = (data.get("content") or "").strip()
    if not content:
        return jsonify({"detail": "Content required"}), 400
    if len(content) > 2000:
        return jsonify({"detail": "Content must be 2000 characters or fewer"}), 400
    nickname = (data.get("nickname") or "").strip()
    if len(nickname) > 80:
        return jsonify({"detail": "Nickname must be 80 characters or fewer"}), 400
    msg_id = save_user_message(content, nickname)
    return jsonify({"ok": True, "id": msg_id})


@app.route("/api/messages")
def list_messages():
    return jsonify(get_user_messages())


# --- AI Daily News ---

@app.route("/api/daily-news")
def daily_news():
    date = request.args.get("date")
    news = get_daily_news(date)
    if not news:
        return jsonify({"detail": "No daily news available"}), 404
    return jsonify(news)


@app.route("/api/daily-news/list")
def daily_news_list():
    limit = int(request.args.get("limit", 7))
    offset = int(request.args.get("offset", 0))
    return jsonify(get_daily_news_list(limit, offset))


@app.route("/api/daily-news/generate", methods=["POST"])
@admin_required
def generate_daily_news_route():
    from backend.daily_news import generate_daily_news
    force = request.args.get("force", "false").lower() == "true"
    try:
        result = generate_daily_news(force=force)
        return jsonify({"ok": True, "news": result})
    except Exception as e:
        return jsonify({"detail": str(e)}), 500


# --- Cron Logs ---

@app.route("/api/cron-logs")
@admin_required
def cron_logs():
    from backend.db.queries import get_cron_logs
    task = request.args.get("task")
    limit = int(request.args.get("limit", 50))
    return jsonify(get_cron_logs(limit=limit, task_name=task))


# Serve the built client for source and container deployments.
from pathlib import Path
import html
import re

CLIENT_DIST = Path(__file__).resolve().parents[2] / 'frontend' / 'dist'


@app.get('/assets/<path:filename>')
def frontend_asset(filename):
    response = send_from_directory(CLIENT_DIST / 'assets', filename)
    if immutable_chunk(CLIENT_DIST, filename):
        response.headers['Cache-Control'] = 'public, max-age=31536000, immutable'
    return response


@app.get('/source-authors/<path:filename>')
def serve_source_author(filename):
    return send_from_directory(CLIENT_DIST / 'source-authors', filename)


@app.get('/report-figures/<path:filename>')
def serve_report_figure(filename):
    return send_from_directory(CLIENT_DIST / 'report-figures', filename)


@app.get('/hot-cards/<path:filename>')
def serve_hot_card(filename):
    return send_from_directory(CLIENT_DIST / 'hot-cards', filename)


@app.get('/brand/<path:filename>')
def brand_asset(filename):
    return send_from_directory(CLIENT_DIST / 'brand', filename)


@app.get('/apple-touch-icon.png')
def touch_icon():
    return send_from_directory(CLIENT_DIST, 'apple-touch-icon.png')


@app.get('/favicon.svg')
def favicon():
    return send_from_directory(CLIENT_DIST, 'favicon.svg')


@app.get('/')
@app.get('/<path:path>')
def frontend(path=''):
    if path.startswith('api/') or path == 'api':
        abort(404)
    from backend.seo import page, document, shell_path, LEGACY
    rendered = page('/' + path, CLIENT_DIST)
    if rendered is not None:
        return rendered
    if not shell_path(CLIENT_DIST).exists():
        abort(503)
    content = shell_path(CLIENT_DIST).read_text()
    status = 200
    record_path=path.removeprefix('en/')
    if record_path.startswith('records/'):
        from backend.knowledge.store import get_record
        record = get_record(record_path.removeprefix('records/'))
        if record:
            title = html.escape(record['title_zh'] or record['title'])
            description = html.escape((record['summary_zh'] or record['summary'])[:300], quote=True)
            content = re.sub(r'<title>.*?</title>', lambda _: f'<title>{title} · FieldToFit</title>', content)
            content = re.sub(r'<meta name="description"[^>]*>', lambda _: f'<meta name="description" content="{description}" />', content)
            content = content.replace('</head>', f'<meta property="og:title" content="{title}" /><meta property="og:description" content="{description}" /></head>')
        else:
            status = 404
    if record_path.startswith('records/'):
        if path.startswith('en/'):
            from backend.seo.locale import english_html
            content=english_html(content).replace('lang="zh-CN"','lang="en"')
        response = Response(content, status=status, content_type='text/html; charset=utf-8')
        response.headers['Cache-Control'] = 'no-store'
        return response
    if ('/' + path).removeprefix('/en') not in LEGACY:
        return document(CLIENT_DIST, 'FieldToFit · 页面不存在', '', '/' + path, '<main><h1>页面不存在</h1><a href="/for-you">For you</a></main>', 404, False)
    return document(CLIENT_DIST, 'FieldToFit', '', '/' + path, index=False)


# Init DB on import
if os.getenv('FIELDTOFIT_AUTO_INIT_DB', '1') != '0':
    init_db()
