"""مولّد تلقائياً — مكتبة python_ipware لـ APL.

مكتبة python_ipware للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية python_ipware، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_IPWARE_FUNCS = {
    "بيثون_يبوار_راوتير_يب_وار": "python_ipware.router.IpWare",
    "بيثون_يبوار_راوتير_يب_وار_جلب_كلينت_يب": "python_ipware.router.IpWare.get_client_ip",
    "بيثون_يبوار_ليجاسي_ديبريكاتيد": "python_ipware.legacy.deprecated",
    "بيثون_يبوار_ليجاسي_ليجاسي_يب_وار": "python_ipware.legacy.LegacyIpWare",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار": "python_ipware.legacy.engine.IpWare",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_بروكسي": "python_ipware.legacy.engine.IpWareProxy",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_بروكسي_هل_بروكسي_تروستيد_قائمة_فاليد": "python_ipware.legacy.engine.IpWareProxy.is_proxy_trusted_list_valid",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_بروكسي_هل_بروكسي_عدد_فاليد": "python_ipware.legacy.engine.IpWareProxy.is_proxy_count_valid",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_جلب_بيست_يب": "python_ipware.legacy.engine.IpWare.get_best_ip",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_جلب_كلينت_يب": "python_ipware.legacy.engine.IpWare.get_client_ip",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_جلب_ميتا_قيم": "python_ipware.legacy.engine.IpWare.get_meta_values",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_جلب_ميتا_قيمة": "python_ipware.legacy.engine.IpWare.get_meta_value",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_ميتا": "python_ipware.legacy.engine.IpWareMeta",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس": "python_ipware.legacy.engine.IpWareIpAddress",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس_بارس_يب_ادريس": "python_ipware.legacy.engine.IpWareIpAddress.parse_ip_address",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس_جلب_يبس_فروم_نص": "python_ipware.legacy.engine.IpWareIpAddress.get_ips_from_string",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس_يكستراكت_يبف_4": "python_ipware.legacy.engine.IpWareIpAddress.extract_ipv4",
    "بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس_يكستراكت_يبف_6": "python_ipware.legacy.engine.IpWareIpAddress.extract_ipv6",
    "بيثون_يبوار_موديرن_بارسيرس_بارس_يب": "python_ipware.modern.parsers.parse_ip",
    "بيثون_يبوار_موديرن_بارسيرس_ستريب_بورت": "python_ipware.modern.parsers.strip_port",
    "بيثون_يبوار_موديرن_بارسيرس_فوروارديد_فور": "python_ipware.modern.parsers.forwarded_for",
    "بيثون_يبوار_موديرن_بارسيرس_قسّم_بروكسي_سلسلة": "python_ipware.modern.parsers.split_proxy_chain",
    "بيثون_يبوار_موديرن_بارسيرس_قسّم_بروكسي_سلسلة_بوسيتيونس": "python_ipware.modern.parsers.split_proxy_chain_positions",
    "بيثون_يبوار_موديرن_بارسيرس_قسّم_ونكوتيد": "python_ipware.modern.parsers.split_unquoted",
    "بيثون_يبوار_موديرن_بارسيرس_كلين_يب": "python_ipware.modern.parsers.clean_ip",
    "بيثون_يبوار_موديرن_بارسيرس_ونوراب_يبف_4": "python_ipware.modern.parsers.unwrap_ipv4",
    "بيثون_يبوار_موديرن_بارسيرس_ونوراب_يبف_4_نيتورك": "python_ipware.modern.parsers.unwrap_ipv4_network",
    "بيثون_يبوار_موديرن_بارسيرس_يب_تير": "python_ipware.modern.parsers.ip_tier",
    "بيثون_يبوار_موديرن_ينجين_موديرن_يب_وار": "python_ipware.modern.engine.ModernIpWare",
    "بيثون_يبوار_موديرن_ينجين_موديرن_يب_وار_جلب_كلينت_يب": "python_ipware.modern.engine.ModernIpWare.get_client_ip",
}

PYTHON_IPWARE_CONSTS = {
    "بيثون_يبوار_ليجاسي_TYPE_تشيكينج": "python_ipware.legacy.TYPE_CHECKING",
    "بيثون_يبوار_ليجاسي_ليجاسي_ديبريكاتيون_ميساج": "python_ipware.legacy.LEGACY_DEPRECATION_MESSAGE",
    "بيثون_يبوار_موديرن_بارسيرس_TIER_LINK_LOCAL": "python_ipware.modern.parsers.TIER_LINK_LOCAL",
    "بيثون_يبوار_موديرن_بارسيرس_TIER_بريفات": "python_ipware.modern.parsers.TIER_PRIVATE",
    "بيثون_يبوار_موديرن_بارسيرس_TIER_جلوبال": "python_ipware.modern.parsers.TIER_GLOBAL",
    "بيثون_يبوار_موديرن_بارسيرس_TIER_ريجيكت": "python_ipware.modern.parsers.TIER_REJECT",
    "بيثون_يبوار_موديرن_بارسيرس_TIER_لوباك": "python_ipware.modern.parsers.TIER_LOOPBACK",
    "بيثون_يبوار_موديرن_ينجين_TIER_جلوبال": "python_ipware.modern.engine.TIER_GLOBAL",
    "بيثون_يبوار_موديرن_ينجين_TIER_ريجيكت": "python_ipware.modern.engine.TIER_REJECT",
}

IMPORT_MODULES = ['python_ipware', 'python_ipware.legacy', 'python_ipware.legacy.engine', 'python_ipware.modern.engine', 'python_ipware.modern.parsers', 'python_ipware.router']
IMPORT_CHECK = r"(?<![\w.])(?:python_ipware)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_IPWARE_HELP = [
    "# python_ipware - مكتبة python_ipware للغة APL",
]

_PYTHON_IPWARE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_ipware_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_IPWARE_CONSTS:
        return PYTHON_IPWARE_CONSTS[word]
    if word in PYTHON_IPWARE_FUNCS:
        return PYTHON_IPWARE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_IPWARE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_IPWARE_TOKEN.sub(_python_ipware_replace, text)
