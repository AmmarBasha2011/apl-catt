"""مولّد تلقائياً — مكتبة catt لـ APL.

مكتبة catt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية catt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CATT_FUNCS = {
    "كات_ابي_ديسكوفير": "catt.api.discover",
    "كات_ابي_كات_ديفيك": "catt.api.CattDevice",
    "كات_ابي_كات_ديفيك_إيقاف": "catt.api.CattDevice.stop",
    "كات_ابي_كات_ديفيك_ابحث": "catt.api.CattDevice.seek",
    "كات_ابي_كات_ديفيك_باوس": "catt.api.CattDevice.pause",
    "كات_ابي_كات_ديفيك_بلي": "catt.api.CattDevice.play",
    "كات_ابي_كات_ديفيك_بلي_ورل": "catt.api.CattDevice.play_url",
    "كات_ابي_كات_ديفيك_ريويند": "catt.api.CattDevice.rewind",
    "كات_ابي_كات_ديفيك_فود": "catt.api.CattDevice.ffwd",
    "كات_ابي_كات_ديفيك_فولوم": "catt.api.CattDevice.volume",
    "كات_ابي_كات_ديفيك_فولوميدون": "catt.api.CattDevice.volumedown",
    "كات_ابي_كات_ديفيك_فولوميموت": "catt.api.CattDevice.volumemute",
    "كات_ابي_كات_ديفيك_فولوميوب": "catt.api.CattDevice.volumeup",
    "كات_تدفق_معلومات_تدفق_معلومات": "catt.stream_info.StreamInfo",
    "كات_تدفق_معلومات_تدفق_معلومات_ضبط_بليليست_ينتري": "catt.stream_info.StreamInfo.set_playlist_entry",
    "كات_خطأ_API_خطأ": "catt.error.APIError",
    "كات_خطأ_اب_سيليكتيون_خطأ": "catt.error.AppSelectionError",
    "كات_خطأ_بليليست_خطأ": "catt.error.PlaylistError",
    "كات_خطأ_حالة_ملف_خطأ": "catt.error.StateFileError",
    "كات_خطأ_سوبتيتليس_خطأ": "catt.error.SubtitlesError",
    "كات_خطأ_فورمات_خطأ": "catt.error.FormatError",
    "كات_خطأ_كات_خطأ": "catt.error.CattError",
    "كات_خطأ_كات_وسير_خطأ": "catt.error.CattUserError",
    "كات_خطأ_كاست_خطأ": "catt.error.CastError",
    "كات_خطأ_كلي_خطأ": "catt.error.CliError",
    "كات_خطأ_كونترولير_خطأ": "catt.error.ControllerError",
    "كات_خطأ_ليستينير_خطأ": "catt.error.ListenerError",
    "كات_خطأ_يكستراكتيون_خطأ": "catt.error.ExtractionError",
    "كات_ديسكوفيري_جلب_كاست": "catt.discovery.get_cast",
    "كات_ديسكوفيري_جلب_كاست_ويث_اسم": "catt.discovery.get_cast_with_name",
    "كات_ديسكوفيري_جلب_كاست_ويث_يب": "catt.discovery.get_cast_with_ip",
    "كات_ديسكوفيري_جلب_كاست_ينفوس": "catt.discovery.get_cast_infos",
    "كات_ديسكوفيري_جلب_كاستس": "catt.discovery.get_casts",
    "كات_ديسكوفيري_كاست_يب_يكسيستس": "catt.discovery.cast_ip_exists",
    "كات_سوبس_معلومات_سوبس_معلومات": "catt.subs_info.SubsInfo",
    "كات_كلي_إنشاء_سيرفير_ثريد": "catt.cli.create_server_thread",
    "كات_كلي_بروسيس_ديفيك": "catt.cli.process_device",
    "كات_كلي_بروسيس_سوبتيتليس": "catt.cli.process_subtitles",
    "كات_كلي_بروسيس_مسار": "catt.cli.process_path",
    "كات_كلي_بروسيس_ورل": "catt.cli.process_url",
    "كات_كلي_جلب_إعداد_اس_قاموس": "catt.cli.get_config_as_dict",
    "كات_كلي_جلب_الياس_فروم_إعداد": "catt.cli.get_alias_from_config",
    "كات_كلي_جلب_ديفيك_فروم_سيتينجس": "catt.cli.get_device_from_settings",
    "كات_كلي_ريدكونفيج": "catt.cli.readconfig",
    "كات_كلي_فيل_يف_نو_يب": "catt.cli.fail_if_no_ip",
    "كات_كلي_كات_وقت_بارام_نوع": "catt.cli.CattTimeParamType",
    "كات_كلي_كات_وقت_بارام_نوع_كونفيرت": "catt.cli.CattTimeParamType.convert",
    "كات_كلي_مين": "catt.cli.main",
    "كات_كلي_وريتيكونفيج": "catt.cli.writeconfig",
    "كات_كلي_يتدل_وبت_بارام_نوع": "catt.cli.YtdlOptParamType",
    "كات_كلي_يتدل_وبت_بارام_نوع_كونفيرت": "catt.cli.YtdlOptParamType.convert",
    "كات_كونتروليرس_اب": "catt.controllers.App",
    "كات_كونتروليرس_افتراضي_كاست_كونترولير": "catt.controllers.DefaultCastController",
    "كات_كونتروليرس_افتراضي_كاست_كونترولير_بلي_ميديا_ورل": "catt.controllers.DefaultCastController.play_media_url",
    "كات_كونتروليرس_افتراضي_كاست_كونترولير_ريستور": "catt.controllers.DefaultCastController.restore",
    "كات_كونتروليرس_بليباك_أساس_ميكسين": "catt.controllers.PlaybackBaseMixin",
    "كات_كونتروليرس_بليباك_أساس_ميكسين_انتظار_فور": "catt.controllers.PlaybackBaseMixin.wait_for",
    "كات_كونتروليرس_بليباك_أساس_ميكسين_بلي_بليليست": "catt.controllers.PlaybackBaseMixin.play_playlist",
    "كات_كونتروليرس_بليباك_أساس_ميكسين_بلي_ميديا_ورل": "catt.controllers.PlaybackBaseMixin.play_media_url",
    "كات_كونتروليرس_بليباك_أساس_ميكسين_بلي_ميديا_يد": "catt.controllers.PlaybackBaseMixin.play_media_id",
    "كات_كونتروليرس_بليباك_أساس_ميكسين_ريستور": "catt.controllers.PlaybackBaseMixin.restore",
    "كات_كونتروليرس_جلب_اب": "catt.controllers.get_app",
    "كات_كونتروليرس_جلب_كونترولير": "catt.controllers.get_controller",
    "كات_كونتروليرس_حالة_نمط": "catt.controllers.StateMode",
    "كات_كونتروليرس_داش_كاست_كونترولير": "catt.controllers.DashCastController",
    "كات_كونتروليرس_داش_كاست_كونترولير_بريب_اب": "catt.controllers.DashCastController.prep_app",
    "كات_كونتروليرس_داش_كاست_كونترولير_حمّل_ورل": "catt.controllers.DashCastController.load_url",
    "كات_كونتروليرس_سيتوب_كاست": "catt.controllers.setup_cast",
    "كات_كونتروليرس_سيمبل_ليستينير": "catt.controllers.SimpleListener",
    "كات_كونتروليرس_سيمبل_ليستينير_بلوك_ونتيل_ستاتوس_ريسيفيد": "catt.controllers.SimpleListener.block_until_status_received",
    "كات_كونتروليرس_سيمبل_ليستينير_جديد_ميديا_ستاتوس": "catt.controllers.SimpleListener.new_media_status",
    "كات_كونتروليرس_سيمبل_ليستينير_حمّل_ميديا_فيليد": "catt.controllers.SimpleListener.load_media_failed",
    "كات_كونتروليرس_كات_ستور": "catt.controllers.CattStore",
    "كات_كونتروليرس_كات_ستور_امسح": "catt.controllers.CattStore.clear",
    "كات_كونتروليرس_كات_ستور_جلب_بيانات": "catt.controllers.CattStore.get_data",
    "كات_كونتروليرس_كات_ستور_ضبط_بيانات": "catt.controllers.CattStore.set_data",
    "كات_كونتروليرس_كاست_حالة": "catt.controllers.CastState",
    "كات_كونتروليرس_كاست_حالة_جلب_بيانات": "catt.controllers.CastState.get_data",
    "كات_كونتروليرس_كاست_حالة_ضبط_بيانات": "catt.controllers.CastState.set_data",
    "كات_كونتروليرس_كاست_ستاتوس_ليستينير": "catt.controllers.CastStatusListener",
    "كات_كونتروليرس_كاست_ستاتوس_ليستينير_جديد_كاست_ستاتوس": "catt.controllers.CastStatusListener.new_cast_status",
    "كات_كونتروليرس_كاست_كونترولير": "catt.controllers.CastController",
    "كات_كونتروليرس_كاست_كونترولير_بريب_اب": "catt.controllers.CastController.prep_app",
    "كات_كونتروليرس_كاست_كونترولير_بريب_كونترول": "catt.controllers.CastController.prep_control",
    "كات_كونتروليرس_كاست_كونترولير_بريب_معلومات": "catt.controllers.CastController.prep_info",
    "كات_كونتروليرس_كاست_كونترولير_فولوم": "catt.controllers.CastController.volume",
    "كات_كونتروليرس_كاست_كونترولير_فولوميدون": "catt.controllers.CastController.volumedown",
    "كات_كونتروليرس_كاست_كونترولير_فولوميموت": "catt.controllers.CastController.volumemute",
    "كات_كونتروليرس_كاست_كونترولير_فولوميوب": "catt.controllers.CastController.volumeup",
    "كات_كونتروليرس_كاست_كونترولير_كيل": "catt.controllers.CastController.kill",
    "كات_كونتروليرس_ميديا_ستاتوس_ليستينير": "catt.controllers.MediaStatusListener",
    "كات_كونتروليرس_ميديا_ستاتوس_ليستينير_انتظار_فور_ستاتيس": "catt.controllers.MediaStatusListener.wait_for_states",
    "كات_كونتروليرس_ميديا_ستاتوس_ليستينير_جديد_ميديا_ستاتوس": "catt.controllers.MediaStatusListener.new_media_status",
    "كات_كونتروليرس_ميديا_ستاتوس_ليستينير_حمّل_ميديا_فيليد": "catt.controllers.MediaStatusListener.load_media_failed",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين": "catt.controllers.MediaControllerMixin",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين_ابحث": "catt.controllers.MediaControllerMixin.seek",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين_باوس": "catt.controllers.MediaControllerMixin.pause",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين_بلي": "catt.controllers.MediaControllerMixin.play",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين_بلي_توجل": "catt.controllers.MediaControllerMixin.play_toggle",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين_ديسابل_سوبتيتل": "catt.controllers.MediaControllerMixin.disable_subtitle",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين_ريويند": "catt.controllers.MediaControllerMixin.rewind",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين_سكيب": "catt.controllers.MediaControllerMixin.skip",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين_فود": "catt.controllers.MediaControllerMixin.ffwd",
    "كات_كونتروليرس_ميديا_كونترولير_ميكسين_ينابل_سوبتيتل": "catt.controllers.MediaControllerMixin.enable_subtitle",
    "كات_كونتروليرس_ياوتوب_كاست_كونترولير": "catt.controllers.YoutubeCastController",
    "كات_كونتروليرس_ياوتوب_كاست_كونترولير_أضف": "catt.controllers.YoutubeCastController.add",
    "كات_كونتروليرس_ياوتوب_كاست_كونترولير_أضف_التالي": "catt.controllers.YoutubeCastController.add_next",
    "كات_كونتروليرس_ياوتوب_كاست_كونترولير_احذف": "catt.controllers.YoutubeCastController.remove",
    "كات_كونتروليرس_ياوتوب_كاست_كونترولير_امسح": "catt.controllers.YoutubeCastController.clear",
    "كات_كونتروليرس_ياوتوب_كاست_كونترولير_بلي_بليليست": "catt.controllers.YoutubeCastController.play_playlist",
    "كات_كونتروليرس_ياوتوب_كاست_كونترولير_بلي_ميديا_يد": "catt.controllers.YoutubeCastController.play_media_id",
    "كات_كونتروليرس_ياوتوب_كاست_كونترولير_ريستور": "catt.controllers.YoutubeCastController.restore",
    "كات_هتب_سيرفير_انسخ_بيت_مدى": "catt.http_server.copy_byte_range",
    "كات_هتب_سيرفير_بارس_بيت_مدى": "catt.http_server.parse_byte_range",
    "كات_هتب_سيرفير_سيرف_ملف": "catt.http_server.serve_file",
    "كات_وتيل_إنشاء_تيمب_ملف": "catt.util.create_temp_file",
    "كات_وتيل_جلب_لوكال_يب": "catt.util.get_local_ip",
    "كات_وتيل_جويس_ميم": "catt.util.guess_mime",
    "كات_وتيل_هل_يبادريس": "catt.util.is_ipaddress",
    "كات_وتيل_هومان_وقت": "catt.util.human_time",
    "كات_وتيل_هونت_سوبتيتليس": "catt.util.hunt_subtitles",
    "كات_وتيل_يتشو_جسون": "catt.util.echo_json",
    "كات_وتيل_يتشو_ستاتوس": "catt.util.echo_status",
    "كات_وتيل_يتشو_وارنينج": "catt.util.echo_warning",
}

CATT_CONSTS = {
    "كات_تدفق_معلومات_AUDIO_فورمات": "catt.stream_info.AUDIO_FORMAT",
    "كات_تدفق_معلومات_BEST_MAX_2K": "catt.stream_info.BEST_MAX_2K",
    "كات_تدفق_معلومات_BEST_MAX_4K": "catt.stream_info.BEST_MAX_4K",
    "كات_تدفق_معلومات_BEST_ONLY_AUDIO": "catt.stream_info.BEST_ONLY_AUDIO",
    "كات_تدفق_معلومات_BEST_فالباك": "catt.stream_info.BEST_FALLBACK",
    "كات_تدفق_معلومات_MAX_50FPS": "catt.stream_info.MAX_50FPS",
    "كات_تدفق_معلومات_ULTRA_فورمات": "catt.stream_info.ULTRA_FORMAT",
    "كات_تدفق_معلومات_باندكامب_NO_AIFF_ALAC": "catt.stream_info.BANDCAMP_NO_AIFF_ALAC",
    "كات_تدفق_معلومات_تويتش_NO_60FPS": "catt.stream_info.TWITCH_NO_60FPS",
    "كات_تدفق_معلومات_ستاندارد_فورمات": "catt.stream_info.STANDARD_FORMAT",
    "كات_تدفق_معلومات_ميكسكلاود_NO_DASH_HLS": "catt.stream_info.MIXCLOUD_NO_DASH_HLS",
    "كات_ديسكوفيري_CAST_مهلة": "catt.discovery.CAST_TIMEOUT",
    "كات_ديسكوفيري_افتراضي_PORT": "catt.discovery.DEFAULT_PORT",
    "كات_كلي_WAIT_PLAY_مهلة": "catt.cli.WAIT_PLAY_TIMEOUT",
    "كات_كلي_بروجرام_NAME": "catt.cli.PROGRAM_NAME",
    "كات_كلي_فيرسيون": "catt.cli.VERSION",
    "كات_كونتروليرس_CLOUD_APP_ID": "catt.controllers.CLOUD_APP_ID",
    "كات_كونتروليرس_MEDIA_ريسيفير_APP_ID": "catt.controllers.MEDIA_RECEIVER_APP_ID",
    "كات_كونتروليرس_WAIT_مهلة": "catt.controllers.WAIT_TIMEOUT",
    "كات_كونتروليرس_باكدروب_APP_ID": "catt.controllers.BACKDROP_APP_ID",
    "كات_كونتروليرس_جوجل_MEDIA_ناميسباك": "catt.controllers.GOOGLE_MEDIA_NAMESPACE",
    "كات_كونتروليرس_داشكاست_APP_ID": "catt.controllers.DASHCAST_APP_ID",
    "كات_كونتروليرس_ياوتوب_APP_ID": "catt.controllers.YOUTUBE_APP_ID",
}

IMPORT_MODULES = ['catt', 'catt.api', 'catt.cli', 'catt.controllers', 'catt.discovery', 'catt.error', 'catt.http_server', 'catt.stream_info', 'catt.subs_info', 'catt.util']
IMPORT_CHECK = r"(?<![\w.])(?:catt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CATT_HELP = [
    "# catt - مكتبة catt للغة APL",
]

_CATT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _catt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CATT_CONSTS:
        return CATT_CONSTS[word]
    if word in CATT_FUNCS:
        return CATT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CATT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CATT_TOKEN.sub(_catt_replace, text)
