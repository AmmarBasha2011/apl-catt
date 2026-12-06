# مكتبة catt للغة APL

مكتبة catt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `catt`.

## التثبيت

```
عمار مكتبة تحميل catt
```

أو من داخل مشروعك:

```apl
استورد catt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `catt`، فلازم تكون متسطبة:

```
pip install catt
```

## الكلمات اللي بتضيفها

**147 عنصراً عربياً** (الدوال: 124، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كات_ابي_ديسكوفير` | `catt.api.discover` | دالة |
| `كات_ابي_كات_ديفيك` | `catt.api.CattDevice` | دالة |
| `كات_ابي_كات_ديفيك_إيقاف` | `catt.api.CattDevice.stop` | دالة |
| `كات_ابي_كات_ديفيك_ابحث` | `catt.api.CattDevice.seek` | دالة |
| `كات_ابي_كات_ديفيك_باوس` | `catt.api.CattDevice.pause` | دالة |
| `كات_ابي_كات_ديفيك_بلي` | `catt.api.CattDevice.play` | دالة |
| `كات_ابي_كات_ديفيك_بلي_ورل` | `catt.api.CattDevice.play_url` | دالة |
| `كات_ابي_كات_ديفيك_ريويند` | `catt.api.CattDevice.rewind` | دالة |
| `كات_ابي_كات_ديفيك_فود` | `catt.api.CattDevice.ffwd` | دالة |
| `كات_ابي_كات_ديفيك_فولوم` | `catt.api.CattDevice.volume` | دالة |
| `كات_ابي_كات_ديفيك_فولوميدون` | `catt.api.CattDevice.volumedown` | دالة |
| `كات_ابي_كات_ديفيك_فولوميموت` | `catt.api.CattDevice.volumemute` | دالة |
| `كات_ابي_كات_ديفيك_فولوميوب` | `catt.api.CattDevice.volumeup` | دالة |
| `كات_تدفق_معلومات_تدفق_معلومات` | `catt.stream_info.StreamInfo` | دالة |
| `كات_تدفق_معلومات_تدفق_معلومات_ضبط_بليليست_ينتري` | `catt.stream_info.StreamInfo.set_playlist_entry` | دالة |
| `كات_خطأ_API_خطأ` | `catt.error.APIError` | دالة |
| `كات_خطأ_اب_سيليكتيون_خطأ` | `catt.error.AppSelectionError` | دالة |
| `كات_خطأ_بليليست_خطأ` | `catt.error.PlaylistError` | دالة |
| `كات_خطأ_حالة_ملف_خطأ` | `catt.error.StateFileError` | دالة |
| `كات_خطأ_سوبتيتليس_خطأ` | `catt.error.SubtitlesError` | دالة |
| `كات_خطأ_فورمات_خطأ` | `catt.error.FormatError` | دالة |
| `كات_خطأ_كات_خطأ` | `catt.error.CattError` | دالة |
| `كات_خطأ_كات_وسير_خطأ` | `catt.error.CattUserError` | دالة |
| `كات_خطأ_كاست_خطأ` | `catt.error.CastError` | دالة |
| `كات_خطأ_كلي_خطأ` | `catt.error.CliError` | دالة |
| `كات_خطأ_كونترولير_خطأ` | `catt.error.ControllerError` | دالة |
| `كات_خطأ_ليستينير_خطأ` | `catt.error.ListenerError` | دالة |
| `كات_خطأ_يكستراكتيون_خطأ` | `catt.error.ExtractionError` | دالة |
| `كات_ديسكوفيري_جلب_كاست` | `catt.discovery.get_cast` | دالة |
| `كات_ديسكوفيري_جلب_كاست_ويث_اسم` | `catt.discovery.get_cast_with_name` | دالة |
| `كات_ديسكوفيري_جلب_كاست_ويث_يب` | `catt.discovery.get_cast_with_ip` | دالة |
| `كات_ديسكوفيري_جلب_كاست_ينفوس` | `catt.discovery.get_cast_infos` | دالة |
| `كات_ديسكوفيري_جلب_كاستس` | `catt.discovery.get_casts` | دالة |
| `كات_ديسكوفيري_كاست_يب_يكسيستس` | `catt.discovery.cast_ip_exists` | دالة |
| `كات_سوبس_معلومات_سوبس_معلومات` | `catt.subs_info.SubsInfo` | دالة |
| `كات_كلي_إنشاء_سيرفير_ثريد` | `catt.cli.create_server_thread` | دالة |
| `كات_كلي_بروسيس_ديفيك` | `catt.cli.process_device` | دالة |
| `كات_كلي_بروسيس_سوبتيتليس` | `catt.cli.process_subtitles` | دالة |
| `كات_كلي_بروسيس_مسار` | `catt.cli.process_path` | دالة |
| `كات_كلي_بروسيس_ورل` | `catt.cli.process_url` | دالة |
| `كات_كلي_جلب_إعداد_اس_قاموس` | `catt.cli.get_config_as_dict` | دالة |
| `كات_كلي_جلب_الياس_فروم_إعداد` | `catt.cli.get_alias_from_config` | دالة |
| `كات_كلي_جلب_ديفيك_فروم_سيتينجس` | `catt.cli.get_device_from_settings` | دالة |
| `كات_كلي_ريدكونفيج` | `catt.cli.readconfig` | دالة |
| `كات_كلي_فيل_يف_نو_يب` | `catt.cli.fail_if_no_ip` | دالة |
| `كات_كلي_كات_وقت_بارام_نوع` | `catt.cli.CattTimeParamType` | دالة |
| `كات_كلي_كات_وقت_بارام_نوع_كونفيرت` | `catt.cli.CattTimeParamType.convert` | دالة |
| `كات_كلي_مين` | `catt.cli.main` | دالة |
| `كات_كلي_وريتيكونفيج` | `catt.cli.writeconfig` | دالة |
| `كات_كلي_يتدل_وبت_بارام_نوع` | `catt.cli.YtdlOptParamType` | دالة |
| `كات_كلي_يتدل_وبت_بارام_نوع_كونفيرت` | `catt.cli.YtdlOptParamType.convert` | دالة |
| `كات_كونتروليرس_اب` | `catt.controllers.App` | دالة |
| `كات_كونتروليرس_افتراضي_كاست_كونترولير` | `catt.controllers.DefaultCastController` | دالة |
| `كات_كونتروليرس_افتراضي_كاست_كونترولير_بلي_ميديا_ورل` | `catt.controllers.DefaultCastController.play_media_url` | دالة |
| `كات_كونتروليرس_افتراضي_كاست_كونترولير_ريستور` | `catt.controllers.DefaultCastController.restore` | دالة |
| `كات_كونتروليرس_بليباك_أساس_ميكسين` | `catt.controllers.PlaybackBaseMixin` | دالة |
| `كات_كونتروليرس_بليباك_أساس_ميكسين_انتظار_فور` | `catt.controllers.PlaybackBaseMixin.wait_for` | دالة |
| `كات_كونتروليرس_بليباك_أساس_ميكسين_بلي_بليليست` | `catt.controllers.PlaybackBaseMixin.play_playlist` | دالة |
| `كات_كونتروليرس_بليباك_أساس_ميكسين_بلي_ميديا_ورل` | `catt.controllers.PlaybackBaseMixin.play_media_url` | دالة |
| `كات_كونتروليرس_بليباك_أساس_ميكسين_بلي_ميديا_يد` | `catt.controllers.PlaybackBaseMixin.play_media_id` | دالة |
| `كات_كونتروليرس_بليباك_أساس_ميكسين_ريستور` | `catt.controllers.PlaybackBaseMixin.restore` | دالة |
| `كات_كونتروليرس_جلب_اب` | `catt.controllers.get_app` | دالة |
| `كات_كونتروليرس_جلب_كونترولير` | `catt.controllers.get_controller` | دالة |
| `كات_كونتروليرس_حالة_نمط` | `catt.controllers.StateMode` | دالة |
| `كات_كونتروليرس_داش_كاست_كونترولير` | `catt.controllers.DashCastController` | دالة |
| `كات_كونتروليرس_داش_كاست_كونترولير_بريب_اب` | `catt.controllers.DashCastController.prep_app` | دالة |
| `كات_كونتروليرس_داش_كاست_كونترولير_حمّل_ورل` | `catt.controllers.DashCastController.load_url` | دالة |
| `كات_كونتروليرس_سيتوب_كاست` | `catt.controllers.setup_cast` | دالة |
| `كات_كونتروليرس_سيمبل_ليستينير` | `catt.controllers.SimpleListener` | دالة |
| `كات_كونتروليرس_سيمبل_ليستينير_بلوك_ونتيل_ستاتوس_ريسيفيد` | `catt.controllers.SimpleListener.block_until_status_received` | دالة |
| `كات_كونتروليرس_سيمبل_ليستينير_جديد_ميديا_ستاتوس` | `catt.controllers.SimpleListener.new_media_status` | دالة |
| `كات_كونتروليرس_سيمبل_ليستينير_حمّل_ميديا_فيليد` | `catt.controllers.SimpleListener.load_media_failed` | دالة |
| `كات_كونتروليرس_كات_ستور` | `catt.controllers.CattStore` | دالة |
| `كات_كونتروليرس_كات_ستور_امسح` | `catt.controllers.CattStore.clear` | دالة |
| `كات_كونتروليرس_كات_ستور_جلب_بيانات` | `catt.controllers.CattStore.get_data` | دالة |
| `كات_كونتروليرس_كات_ستور_ضبط_بيانات` | `catt.controllers.CattStore.set_data` | دالة |
| `كات_كونتروليرس_كاست_حالة` | `catt.controllers.CastState` | دالة |
| `كات_كونتروليرس_كاست_حالة_جلب_بيانات` | `catt.controllers.CastState.get_data` | دالة |
| `كات_كونتروليرس_كاست_حالة_ضبط_بيانات` | `catt.controllers.CastState.set_data` | دالة |
| `كات_كونتروليرس_كاست_ستاتوس_ليستينير` | `catt.controllers.CastStatusListener` | دالة |
| `كات_كونتروليرس_كاست_ستاتوس_ليستينير_جديد_كاست_ستاتوس` | `catt.controllers.CastStatusListener.new_cast_status` | دالة |
| `كات_كونتروليرس_كاست_كونترولير` | `catt.controllers.CastController` | دالة |
| `كات_كونتروليرس_كاست_كونترولير_بريب_اب` | `catt.controllers.CastController.prep_app` | دالة |
| `كات_كونتروليرس_كاست_كونترولير_بريب_كونترول` | `catt.controllers.CastController.prep_control` | دالة |
| `كات_كونتروليرس_كاست_كونترولير_بريب_معلومات` | `catt.controllers.CastController.prep_info` | دالة |
| `كات_كونتروليرس_كاست_كونترولير_فولوم` | `catt.controllers.CastController.volume` | دالة |
| `كات_كونتروليرس_كاست_كونترولير_فولوميدون` | `catt.controllers.CastController.volumedown` | دالة |
| `كات_كونتروليرس_كاست_كونترولير_فولوميموت` | `catt.controllers.CastController.volumemute` | دالة |
| `كات_كونتروليرس_كاست_كونترولير_فولوميوب` | `catt.controllers.CastController.volumeup` | دالة |
| `كات_كونتروليرس_كاست_كونترولير_كيل` | `catt.controllers.CastController.kill` | دالة |
| `كات_كونتروليرس_ميديا_ستاتوس_ليستينير` | `catt.controllers.MediaStatusListener` | دالة |
| `كات_كونتروليرس_ميديا_ستاتوس_ليستينير_انتظار_فور_ستاتيس` | `catt.controllers.MediaStatusListener.wait_for_states` | دالة |
| `كات_كونتروليرس_ميديا_ستاتوس_ليستينير_جديد_ميديا_ستاتوس` | `catt.controllers.MediaStatusListener.new_media_status` | دالة |
| `كات_كونتروليرس_ميديا_ستاتوس_ليستينير_حمّل_ميديا_فيليد` | `catt.controllers.MediaStatusListener.load_media_failed` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين` | `catt.controllers.MediaControllerMixin` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين_ابحث` | `catt.controllers.MediaControllerMixin.seek` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين_باوس` | `catt.controllers.MediaControllerMixin.pause` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين_بلي` | `catt.controllers.MediaControllerMixin.play` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين_بلي_توجل` | `catt.controllers.MediaControllerMixin.play_toggle` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين_ديسابل_سوبتيتل` | `catt.controllers.MediaControllerMixin.disable_subtitle` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين_ريويند` | `catt.controllers.MediaControllerMixin.rewind` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين_سكيب` | `catt.controllers.MediaControllerMixin.skip` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين_فود` | `catt.controllers.MediaControllerMixin.ffwd` | دالة |
| `كات_كونتروليرس_ميديا_كونترولير_ميكسين_ينابل_سوبتيتل` | `catt.controllers.MediaControllerMixin.enable_subtitle` | دالة |
| `كات_كونتروليرس_ياوتوب_كاست_كونترولير` | `catt.controllers.YoutubeCastController` | دالة |
| `كات_كونتروليرس_ياوتوب_كاست_كونترولير_أضف` | `catt.controllers.YoutubeCastController.add` | دالة |
| `كات_كونتروليرس_ياوتوب_كاست_كونترولير_أضف_التالي` | `catt.controllers.YoutubeCastController.add_next` | دالة |
| `كات_كونتروليرس_ياوتوب_كاست_كونترولير_احذف` | `catt.controllers.YoutubeCastController.remove` | دالة |
| `كات_كونتروليرس_ياوتوب_كاست_كونترولير_امسح` | `catt.controllers.YoutubeCastController.clear` | دالة |
| `كات_كونتروليرس_ياوتوب_كاست_كونترولير_بلي_بليليست` | `catt.controllers.YoutubeCastController.play_playlist` | دالة |
| `كات_كونتروليرس_ياوتوب_كاست_كونترولير_بلي_ميديا_يد` | `catt.controllers.YoutubeCastController.play_media_id` | دالة |
| `كات_كونتروليرس_ياوتوب_كاست_كونترولير_ريستور` | `catt.controllers.YoutubeCastController.restore` | دالة |
| `كات_هتب_سيرفير_انسخ_بيت_مدى` | `catt.http_server.copy_byte_range` | دالة |
| `كات_هتب_سيرفير_بارس_بيت_مدى` | `catt.http_server.parse_byte_range` | دالة |
| `كات_هتب_سيرفير_سيرف_ملف` | `catt.http_server.serve_file` | دالة |
| `كات_وتيل_إنشاء_تيمب_ملف` | `catt.util.create_temp_file` | دالة |
| `كات_وتيل_جلب_لوكال_يب` | `catt.util.get_local_ip` | دالة |
| `كات_وتيل_جويس_ميم` | `catt.util.guess_mime` | دالة |
| `كات_وتيل_هل_يبادريس` | `catt.util.is_ipaddress` | دالة |
| `كات_وتيل_هومان_وقت` | `catt.util.human_time` | دالة |
| `كات_وتيل_هونت_سوبتيتليس` | `catt.util.hunt_subtitles` | دالة |
| `كات_وتيل_يتشو_جسون` | `catt.util.echo_json` | دالة |
| `كات_وتيل_يتشو_ستاتوس` | `catt.util.echo_status` | دالة |
| `كات_وتيل_يتشو_وارنينج` | `catt.util.echo_warning` | دالة |
| `كات_تدفق_معلومات_AUDIO_فورمات` | `catt.stream_info.AUDIO_FORMAT` | ثابت |
| `كات_تدفق_معلومات_BEST_MAX_2K` | `catt.stream_info.BEST_MAX_2K` | ثابت |
| `كات_تدفق_معلومات_BEST_MAX_4K` | `catt.stream_info.BEST_MAX_4K` | ثابت |
| `كات_تدفق_معلومات_BEST_ONLY_AUDIO` | `catt.stream_info.BEST_ONLY_AUDIO` | ثابت |
| `كات_تدفق_معلومات_BEST_فالباك` | `catt.stream_info.BEST_FALLBACK` | ثابت |
| `كات_تدفق_معلومات_MAX_50FPS` | `catt.stream_info.MAX_50FPS` | ثابت |
| `كات_تدفق_معلومات_ULTRA_فورمات` | `catt.stream_info.ULTRA_FORMAT` | ثابت |
| `كات_تدفق_معلومات_باندكامب_NO_AIFF_ALAC` | `catt.stream_info.BANDCAMP_NO_AIFF_ALAC` | ثابت |
| `كات_تدفق_معلومات_تويتش_NO_60FPS` | `catt.stream_info.TWITCH_NO_60FPS` | ثابت |
| `كات_تدفق_معلومات_ستاندارد_فورمات` | `catt.stream_info.STANDARD_FORMAT` | ثابت |
| `كات_تدفق_معلومات_ميكسكلاود_NO_DASH_HLS` | `catt.stream_info.MIXCLOUD_NO_DASH_HLS` | ثابت |
| `كات_ديسكوفيري_CAST_مهلة` | `catt.discovery.CAST_TIMEOUT` | ثابت |
| `كات_ديسكوفيري_افتراضي_PORT` | `catt.discovery.DEFAULT_PORT` | ثابت |
| `كات_كلي_WAIT_PLAY_مهلة` | `catt.cli.WAIT_PLAY_TIMEOUT` | ثابت |
| `كات_كلي_بروجرام_NAME` | `catt.cli.PROGRAM_NAME` | ثابت |
| `كات_كلي_فيرسيون` | `catt.cli.VERSION` | ثابت |
| `كات_كونتروليرس_CLOUD_APP_ID` | `catt.controllers.CLOUD_APP_ID` | ثابت |
| `كات_كونتروليرس_MEDIA_ريسيفير_APP_ID` | `catt.controllers.MEDIA_RECEIVER_APP_ID` | ثابت |
| `كات_كونتروليرس_WAIT_مهلة` | `catt.controllers.WAIT_TIMEOUT` | ثابت |
| `كات_كونتروليرس_باكدروب_APP_ID` | `catt.controllers.BACKDROP_APP_ID` | ثابت |
| `كات_كونتروليرس_جوجل_MEDIA_ناميسباك` | `catt.controllers.GOOGLE_MEDIA_NAMESPACE` | ثابت |
| `كات_كونتروليرس_داشكاست_APP_ID` | `catt.controllers.DASHCAST_APP_ID` | ثابت |
| `كات_كونتروليرس_ياوتوب_APP_ID` | `catt.controllers.YOUTUBE_APP_ID` | ثابت |
