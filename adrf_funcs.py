"""مولّد تلقائياً — مكتبة adrf لـ APL.

مكتبة adrf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adrf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADRF_FUNCS = {
    "ادرف_بيرميسيونس_AAND": "adrf.permissions.AAND",
    "ادرف_بيرميسيونس_AAND_يملك_بيرميسيون": "adrf.permissions.AAND.has_permission",
    "ادرف_بيرميسيونس_AAND_يملك_وبجيكت_بيرميسيون": "adrf.permissions.AAND.has_object_permission",
    "ادرف_بيرميسيونس_ANOT": "adrf.permissions.ANOT",
    "ادرف_بيرميسيونس_ANOT_يملك_بيرميسيون": "adrf.permissions.ANOT.has_permission",
    "ادرف_بيرميسيونس_ANOT_يملك_وبجيكت_بيرميسيون": "adrf.permissions.ANOT.has_object_permission",
    "ادرف_بيرميسيونس_AOR": "adrf.permissions.AOR",
    "ادرف_بيرميسيونس_AOR_يملك_بيرميسيون": "adrf.permissions.AOR.has_permission",
    "ادرف_بيرميسيونس_AOR_يملك_وبجيكت_بيرميسيون": "adrf.permissions.AOR.has_object_permission",
    "ادرف_بيرميسيونس_اسينك_أساس_بيرميسيون": "adrf.permissions.AsyncBasePermission",
    "ادرف_بيرميسيونس_اسينك_أساس_بيرميسيون_ميتا_كلاس": "adrf.permissions.AsyncBasePermissionMetaClass",
    "ادرف_بيرميسيونس_اسينك_أساس_بيرميسيون_يملك_بيرميسيون": "adrf.permissions.AsyncBasePermission.has_permission",
    "ادرف_بيرميسيونس_اسينك_أساس_بيرميسيون_يملك_وبجيكت_بيرميسيون": "adrf.permissions.AsyncBasePermission.has_object_permission",
    "ادرف_بيرميسيونس_اسينك_سينجل_لوجيك_وبيراتور_ميكسين": "adrf.permissions.AsyncSingleLogicOperatorMixin",
    "ادرف_بيرميسيونس_اسينك_سينجل_لوجيك_وبيراتور_ميكسين_جلب_اسينك_يملك_بيرم": "adrf.permissions.AsyncSingleLogicOperatorMixin.get_async_has_perm",
    "ادرف_بيرميسيونس_اسينك_سينجل_لوجيك_وبيراتور_ميكسين_جلب_اسينك_يملك_وبج_بيرم": "adrf.permissions.AsyncSingleLogicOperatorMixin.get_async_has_obj_perm",
    "ادرف_بيرميسيونس_اسينك_سينجل_وبيراند_هولدير": "adrf.permissions.AsyncSingleOperandHolder",
    "ادرف_بيرميسيونس_اسينك_لوجيك_وبيراتور_ميكسين": "adrf.permissions.AsyncLogicOperatorMixin",
    "ادرف_بيرميسيونس_اسينك_لوجيك_وبيراتور_ميكسين_جلب_اسينك_يملك_بيرم": "adrf.permissions.AsyncLogicOperatorMixin.get_async_has_perm",
    "ادرف_بيرميسيونس_اسينك_لوجيك_وبيراتور_ميكسين_جلب_اسينك_يملك_وبج_بيرم": "adrf.permissions.AsyncLogicOperatorMixin.get_async_has_obj_perm",
    "ادرف_بيرميسيونس_اسينك_وبيراند_هولدير": "adrf.permissions.AsyncOperandHolder",
    "ادرف_بيرميسيونس_اسينك_وبيراند_هولدير_ميكسين": "adrf.permissions.AsyncOperandHolderMixin",
    "ادرف_بيرميسيونس_تري_كونفيرت_وبيراتور": "adrf.permissions.try_convert_operator",
    "ادرف_بيرميسيونس_هل_اسينك_بيرم_وبيراتور": "adrf.permissions.is_async_perm_operator",
    "ادرف_بيرميسيونس_هل_بيرم_وبيراتور": "adrf.permissions.is_perm_operator",
    "ادرف_ريكويستس_اسينك_ريكويست": "adrf.requests.AsyncRequest",
    "ادرف_سيرياليزيرس_أساس_سيرياليزير": "adrf.serializers.BaseSerializer",
    "ادرف_سيرياليزيرس_أساس_سيرياليزير_اتو_ريبريسينتاتيون": "adrf.serializers.BaseSerializer.ato_representation",
    "ادرف_سيرياليزيرس_أساس_سيرياليزير_اجيت_اتريبوت": "adrf.serializers.BaseSerializer.aget_attribute",
    "ادرف_سيرياليزيرس_أساس_سيرياليزير_اساف": "adrf.serializers.BaseSerializer.asave",
    "ادرف_سيرياليزيرس_أساس_سيرياليزير_اكريت": "adrf.serializers.BaseSerializer.acreate",
    "ادرف_سيرياليزيرس_أساس_سيرياليزير_اوبدات": "adrf.serializers.BaseSerializer.aupdate",
    "ادرف_سيرياليزيرس_أساس_سيرياليزير_كثير_ينيت": "adrf.serializers.BaseSerializer.many_init",
    "ادرف_سيرياليزيرس_سيرياليزير": "adrf.serializers.Serializer",
    "ادرف_سيرياليزيرس_سيرياليزير_اتو_ريبريسينتاتيون": "adrf.serializers.Serializer.ato_representation",
    "ادرف_سيرياليزيرس_قائمة_سيرياليزير": "adrf.serializers.ListSerializer",
    "ادرف_سيرياليزيرس_قائمة_سيرياليزير_اتو_ريبريسينتاتيون": "adrf.serializers.ListSerializer.ato_representation",
    "ادرف_سيرياليزيرس_قائمة_سيرياليزير_اساف": "adrf.serializers.ListSerializer.asave",
    "ادرف_سيرياليزيرس_قائمة_سيرياليزير_اكريت": "adrf.serializers.ListSerializer.acreate",
    "ادرف_سيرياليزيرس_قائمة_سيرياليزير_اوبدات": "adrf.serializers.ListSerializer.aupdate",
    "ادرف_سيرياليزيرس_موديل_سيرياليزير": "adrf.serializers.ModelSerializer",
    "ادرف_سيرياليزيرس_موديل_سيرياليزير_اكريت": "adrf.serializers.ModelSerializer.acreate",
    "ادرف_سيرياليزيرس_موديل_سيرياليزير_اوبدات": "adrf.serializers.ModelSerializer.aupdate",
    "ادرف_سيرياليزيرس_موديل_سيرياليزير_بويلد_بروبيرتي_فيلد": "adrf.serializers.ModelSerializer.build_property_field",
    "ادرف_فيلدس_H_ستور_فيلد": "adrf.fields.HStoreField",
    "ادرف_فيلدس_IP_ادريس_فيلد": "adrf.fields.IPAddressField",
    "ادرف_فيلدس_JSON_فيلد": "adrf.fields.JSONField",
    "ادرف_فيلدس_URL_فيلد": "adrf.fields.URLField",
    "ادرف_فيلدس_UUID_فيلد": "adrf.fields.UUIDField",
    "ادرف_فيلدس_اسينك_فيلد_ميكسين": "adrf.fields.AsyncFieldMixin",
    "ادرف_فيلدس_اسينك_فيلد_ميكسين_اتو_ريبريسينتاتيون": "adrf.fields.AsyncFieldMixin.ato_representation",
    "ادرف_فيلدس_اقرأ_فقط_فيلد": "adrf.fields.ReadOnlyField",
    "ادرف_فيلدس_بولين_فيلد": "adrf.fields.BooleanField",
    "ادرف_فيلدس_بيج_ينتيجير_فيلد": "adrf.fields.BigIntegerField",
    "ادرف_فيلدس_تاريخ_فيلد": "adrf.fields.DateField",
    "ادرف_فيلدس_تاريخ_وقت_فيلد": "adrf.fields.DateTimeField",
    "ادرف_فيلدس_تشويك_فيلد": "adrf.fields.ChoiceField",
    "ادرف_فيلدس_حرف_فيلد": "adrf.fields.CharField",
    "ادرف_فيلدس_دوراتيون_فيلد": "adrf.fields.DurationField",
    "ادرف_فيلدس_ديسيمال_فيلد": "adrf.fields.DecimalField",
    "ادرف_فيلدس_ريجيكس_فيلد": "adrf.fields.RegexField",
    "ادرف_فيلدس_سلوج_فيلد": "adrf.fields.SlugField",
    "ادرف_فيلدس_سيرياليزير_ميثود_فيلد": "adrf.fields.SerializerMethodField",
    "ادرف_فيلدس_سيرياليزير_ميثود_فيلد_اتو_ريبريسينتاتيون": "adrf.fields.SerializerMethodField.ato_representation",
    "ادرف_فيلدس_عشري_فيلد": "adrf.fields.FloatField",
    "ادرف_فيلدس_فيلد": "adrf.fields.Field",
    "ادرف_فيلدس_قائمة_فيلد": "adrf.fields.ListField",
    "ادرف_فيلدس_قاموس_فيلد": "adrf.fields.DictField",
    "ادرف_فيلدس_ملف_فيلد": "adrf.fields.FileField",
    "ادرف_فيلدس_ملف_مسار_فيلد": "adrf.fields.FilePathField",
    "ادرف_فيلدس_موديل_فيلد": "adrf.fields.ModelField",
    "ادرف_فيلدس_مولتيبل_تشويك_فيلد": "adrf.fields.MultipleChoiceField",
    "ادرف_فيلدس_هيدين_فيلد": "adrf.fields.HiddenField",
    "ادرف_فيلدس_وقت_فيلد": "adrf.fields.TimeField",
    "ادرف_فيلدس_يماج_فيلد": "adrf.fields.ImageField",
    "ادرف_فيلدس_يميل_فيلد": "adrf.fields.EmailField",
    "ادرف_فيلدس_ينتيجير_فيلد": "adrf.fields.IntegerField",
    "ادرف_ميكسينس_إنشاء_موديل_ميكسين": "adrf.mixins.CreateModelMixin",
    "ادرف_ميكسينس_إنشاء_موديل_ميكسين_اكريت": "adrf.mixins.CreateModelMixin.acreate",
    "ادرف_ميكسينس_إنشاء_موديل_ميكسين_بيرفورم_اكريت": "adrf.mixins.CreateModelMixin.perform_acreate",
    "ادرف_ميكسينس_جلب_بيانات": "adrf.mixins.get_data",
    "ادرف_ميكسينس_حدّث_موديل_ميكسين": "adrf.mixins.UpdateModelMixin",
    "ادرف_ميكسينس_حدّث_موديل_ميكسين_اوبدات": "adrf.mixins.UpdateModelMixin.aupdate",
    "ادرف_ميكسينس_حدّث_موديل_ميكسين_بارتيال_اوبدات": "adrf.mixins.UpdateModelMixin.partial_aupdate",
    "ادرف_ميكسينس_حدّث_موديل_ميكسين_بيرفورم_اوبدات": "adrf.mixins.UpdateModelMixin.perform_aupdate",
    "ادرف_ميكسينس_ديستروي_موديل_ميكسين": "adrf.mixins.DestroyModelMixin",
    "ادرف_ميكسينس_ديستروي_موديل_ميكسين_اديستروي": "adrf.mixins.DestroyModelMixin.adestroy",
    "ادرف_ميكسينس_ديستروي_موديل_ميكسين_بيرفورم_اديستروي": "adrf.mixins.DestroyModelMixin.perform_adestroy",
    "ادرف_ميكسينس_ريتريف_موديل_ميكسين": "adrf.mixins.RetrieveModelMixin",
    "ادرف_ميكسينس_ريتريف_موديل_ميكسين_اريتريف": "adrf.mixins.RetrieveModelMixin.aretrieve",
    "ادرف_ميكسينس_قائمة_موديل_ميكسين": "adrf.mixins.ListModelMixin",
    "ادرف_ميكسينس_قائمة_موديل_ميكسين_اليست": "adrf.mixins.ListModelMixin.alist",
    "ادرف_وتيلس_جيتميمبيرس": "adrf.utils.getmembers",
}

ADRF_CONSTS = {
}

IMPORT_MODULES = ['adrf', 'adrf.fields', 'adrf.mixins', 'adrf.permissions', 'adrf.requests', 'adrf.serializers', 'adrf.utils']
IMPORT_CHECK = r"(?<![\w.])(?:adrf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADRF_HELP = [
    "# adrf - مكتبة adrf للغة APL",
]

_ADRF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adrf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADRF_CONSTS:
        return ADRF_CONSTS[word]
    if word in ADRF_FUNCS:
        return ADRF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADRF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADRF_TOKEN.sub(_adrf_replace, text)
