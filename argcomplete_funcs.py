"""مولّد تلقائياً — مكتبة argcomplete لـ APL.

مكتبة argcomplete للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية argcomplete، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARGCOMPLETE_FUNCS = {
    "ارجكومبليت_سكريبتس_ريجيستير_بيثون_ارجكومبليت_مين": "argcomplete.scripts.register_python_argcomplete.main",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_أضف_زش_سيستيم_دير_إلى_فباث_فور_وسير": "argcomplete.scripts.activate_global_python_argcomplete.add_zsh_system_dir_to_fpath_for_user",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_ألحق_إلى_إعداد_ملف": "argcomplete.scripts.activate_global_python_argcomplete.append_to_config_file",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_جلب_اكتيفاتور_دير": "argcomplete.scripts.activate_global_python_argcomplete.get_activator_dir",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_جلب_اكتيفاتور_مسار": "argcomplete.scripts.activate_global_python_argcomplete.get_activator_path",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_جلب_باش_سيستيم_دير": "argcomplete.scripts.activate_global_python_argcomplete.get_bash_system_dir",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_جلب_زش_سيستيم_دير": "argcomplete.scripts.activate_global_python_argcomplete.get_zsh_system_dir",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_جلب_كونسينت": "argcomplete.scripts.activate_global_python_argcomplete.get_consent",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_جلب_لوكال_دير": "argcomplete.scripts.activate_global_python_argcomplete.get_local_dir",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_لينك_باش_وسير_ركفيل": "argcomplete.scripts.activate_global_python_argcomplete.link_bash_user_rcfile",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_لينك_زش_وسير_ركفيل": "argcomplete.scripts.activate_global_python_argcomplete.link_zsh_user_rcfile",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_لينك_وسير_ركفيليس": "argcomplete.scripts.activate_global_python_argcomplete.link_user_rcfiles",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_مين": "argcomplete.scripts.activate_global_python_argcomplete.main",
    "ارجكومبليت_سكريبتس_فعّل_جلوبال_بيثون_ارجكومبليت_ينستال_إلى_ديستيناتيون": "argcomplete.scripts.activate_global_python_argcomplete.install_to_destination",
    "ارجكومبليت_شيل_ينتيجراتيون_شيلكود": "argcomplete.shell_integration.shellcode",
    "ارجكومبليت_فينديرس_افتراضي_فاليداتور": "argcomplete.finders.default_validator",
    "ارجكومبليت_فينديرس_كومبليتيون_فيندير": "argcomplete.finders.CompletionFinder",
    "ارجكومبليت_فينديرس_كومبليتيون_فيندير_جلب_ديسبلي_كومبليتيونس": "argcomplete.finders.CompletionFinder.get_display_completions",
    "ارجكومبليت_فينديرس_كومبليتيون_فيندير_رل_كومبليت": "argcomplete.finders.CompletionFinder.rl_complete",
    "ارجكومبليت_فينديرس_كومبليتيون_فيندير_صفّي_كومبليتيونس": "argcomplete.finders.CompletionFinder.filter_completions",
    "ارجكومبليت_فينديرس_كومبليتيون_فيندير_كوت_كومبليتيونس": "argcomplete.finders.CompletionFinder.quote_completions",
    "ارجكومبليت_فينديرس_كومبليتيون_فيندير_كوليكت_كومبليتيونس": "argcomplete.finders.CompletionFinder.collect_completions",
    "ارجكومبليت_فينديرس_يكسكلوسيف_كومبليتيون_فيندير": "argcomplete.finders.ExclusiveCompletionFinder",
    "ارجكومبليت_كومبليتيرس_أساس_كومبليتير": "argcomplete.completers.BaseCompleter",
    "ارجكومبليت_كومبليتيرس_تشويسيس_كومبليتير": "argcomplete.completers.ChoicesCompleter",
    "ارجكومبليت_كومبليتيرس_ديريكتوريس_كومبليتير": "argcomplete.completers.DirectoriesCompleter",
    "ارجكومبليت_كومبليتيرس_سوبريس_كومبليتير": "argcomplete.completers.SuppressCompleter",
    "ارجكومبليت_كومبليتيرس_سوبريس_كومبليتير_سوبريس": "argcomplete.completers.SuppressCompleter.suppress",
    "ارجكومبليت_كومبليتيرس_فيليس_كومبليتير": "argcomplete.completers.FilesCompleter",
    "ارجكومبليت_ليكسيرس_قسّم_سطر": "argcomplete.lexers.split_line",
    "ارجكومبليت_يكسيبتيونس_ارجكومبليت_استثناء": "argcomplete.exceptions.ArgcompleteException",
    "ارجكومبليت_يو_ديبوج": "argcomplete.io.debug",
    "ارجكومبليت_يو_موت_ستداوت": "argcomplete.io.mute_stdout",
    "ارجكومبليت_يو_موت_ستدير": "argcomplete.io.mute_stderr",
    "ارجكومبليت_يو_وارن": "argcomplete.io.warn",
}

ARGCOMPLETE_CONSTS = {
}

IMPORT_MODULES = ['argcomplete', 'argcomplete.completers', 'argcomplete.exceptions', 'argcomplete.finders', 'argcomplete.io', 'argcomplete.lexers', 'argcomplete.scripts.activate_global_python_argcomplete', 'argcomplete.scripts.register_python_argcomplete', 'argcomplete.shell_integration']
IMPORT_CHECK = r"(?<![\w.])(?:argcomplete)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARGCOMPLETE_HELP = [
    "# argcomplete - مكتبة argcomplete للغة APL",
]

_ARGCOMPLETE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _argcomplete_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARGCOMPLETE_CONSTS:
        return ARGCOMPLETE_CONSTS[word]
    if word in ARGCOMPLETE_FUNCS:
        return ARGCOMPLETE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARGCOMPLETE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARGCOMPLETE_TOKEN.sub(_argcomplete_replace, text)
