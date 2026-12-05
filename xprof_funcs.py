"""مولّد تلقائياً — مكتبة xprof لـ APL.

مكتبة xprof للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xprof، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XPROF_FUNCS = {
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين": "xprof.profile_plugin.ProfilePlugin",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_إعداد_راوت": "xprof.profile_plugin.ProfilePlugin.config_route",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_افتراضي_هاندلير": "xprof.profile_plugin.ProfilePlugin.default_handler",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_بيانات_راوت": "xprof.profile_plugin.ProfilePlugin.data_route",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_بيانات_كسف_راوت": "xprof.profile_plugin.ProfilePlugin.data_csv_route",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_بيانات_يمبل": "xprof.profile_plugin.ProfilePlugin.data_impl",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_جلب_بلوجين_ابس": "xprof.profile_plugin.ProfilePlugin.get_plugin_apps",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_جينيرات_تولس_من_شغّل": "xprof.profile_plugin.ProfilePlugin.generate_tools_of_run",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_جينيرات_ذاكرة_مؤقتة_راوت": "xprof.profile_plugin.ProfilePlugin.generate_cache_route",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_جينيرات_رونس": "xprof.profile_plugin.ProfilePlugin.generate_runs",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_رونس_راوت": "xprof.profile_plugin.ProfilePlugin.runs_route",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_رونس_يمب": "xprof.profile_plugin.ProfilePlugin.runs_imp",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_ستاتيك_ملف_راوت": "xprof.profile_plugin.ProfilePlugin.static_file_route",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_شغّل_تولس_راوت": "xprof.profile_plugin.ProfilePlugin.run_tools_route",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_شغّل_تولس_يمب": "xprof.profile_plugin.ProfilePlugin.run_tools_imp",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_فرونتيند_ميتاداتا": "xprof.profile_plugin.ProfilePlugin.frontend_metadata",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_كابتور_راوت": "xprof.profile_plugin.ProfilePlugin.capture_route",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_كابتور_راوت_يمبل": "xprof.profile_plugin.ProfilePlugin.capture_route_impl",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_هل_اكتيف": "xprof.profile_plugin.ProfilePlugin.is_active",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_هلو_مودول_قائمة_راوت": "xprof.profile_plugin.ProfilePlugin.hlo_module_list_route",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_هلو_مودول_قائمة_يمبل": "xprof.profile_plugin.ProfilePlugin.hlo_module_list_impl",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_هوست_يمبل": "xprof.profile_plugin.ProfilePlugin.host_impl",
    "كسبروف_بروفيل_بلوجين_بروفيل_بلوجين_هوستس_راوت": "xprof.profile_plugin.ProfilePlugin.hosts_route",
    "كسبروف_بروفيل_بلوجين_تولس_ذاكرة_مؤقتة": "xprof.profile_plugin.ToolsCache",
    "كسبروف_بروفيل_بلوجين_تولس_ذاكرة_مؤقتة_حمّل": "xprof.profile_plugin.ToolsCache.load",
    "كسبروف_بروفيل_بلوجين_تولس_ذاكرة_مؤقتة_ساف": "xprof.profile_plugin.ToolsCache.save",
    "كسبروف_بروفيل_بلوجين_تولس_ذاكرة_مؤقتة_ينفاليدات": "xprof.profile_plugin.ToolsCache.invalidate",
    "كسبروف_بروفيل_بلوجين_ريسبوند": "xprof.profile_plugin.respond",
    "كسبروف_بروفيل_بلوجين_فيرسيون_راوت": "xprof.profile_plugin.version_route",
    "كسبروف_بروفيل_بلوجين_لودير_بروفيل_بلوجين_لودير": "xprof.profile_plugin_loader.ProfilePluginLoader",
    "كسبروف_بروفيل_بلوجين_لودير_بروفيل_بلوجين_لودير_حمّل": "xprof.profile_plugin_loader.ProfilePluginLoader.load",
    "كسبروف_بروفيل_بلوجين_لودير_بروفيل_بلوجين_لودير_ديفين_أعلام": "xprof.profile_plugin_loader.ProfilePluginLoader.define_flags",
    "كسبروف_بروفيل_بلوجين_ماك_فيلينام": "xprof.profile_plugin.make_filename",
    "كسبروف_بروفيل_بلوجين_نورماليز_اوثوريتي": "xprof.profile_plugin.normalize_authority",
    "كسبروف_بروفيل_بلوجين_هل_كروس_وريجين_ريكويست": "xprof.profile_plugin.is_cross_origin_request",
    "كسبروف_بروفيل_بلوجين_هل_لوباك_هوست": "xprof.profile_plugin.is_loopback_host",
    "كسبروف_بروفيل_بلوجين_هوست_ميتاداتا": "xprof.profile_plugin.HostMetadata",
    "كسبروف_بروفيل_بلوجين_هوستس_فروم_كسبلان_فيليناميس": "xprof.profile_plugin.hosts_from_xplane_filenames",
    "كسبروف_بروفيل_بلوجين_وس_كسبلان": "xprof.profile_plugin.use_xplane",
    "كسبروف_بروفيل_بلوجين_وس_هلو": "xprof.profile_plugin.use_hlo",
    "كسبروف_بروفيل_بيانات_بروفيل_بلان": "xprof.profile_data.ProfilePlane",
    "كسبروف_بروفيل_بيانات_بروفيل_بلان_أغلق": "xprof.profile_data.ProfilePlane.close",
    "كسبروف_بروفيل_بيانات_بروفيل_بيانات": "xprof.profile_data.ProfileData",
    "كسبروف_بروفيل_بيانات_بروفيل_بيانات_أغلق": "xprof.profile_data.ProfileData.close",
    "كسبروف_بروفيل_بيانات_بروفيل_بيانات_فروم_سيرياليزيد_كسباك": "xprof.profile_data.ProfileData.from_serialized_xspace",
    "كسبروف_بروفيل_بيانات_بروفيل_بيانات_فروم_ملف": "xprof.profile_data.ProfileData.from_file",
    "كسبروف_بروفيل_بيانات_بروفيل_سطر": "xprof.profile_data.ProfileLine",
    "كسبروف_بروفيل_بيانات_بروفيل_سطر_أغلق": "xprof.profile_data.ProfileLine.close",
    "كسبروف_بروفيل_بيانات_بروفيل_يفينت": "xprof.profile_data.ProfileEvent",
    "كسبروف_بروفيل_بيانات_بروفيل_يفينت_أغلق": "xprof.profile_data.ProfileEvent.close",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم": "xprof.profile_io.ProfileFileSystem",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_احذف_ملف": "xprof.profile_io.ProfileFileSystem.delete_file",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_اقرأ_جسون": "xprof.profile_io.ProfileFileSystem.read_json",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_اقرأ_نص": "xprof.profile_io.ProfileFileSystem.read_text",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_اكتب_جسون": "xprof.profile_io.ProfileFileSystem.write_json",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_اكتب_نص": "xprof.profile_io.ProfileFileSystem.write_text",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_جلب_سيسيون_باثس": "xprof.profile_io.ProfileFileSystem.get_session_paths",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_جلب_كسبلان_باسيناميس": "xprof.profile_io.ProfileFileSystem.get_xplane_basenames",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_جلب_كسبلان_ملف_ستاتيس": "xprof.profile_io.ProfileFileSystem.get_xplane_file_states",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_جلب_كل_باسيناميس": "xprof.profile_io.ProfileFileSystem.get_all_basenames",
    "كسبروف_بروفيل_يو_بروفيل_ملف_سيستيم_دير_يملك_كسبلان_فيليس": "xprof.profile_io.ProfileFileSystem.dir_has_xplane_files",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم": "xprof.profile_io.GcsFileSystem",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_احذف_ملف": "xprof.profile_io.GcsFileSystem.delete_file",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_اقرأ_جسون": "xprof.profile_io.GcsFileSystem.read_json",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_اقرأ_نص": "xprof.profile_io.GcsFileSystem.read_text",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_اكتب_جسون": "xprof.profile_io.GcsFileSystem.write_json",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_اكتب_نص": "xprof.profile_io.GcsFileSystem.write_text",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_جلب_سيسيون_باثس": "xprof.profile_io.GcsFileSystem.get_session_paths",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_جلب_كسبلان_باسيناميس": "xprof.profile_io.GcsFileSystem.get_xplane_basenames",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_جلب_كسبلان_ملف_ستاتيس": "xprof.profile_io.GcsFileSystem.get_xplane_file_states",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_جلب_كل_باسيناميس": "xprof.profile_io.GcsFileSystem.get_all_basenames",
    "كسبروف_بروفيل_يو_جكس_ملف_سيستيم_دير_يملك_كسبلان_فيليس": "xprof.profile_io.GcsFileSystem.dir_has_xplane_files",
    "كسبروف_بروفيل_يو_جلب_ملف_سيستيم": "xprof.profile_io.get_file_system",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم": "xprof.profile_io.LocalFileSystem",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_احذف_ملف": "xprof.profile_io.LocalFileSystem.delete_file",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_اقرأ_جسون": "xprof.profile_io.LocalFileSystem.read_json",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_اقرأ_نص": "xprof.profile_io.LocalFileSystem.read_text",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_اكتب_جسون": "xprof.profile_io.LocalFileSystem.write_json",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_اكتب_نص": "xprof.profile_io.LocalFileSystem.write_text",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_جلب_سيسيون_باثس": "xprof.profile_io.LocalFileSystem.get_session_paths",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_جلب_كسبلان_باسيناميس": "xprof.profile_io.LocalFileSystem.get_xplane_basenames",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_جلب_كسبلان_ملف_ستاتيس": "xprof.profile_io.LocalFileSystem.get_xplane_file_states",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_جلب_كل_باسيناميس": "xprof.profile_io.LocalFileSystem.get_all_basenames",
    "كسبروف_بروفيل_يو_لوكال_ملف_سيستيم_دير_يملك_كسبلان_فيليس": "xprof.profile_io.LocalFileSystem.dir_has_xplane_files",
    "كسبروف_سيرفير_بدء_سيرفير": "xprof.server.start_server",
    "كسبروف_سيرفير_جلب_ابس_مسار": "xprof.server.get_abs_path",
    "كسبروف_سيرفير_جلب_افتراضي_الويد_هوستس": "xprof.server.get_default_allowed_hosts",
    "كسبروف_سيرفير_جلب_افتراضي_هوست": "xprof.server.get_default_host",
    "كسبروف_سيرفير_سيرفير_إعداد": "xprof.server.ServerConfig",
    "كسبروف_سيرفير_شغّل_سيرفير": "xprof.server.run_server",
    "كسبروف_سيرفير_كلي_سوبكوماند_ريكويريد_ميساج": "xprof.server.cli_subcommand_required_message",
    "كسبروف_سيرفير_ماك_وسجي_اب": "xprof.server.make_wsgi_app",
    "كسبروف_سيرفير_مين": "xprof.server.main",
}

XPROF_CONSTS = {
    "كسبروف_بروفيل_بلوجين_ALL_HOSTS": "xprof.profile_plugin.ALL_HOSTS",
    "كسبروف_بروفيل_بلوجين_BASE_ROUTE": "xprof.profile_plugin.BASE_ROUTE",
    "كسبروف_بروفيل_بلوجين_CACHE_فيرسيون_FILE": "xprof.profile_plugin.CACHE_VERSION_FILE",
    "كسبروف_بروفيل_بلوجين_CROSS_وريجين_VARY_هيدير": "xprof.profile_plugin.CROSS_ORIGIN_VARY_HEADER",
    "كسبروف_بروفيل_بلوجين_DATA_CSV_ROUTE": "xprof.profile_plugin.DATA_CSV_ROUTE",
    "كسبروف_بروفيل_بلوجين_DATA_ROUTE": "xprof.profile_plugin.DATA_ROUTE",
    "كسبروف_بروفيل_بلوجين_HLO_مودول_LIST_ROUTE": "xprof.profile_plugin.HLO_MODULE_LIST_ROUTE",
    "كسبروف_بروفيل_بلوجين_HOSTS_ROUTE": "xprof.profile_plugin.HOSTS_ROUTE",
    "كسبروف_بروفيل_بلوجين_INDEX_HTML_ROUTE": "xprof.profile_plugin.INDEX_HTML_ROUTE",
    "كسبروف_بروفيل_بلوجين_INDEX_JS_ROUTE": "xprof.profile_plugin.INDEX_JS_ROUTE",
    "كسبروف_بروفيل_بلوجين_LIMIT_نافذة_ثوانٍ": "xprof.profile_plugin.LIMIT_WINDOW_SECONDS",
    "كسبروف_بروفيل_بلوجين_LOCAL_ROUTE": "xprof.profile_plugin.LOCAL_ROUTE",
    "كسبروف_بروفيل_بلوجين_MAX_GCS_ريكويستس": "xprof.profile_plugin.MAX_GCS_REQUESTS",
    "كسبروف_بروفيل_بلوجين_RUNS_ROUTE": "xprof.profile_plugin.RUNS_ROUTE",
    "كسبروف_بروفيل_بلوجين_RUN_TOOLS_ROUTE": "xprof.profile_plugin.RUN_TOOLS_ROUTE",
    "كسبروف_بروفيل_بلوجين_TB_NAME": "xprof.profile_plugin.TB_NAME",
    "كسبروف_بروفيل_بلوجين_TRACE_فيوير_INDEX_HTML_ROUTE": "xprof.profile_plugin.TRACE_VIEWER_INDEX_HTML_ROUTE",
    "كسبروف_بروفيل_بلوجين_TRACE_فيوير_INDEX_JS_ROUTE": "xprof.profile_plugin.TRACE_VIEWER_INDEX_JS_ROUTE",
    "كسبروف_بروفيل_بلوجين_TRACE_فيوير_V2_JS_ROUTE": "xprof.profile_plugin.TRACE_VIEWER_V2_JS_ROUTE",
    "كسبروف_بروفيل_بلوجين_TRACE_فيوير_V2_WASM_ROUTE": "xprof.profile_plugin.TRACE_VIEWER_V2_WASM_ROUTE",
    "كسبروف_بروفيل_بلوجين_ZONE_JS_ROUTE": "xprof.profile_plugin.ZONE_JS_ROUTE",
    "كسبروف_بروفيل_بلوجين_إعداد_ROUTE": "xprof.profile_plugin.CONFIG_ROUTE",
    "كسبروف_بروفيل_بلوجين_بلوجين_NAME": "xprof.profile_plugin.PLUGIN_NAME",
    "كسبروف_بروفيل_بلوجين_بوندل_JS_ROUTE": "xprof.profile_plugin.BUNDLE_JS_ROUTE",
    "كسبروف_بروفيل_بلوجين_تولس_ذاكرة_مؤقتة_CACHE_FILE_NAME": "xprof.profile_plugin.ToolsCache.CACHE_FILE_NAME",
    "كسبروف_بروفيل_بلوجين_تولس_ذاكرة_مؤقتة_CACHE_فيرسيون": "xprof.profile_plugin.ToolsCache.CACHE_VERSION",
    "كسبروف_بروفيل_بلوجين_جينيرات_CACHE_ROUTE": "xprof.profile_plugin.GENERATE_CACHE_ROUTE",
    "كسبروف_بروفيل_بلوجين_رونتيم_JS_ROUTE": "xprof.profile_plugin.RUNTIME_JS_ROUTE",
    "كسبروف_بروفيل_بلوجين_ستيليس_CSS_ROUTE": "xprof.profile_plugin.STYLES_CSS_ROUTE",
    "كسبروف_بروفيل_بلوجين_فيرسيون_ROUTE": "xprof.profile_plugin.VERSION_ROUTE",
    "كسبروف_بروفيل_بلوجين_كابتور_ROUTE": "xprof.profile_plugin.CAPTURE_ROUTE",
    "كسبروف_بروفيل_بلوجين_ماتيريال_سيمبولس_WOFF2_ROUTE": "xprof.profile_plugin.MATERIAL_SYMBOLS_WOFF2_ROUTE",
    "كسبروف_بروفيل_بلوجين_ماتيرياليكونس_WOFF2_ROUTE": "xprof.profile_plugin.MATERIALICONS_WOFF2_ROUTE",
    "كسبروف_بروفيل_بلوجين_متوسط_سوبدير_رقم": "xprof.profile_plugin.AVERAGE_SUBDIR_NUMBER",
}

IMPORT_MODULES = ['xprof', 'xprof.profile_data', 'xprof.profile_io', 'xprof.profile_plugin', 'xprof.profile_plugin_loader', 'xprof.server']
IMPORT_CHECK = r"(?<![\w.])(?:xprof)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XPROF_HELP = [
    "# xprof - مكتبة xprof للغة APL",
]

_XPROF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xprof_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XPROF_CONSTS:
        return XPROF_CONSTS[word]
    if word in XPROF_FUNCS:
        return XPROF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XPROF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XPROF_TOKEN.sub(_xprof_replace, text)
