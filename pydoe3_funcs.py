"""مولّد تلقائياً — مكتبة pydoe3 لـ APL.

مكتبة pyDOE3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyDOE3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDOE3_FUNCS = {
    "بي_DOE_3_بويلد_ريجريسيون_ماتريكس_بويلد_ريجريسيون_ماتريكس": "pyDOE3.build_regression_matrix.build_regression_matrix",
    "بي_DOE_3_بويلد_ريجريسيون_ماتريكس_جريب": "pyDOE3.build_regression_matrix.grep",
    "بي_DOE_3_جريد_ديسيجنس_دوي_سوخاريف_سوخاريف_جريد": "pyDOE3.grid_designs.doe_sukharev.sukharev_grid",
    "بي_DOE_3_دوي_اتحاد_اتحاد": "pyDOE3.doe_union.union",
    "بي_DOE_3_دوي_بلاكيت_بورمان_بديسيجن": "pyDOE3.doe_plackett_burman.pbdesign",
    "بي_DOE_3_دوي_بوكس_بيهنكين_بديسيجن": "pyDOE3.doe_box_behnken.bbdesign",
    "بي_DOE_3_دوي_تاجوتشي_تاجوتشي_ديسيجن": "pyDOE3.doe_taguchi.taguchi_design",
    "بي_DOE_3_دوي_تاجوتشي_تاجوتشي_وبجيكتيف": "pyDOE3.doe_taguchi.TaguchiObjective",
    "بي_DOE_3_دوي_تاجوتشي_جلب_ورثوجونال_اري": "pyDOE3.doe_taguchi.get_orthogonal_array",
    "بي_DOE_3_دوي_تاجوتشي_قائمة_ورثوجونال_اريس": "pyDOE3.doe_taguchi.list_orthogonal_arrays",
    "بي_DOE_3_دوي_تاجوتشي_كومبوت_سنر": "pyDOE3.doe_taguchi.compute_snr",
    "بي_DOE_3_دوي_جسد_جسد": "pyDOE3.doe_gsd.gsd",
    "بي_DOE_3_دوي_دويهليرت_دويهليرت_سيمبليكس_ديسيجن": "pyDOE3.doe_doehlert.doehlert_simplex_design",
    "بي_DOE_3_دوي_دويهليرت_دويهليرت_شيل_ديسيجن": "pyDOE3.doe_doehlert.doehlert_shell_design",
    "بي_DOE_3_دوي_رانك_1_رانك_1_لاتيك": "pyDOE3.doe_rank1.rank1_lattice",
    "بي_DOE_3_دوي_سالتيلي_سالتيلي_سامبلينج": "pyDOE3.doe_saltelli.saltelli_sampling",
    "بي_DOE_3_دوي_ستار_ستار": "pyDOE3.doe_star.star",
    "بي_DOE_3_دوي_سوبول_سوبول_تسلسل": "pyDOE3.doe_sobol.sobol_sequence",
    "بي_DOE_3_دوي_عشوائي_ك_مينس_عشوائي_ك_مينس": "pyDOE3.doe_random_k_means.random_k_means",
    "بي_DOE_3_دوي_عشوائي_ونيفورم_عشوائي_ونيفورم": "pyDOE3.doe_random_uniform.random_uniform",
    "بي_DOE_3_دوي_فاكتوريال_الياس_فيكتور_ينديسيس": "pyDOE3.doe_factorial.alias_vector_indices",
    "بي_DOE_3_دوي_فاكتوريال_ف_2_ن": "pyDOE3.doe_factorial.ff2n",
    "بي_DOE_3_دوي_فاكتوريال_فاليدات_جينيراتور": "pyDOE3.doe_factorial.validate_generator",
    "بي_DOE_3_دوي_فاكتوريال_فراكفاكت": "pyDOE3.doe_factorial.fracfact",
    "بي_DOE_3_دوي_فاكتوريال_فراكفاكت_الياسينج": "pyDOE3.doe_factorial.fracfact_aliasing",
    "بي_DOE_3_دوي_فاكتوريال_فراكفاكت_حسب_ريس": "pyDOE3.doe_factorial.fracfact_by_res",
    "بي_DOE_3_دوي_فاكتوريال_فراكفاكت_وبت": "pyDOE3.doe_factorial.fracfact_opt",
    "بي_DOE_3_دوي_فاكتوريال_فولفاكت": "pyDOE3.doe_factorial.fullfact",
    "بي_DOE_3_دوي_فانيلا_موريس_موريس_سامبلينج": "pyDOE3.doe_vanilla_morris.morris_sampling",
    "بي_DOE_3_دوي_فولد_فولد": "pyDOE3.doe_fold.fold",
    "بي_DOE_3_دوي_كرانلي_باتيرسون_شيفت_كرانلي_باتيرسون_شيفت": "pyDOE3.doe_cranley_patterson_shift.cranley_patterson_shift",
    "بي_DOE_3_دوي_كرر_سينتير_كرر_سينتير": "pyDOE3.doe_repeat_center.repeat_center",
    "بي_DOE_3_دوي_كوروبوف_كوروبوف_تسلسل": "pyDOE3.doe_korobov.korobov_sequence",
    "بي_DOE_3_دوي_كومبوسيت_كديسيجن": "pyDOE3.doe_composite.ccdesign",
    "بي_DOE_3_دوي_لهس_لهس": "pyDOE3.doe_lhs.lhs",
    "بي_DOE_3_دوي_هالتون_التالي_بريميس": "pyDOE3.doe_halton.next_primes",
    "بي_DOE_3_دوي_هالتون_فان_دير_كوربوت": "pyDOE3.doe_halton.van_der_corput",
    "بي_DOE_3_دوي_هالتون_هالتون_تسلسل": "pyDOE3.doe_halton.halton_sequence",
    "بي_DOE_3_دوي_هالتون_هل_بريم": "pyDOE3.doe_halton.is_prime",
    "بي_DOE_3_دوي_وبتيمال_الجوريثمس_ديتماكس": "pyDOE3.doe_optimal.algorithms.detmax",
    "بي_DOE_3_دوي_وبتيمال_الجوريثمس_سيكوينتيال_ديكسترا": "pyDOE3.doe_optimal.algorithms.sequential_dykstra",
    "بي_DOE_3_دوي_وبتيمال_الجوريثمس_سيمبل_يكستشانج_وين_ميتشيل": "pyDOE3.doe_optimal.algorithms.simple_exchange_wynn_mitchell",
    "بي_DOE_3_دوي_وبتيمال_الجوريثمس_فيدوروف": "pyDOE3.doe_optimal.algorithms.fedorov",
    "بي_DOE_3_دوي_وبتيمال_الجوريثمس_موديفيد_فيدوروف": "pyDOE3.doe_optimal.algorithms.modified_fedorov",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_ا_وبتيماليتي": "pyDOE3.doe_optimal.criterion.a_optimality",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_ت_وبتيماليتي": "pyDOE3.doe_optimal.criterion.t_optimality",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_ج_وبتيماليتي": "pyDOE3.doe_optimal.criterion.g_optimality",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_د_وبتيماليتي": "pyDOE3.doe_optimal.criterion.d_optimality",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_ريجولاريزيد_ينف": "pyDOE3.doe_optimal.criterion.regularized_inv",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_س_وبتيماليتي": "pyDOE3.doe_optimal.criterion.s_optimality",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_ف_وبتيماليتي": "pyDOE3.doe_optimal.criterion.v_optimality",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_ك_وبتيماليتي": "pyDOE3.doe_optimal.criterion.c_optimality",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_ي_بريد_فاريانك": "pyDOE3.doe_optimal.criterion.i_pred_variance",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_ي_وبتيماليتي": "pyDOE3.doe_optimal.criterion.e_optimality",
    "بي_DOE_3_دوي_وبتيمال_كريتيريون_ي_وبتيماليتي_2": "pyDOE3.doe_optimal.criterion.i_optimality",
    "بي_DOE_3_دوي_وبتيمال_موديل_بويلد_ديسيجن_ماتريكس": "pyDOE3.doe_optimal.model.build_design_matrix",
    "بي_DOE_3_دوي_وبتيمال_موديل_بويلد_ونيفورم_مومينت_ماتريكس": "pyDOE3.doe_optimal.model.build_uniform_moment_matrix",
    "بي_DOE_3_دوي_وبتيمال_موديل_جينيرات_كانديدات_ضبط": "pyDOE3.doe_optimal.model.generate_candidate_set",
    "بي_DOE_3_دوي_وبتيمال_وبتيمال_وبتيمال_ديسيجن": "pyDOE3.doe_optimal.optimal.optimal_design",
    "بي_DOE_3_دوي_وبتيمال_وتيلس_كريتيريون_قيمة": "pyDOE3.doe_optimal.utils.criterion_value",
    "بي_DOE_3_دوي_وبتيمال_وتيلس_ينفورماتيون_ماتريكس": "pyDOE3.doe_optimal.utils.information_matrix",
    "بي_DOE_3_دوي_وبتيمال_يفيسينسي_ا_يفيسينسي": "pyDOE3.doe_optimal.efficiency.a_efficiency",
    "بي_DOE_3_دوي_وبتيمال_يفيسينسي_د_يفيسينسي": "pyDOE3.doe_optimal.efficiency.d_efficiency",
    "بي_DOE_3_وتيلس_سكال_سامبليس": "pyDOE3.utils.scale_samples",
}

PYDOE3_CONSTS = {
}

IMPORT_MODULES = ['pyDOE3', 'pyDOE3.build_regression_matrix', 'pyDOE3.doe_box_behnken', 'pyDOE3.doe_composite', 'pyDOE3.doe_cranley_patterson_shift', 'pyDOE3.doe_doehlert', 'pyDOE3.doe_factorial', 'pyDOE3.doe_fold', 'pyDOE3.doe_gsd', 'pyDOE3.doe_halton', 'pyDOE3.doe_korobov', 'pyDOE3.doe_lhs', 'pyDOE3.doe_optimal.algorithms', 'pyDOE3.doe_optimal.criterion', 'pyDOE3.doe_optimal.efficiency', 'pyDOE3.doe_optimal.model', 'pyDOE3.doe_optimal.optimal', 'pyDOE3.doe_optimal.utils', 'pyDOE3.doe_plackett_burman', 'pyDOE3.doe_random_k_means', 'pyDOE3.doe_random_uniform', 'pyDOE3.doe_rank1', 'pyDOE3.doe_repeat_center', 'pyDOE3.doe_saltelli', 'pyDOE3.doe_sobol', 'pyDOE3.doe_sparse_grid', 'pyDOE3.doe_star', 'pyDOE3.doe_taguchi', 'pyDOE3.doe_union', 'pyDOE3.doe_vanilla_morris', 'pyDOE3.grid_designs.doe_sukharev', 'pyDOE3.utils', 'pyDOE3.var_regression_matrix']
IMPORT_CHECK = r"(?<![\w.])(?:pyDOE3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDOE3_HELP = [
    "# pydoe3 - مكتبة pyDOE3 للغة APL",
]

_PYDOE3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydoe3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDOE3_CONSTS:
        return PYDOE3_CONSTS[word]
    if word in PYDOE3_FUNCS:
        return PYDOE3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDOE3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDOE3_TOKEN.sub(_pydoe3_replace, text)
