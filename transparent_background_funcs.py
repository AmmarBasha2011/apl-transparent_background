"""مولّد تلقائياً — مكتبة transparent_background لـ APL.

مكتبة transparent_background للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية transparent_background، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRANSPARENT_BACKGROUND_FUNCS = {
    "ترانسبارينت_باكجراوند_وتيلس_بارس_ارجس": "transparent_background.utils.parse_args",
    "ترانسبارينت_باكجراوند_وتيلس_توتينسور": "transparent_background.utils.totensor",
    "ترانسبارينت_باكجراوند_وتيلس_تونومبي": "transparent_background.utils.tonumpy",
    "ترانسبارينت_باكجراوند_وتيلس_جلب_باكيند": "transparent_background.utils.get_backend",
    "ترانسبارينت_باكجراوند_وتيلس_جلب_فورمات": "transparent_background.utils.get_format",
    "ترانسبارينت_باكجراوند_وتيلس_حمّل_إعداد": "transparent_background.utils.load_config",
    "ترانسبارينت_باكجراوند_وتيلس_دونلود_اند_فك_الضم": "transparent_background.utils.download_and_unzip",
    "ترانسبارينت_باكجراوند_وتيلس_ديناميك_ريسيز": "transparent_background.utils.dynamic_resize",
    "ترانسبارينت_باكجراوند_وتيلس_ديناميك_ريسيز_ا": "transparent_background.utils.dynamic_resize_a",
    "ترانسبارينت_باكجراوند_وتيلس_ديناميك_ريسيز_ا_ابلي": "transparent_background.utils.dynamic_resize_a.apply",
    "ترانسبارينت_باكجراوند_وتيلس_ديناميك_ريسيز_ا_جلب_ترانسفورم_ينيت_ارجس_ناميس": "transparent_background.utils.dynamic_resize_a.get_transform_init_args_names",
    "ترانسبارينت_باكجراوند_وتيلس_رتّب": "transparent_background.utils.sort",
    "ترانسبارينت_باكجراوند_وتيلس_ستاتيك_ريسيز": "transparent_background.utils.static_resize",
    "ترانسبارينت_باكجراوند_وتيلس_فيديو_لودير": "transparent_background.utils.VideoLoader",
    "ترانسبارينت_باكجراوند_وتيلس_نورماليز": "transparent_background.utils.normalize",
    "ترانسبارينت_باكجراوند_وتيلس_ويبكام_لودير": "transparent_background.utils.WebcamLoader",
    "ترانسبارينت_باكجراوند_وتيلس_ويبكام_لودير_حدّث": "transparent_background.utils.WebcamLoader.update",
    "ترانسبارينت_باكجراوند_وتيلس_يماج_لودير": "transparent_background.utils.ImageLoader",
    "ترانسبارينت_باكجراوند_ين_S_بي_ري_نيت_ين_S_بي_ري_نيت": "transparent_background.InSPyReNet.InSPyReNet",
    "ترانسبارينت_باكجراوند_ين_S_بي_ري_نيت_ين_S_بي_ري_نيت_إلى": "transparent_background.InSPyReNet.InSPyReNet.to",
    "ترانسبارينت_باكجراوند_ين_S_بي_ري_نيت_ين_S_بي_ري_نيت_سوين_B": "transparent_background.InSPyReNet.InSPyReNet_SwinB",
    "ترانسبارينت_باكجراوند_ين_S_بي_ري_نيت_ين_S_بي_ري_نيت_فوروارد_ينسبير": "transparent_background.InSPyReNet.InSPyReNet.forward_inspyre",
    "ترانسبارينت_باكجراوند_ين_S_بي_ري_نيت_ين_S_بي_ري_نيت_فوروارد_ينفيرينك": "transparent_background.InSPyReNet.InSPyReNet.forward_inference",
    "ترانسبارينت_باكجراوند_ين_S_بي_ري_نيت_ين_S_بي_ري_نيت_كودا": "transparent_background.InSPyReNet.InSPyReNet.cuda",
    "ترانسبارينت_باكجراوند_ين_S_بي_ري_نيت_ين_S_بي_ري_نيت_يفال": "transparent_background.InSPyReNet.InSPyReNet.eval",
}

TRANSPARENT_BACKGROUND_CONSTS = {
}

IMPORT_MODULES = ['transparent_background', 'transparent_background.InSPyReNet', 'transparent_background.Remover', 'transparent_background.gui', 'transparent_background.utils']
IMPORT_CHECK = r"(?<![\w.])(?:transparent_background)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRANSPARENT_BACKGROUND_HELP = [
    "# transparent_background - مكتبة transparent_background للغة APL",
]

_TRANSPARENT_BACKGROUND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _transparent_background_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRANSPARENT_BACKGROUND_CONSTS:
        return TRANSPARENT_BACKGROUND_CONSTS[word]
    if word in TRANSPARENT_BACKGROUND_FUNCS:
        return TRANSPARENT_BACKGROUND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRANSPARENT_BACKGROUND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRANSPARENT_BACKGROUND_TOKEN.sub(_transparent_background_replace, text)
