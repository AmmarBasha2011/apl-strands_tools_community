"""مولّد تلقائياً — مكتبة strands_tools_community لـ APL.

مكتبة strands_tools_community للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية strands_tools_community، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRANDS_TOOLS_COMMUNITY_FUNCS = {
    "مكتبة_تيمبلاتيس_تيمس_تيمبلاتيس_ابروفال_كارد": "strands_tools_community.templates.teams_templates.approval_card",
    "مكتبة_تيمبلاتيس_تيمس_تيمبلاتيس_ستاتوس_حدّث": "strands_tools_community.templates.teams_templates.status_update",
    "مكتبة_تيمبلاتيس_تيمس_تيمبلاتيس_سيمبل_ميساج": "strands_tools_community.templates.teams_templates.simple_message",
    "مكتبة_تيمبلاتيس_تيمس_تيمبلاتيس_نوتيفيكاتيون": "strands_tools_community.templates.teams_templates.notification",
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_إنشاء_ديل_ويث_اسوسياتيونس_يكسامبل": "strands_tools_community.templates.hubspot_examples.create_deal_with_associations_example",
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_إنشاء_كونتاكت_يكسامبل": "strands_tools_community.templates.hubspot_examples.create_contact_example",
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_حدّث_ديل_ستاج_يكسامبل": "strands_tools_community.templates.hubspot_examples.update_deal_stage_example",
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_سيرتش_كواليفيد_ليدس_يكسامبل": "strands_tools_community.templates.hubspot_examples.search_qualified_leads_example",
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_سيرتش_كومبانيس_حسب_يندوستري_يكسامبل": "strands_tools_community.templates.hubspot_examples.search_companies_by_industry_example",
    "مكتبة_تيمس_إنشاء_كونسول": "strands_tools_community.teams.create_console",
    "مكتبة_ديبجرام_إنشاء_كونسول": "strands_tools_community.deepgram.create_console",
    "مكتبة_ديبجرام_دونلود_اوديو_فروم_ورل": "strands_tools_community.deepgram.download_audio_from_url",
    "مكتبة_ديبجرام_هل_ورل": "strands_tools_community.deepgram.is_url",
    "مكتبة_هوبسبوت_إنشاء_كونسول": "strands_tools_community.hubspot.create_console",
    "مكتبة_هوبسبوت_حمّل_إعداد": "strands_tools_community.hubspot.load_config",
    "مكتبة_هوبسبوت_فورمات_سيرتش_ريسولتس": "strands_tools_community.hubspot.format_search_results",
    "مكتبة_هوبسبوت_هوب_سبوت_كلينت": "strands_tools_community.hubspot.HubSpotClient",
    "مكتبة_هوبسبوت_هوب_سبوت_كلينت_جلب_بروبيرتي": "strands_tools_community.hubspot.HubSpotClient.get_property",
    "مكتبة_هوبسبوت_هوب_سبوت_كلينت_جلب_وبجيكت": "strands_tools_community.hubspot.HubSpotClient.get_object",
    "مكتبة_هوبسبوت_هوب_سبوت_كلينت_جلب_وسير_ديتيلس": "strands_tools_community.hubspot.HubSpotClient.get_user_details",
    "مكتبة_هوبسبوت_هوب_سبوت_كلينت_سيرتش_وبجيكتس": "strands_tools_community.hubspot.HubSpotClient.search_objects",
    "مكتبة_هوبسبوت_هوب_سبوت_كلينت_قائمة_بروبيرتيس": "strands_tools_community.hubspot.HubSpotClient.list_properties",
}

STRANDS_TOOLS_COMMUNITY_CONSTS = {
}

IMPORT_MODULES = ['strands_tools_community', 'strands_tools_community.deepgram', 'strands_tools_community.hubspot', 'strands_tools_community.teams', 'strands_tools_community.templates.hubspot_examples', 'strands_tools_community.templates.teams_templates']
IMPORT_CHECK = r"(?<![\w.])(?:strands_tools_community)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRANDS_TOOLS_COMMUNITY_HELP = [
    "# strands_tools_community - مكتبة strands_tools_community للغة APL",
]

_STRANDS_TOOLS_COMMUNITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _strands_tools_community_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRANDS_TOOLS_COMMUNITY_CONSTS:
        return STRANDS_TOOLS_COMMUNITY_CONSTS[word]
    if word in STRANDS_TOOLS_COMMUNITY_FUNCS:
        return STRANDS_TOOLS_COMMUNITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRANDS_TOOLS_COMMUNITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRANDS_TOOLS_COMMUNITY_TOKEN.sub(_strands_tools_community_replace, text)
