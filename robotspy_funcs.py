"""مولّد تلقائياً — مكتبة robotspy لـ APL.

مكتبة robots للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية robots، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTSPY_FUNCS = {
    "روبوتس_بارسير_توكين": "robots.parser.Token",
    "روبوتس_بارسير_توكين_نوع": "robots.parser.TokenType",
    "روبوتس_بارسير_جين_توكينس": "robots.parser.gen_tokens",
    "روبوتس_بارسير_حالة": "robots.parser.State",
    "روبوتس_بارسير_روبوتس_بارسير": "robots.parser.RobotsParser",
    "روبوتس_بارسير_روبوتس_بارسير_بارس_توكينس": "robots.parser.RobotsParser.parse_tokens",
    "روبوتس_بارسير_روبوتس_بارسير_جد_روليس": "robots.parser.RobotsParser.find_rules",
    "روبوتس_بارسير_روبوتس_بارسير_جين_ملف": "robots.parser.RobotsParser.gen_file",
    "روبوتس_بارسير_روبوتس_بارسير_جين_وري": "robots.parser.RobotsParser.gen_uri",
    "روبوتس_بارسير_روبوتس_بارسير_حدّث_روليس": "robots.parser.RobotsParser.update_rules",
    "روبوتس_بارسير_روبوتس_بارسير_ديدوب_سلاش": "robots.parser.RobotsParser.dedup_slash",
    "روبوتس_بارسير_روبوتس_بارسير_ستارتسويث_باتيرن": "robots.parser.RobotsParser.startswith_pattern",
    "روبوتس_بارسير_روبوتس_بارسير_فروم_ملف": "robots.parser.RobotsParser.from_file",
    "روبوتس_بارسير_روبوتس_بارسير_فروم_نص": "robots.parser.RobotsParser.from_string",
    "روبوتس_بارسير_روبوتس_بارسير_فروم_وري": "robots.parser.RobotsParser.from_uri",
    "روبوتس_بارسير_روبوتس_بارسير_كان_فيتش": "robots.parser.RobotsParser.can_fetch",
    "روبوتس_بارسير_روبوتس_بارسير_نورماليز_ورل": "robots.parser.RobotsParser.normalize_url",
    "روبوتس_بارسير_روبوتس_بارسير_هل_اجينت_فاليد": "robots.parser.RobotsParser.is_agent_valid",
    "روبوتس_بارسير_رول": "robots.parser.Rule",
    "روبوتس_بارسير_ريكويست_معدل": "robots.parser.RequestRate",
    "روبوتس_بارسير_يرورس": "robots.parser.Errors",
    "روبوتس_روبوتبارسير_جين_أسطر": "robots.robotparser.gen_lines",
    "روبوتس_روبوتبارسير_روبوت_ملف_بارسير": "robots.robotparser.RobotFileParser",
    "روبوتس_روبوتبارسير_روبوت_ملف_بارسير_اقرأ": "robots.robotparser.RobotFileParser.read",
    "روبوتس_روبوتبارسير_روبوت_ملف_بارسير_بارس": "robots.robotparser.RobotFileParser.parse",
    "روبوتس_روبوتبارسير_روبوت_ملف_بارسير_ريكويست_معدل": "robots.robotparser.RobotFileParser.request_rate",
    "روبوتس_روبوتبارسير_روبوت_ملف_بارسير_سيت_مابس": "robots.robotparser.RobotFileParser.site_maps",
    "روبوتس_روبوتبارسير_روبوت_ملف_بارسير_ضبط_ورل": "robots.robotparser.RobotFileParser.set_url",
    "روبوتس_روبوتبارسير_روبوت_ملف_بارسير_كراول_تأخير": "robots.robotparser.RobotFileParser.crawl_delay",
    "روبوتس_روبوتبارسير_روبوت_ملف_بارسير_متيم": "robots.robotparser.RobotFileParser.mtime",
    "روبوتس_روبوتبارسير_روبوت_ملف_بارسير_موديفيد": "robots.robotparser.RobotFileParser.modified",
}

ROBOTSPY_CONSTS = {
    "روبوتس_بارسير_روبوتس_بارسير_AGENT_NOT_VALID": "robots.parser.RobotsParser.AGENT_NOT_VALID",
    "روبوتس_بارسير_روبوتس_بارسير_ونيكسبيكتيد_LINE": "robots.parser.RobotsParser.UNEXPECTED_LINE",
}

IMPORT_MODULES = ['robots', 'robots.parser', 'robots.robotparser']
IMPORT_CHECK = r"(?<![\w.])(?:robots)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTSPY_HELP = [
    "# robotspy - مكتبة robots للغة APL",
]

_ROBOTSPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotspy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTSPY_CONSTS:
        return ROBOTSPY_CONSTS[word]
    if word in ROBOTSPY_FUNCS:
        return ROBOTSPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTSPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTSPY_TOKEN.sub(_robotspy_replace, text)
