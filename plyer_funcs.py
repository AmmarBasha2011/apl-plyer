"""مولّد تلقائياً — مكتبة plyer لـ APL.

واجهات منصات الهواتف والحاسوب.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plyer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLYER_FUNCS = {
    "بلاير_بلاتفورمس_لينوكس_اكسيليروميتير_لينوكس_اكسيليروميتير": "plyer.platforms.linux.accelerometer.LinuxAccelerometer",
    "بلاير_بلاتفورمس_لينوكس_اكسيليروميتير_ينستانك": "plyer.platforms.linux.accelerometer.instance",
    "بلاير_بلاتفورمس_لينوكس_باتيري_U_بوير_باتيري": "plyer.platforms.linux.battery.UPowerBattery",
    "بلاير_بلاتفورمس_لينوكس_باتيري_لينوكس_باتيري": "plyer.platforms.linux.battery.LinuxBattery",
    "بلاير_بلاتفورمس_لينوكس_باتيري_ينستانك": "plyer.platforms.linux.battery.instance",
    "بلاير_بلاتفورمس_لينوكس_بروسيسورس_لينوكس_بروسيسورس": "plyer.platforms.linux.processors.LinuxProcessors",
    "بلاير_بلاتفورمس_لينوكس_بروسيسورس_ينستانك": "plyer.platforms.linux.processors.instance",
    "بلاير_بلاتفورمس_لينوكس_بريغتنيس_لينوكس_بريغتنيس": "plyer.platforms.linux.brightness.LinuxBrightness",
    "بلاير_بلاتفورمس_لينوكس_بريغتنيس_ينستانك": "plyer.platforms.linux.brightness.instance",
    "بلاير_بلاتفورمس_لينوكس_تس_فليت_نص_إلى_سبيتش": "plyer.platforms.linux.tts.FliteTextToSpeech",
    "بلاير_بلاتفورمس_لينوكس_تس_يسبيك_نص_إلى_سبيتش": "plyer.platforms.linux.tts.EspeakTextToSpeech",
    "بلاير_بلاتفورمس_لينوكس_تس_ينستانك": "plyer.platforms.linux.tts.instance",
    "بلاير_بلاتفورمس_لينوكس_ديفيسينام_لينوكس_ديفيك_اسم": "plyer.platforms.linux.devicename.LinuxDeviceName",
    "بلاير_بلاتفورمس_لينوكس_ديفيسينام_ينستانك": "plyer.platforms.linux.devicename.instance",
    "بلاير_بلاتفورمس_لينوكس_ستوراجيباث_لينوكس_ستوراج_مسار": "plyer.platforms.linux.storagepath.LinuxStoragePath",
    "بلاير_بلاتفورمس_لينوكس_ستوراجيباث_ينستانك": "plyer.platforms.linux.storagepath.instance",
    "بلاير_بلاتفورمس_لينوكس_سكرينشوت_لينوكس_سكرينشوت": "plyer.platforms.linux.screenshot.LinuxScreenshot",
    "بلاير_بلاتفورمس_لينوكس_سكرينشوت_ينستانك": "plyer.platforms.linux.screenshot.instance",
    "بلاير_بلاتفورمس_لينوكس_فيليتشوسير_K_ديالوج_ملف_تشوسير": "plyer.platforms.linux.filechooser.KDialogFileChooser",
    "بلاير_بلاتفورمس_لينوكس_فيليتشوسير_YAD_ملف_تشوسير": "plyer.platforms.linux.filechooser.YADFileChooser",
    "بلاير_بلاتفورمس_لينوكس_فيليتشوسير_زينيتي_ملف_تشوسير": "plyer.platforms.linux.filechooser.ZenityFileChooser",
    "بلاير_بلاتفورمس_لينوكس_فيليتشوسير_سوبروسيس_ملف_تشوسير": "plyer.platforms.linux.filechooser.SubprocessFileChooser",
    "بلاير_بلاتفورمس_لينوكس_فيليتشوسير_سوبروسيس_ملف_تشوسير_شغّل": "plyer.platforms.linux.filechooser.SubprocessFileChooser.run",
    "بلاير_بلاتفورمس_لينوكس_فيليتشوسير_لينوكس_ملف_تشوسير": "plyer.platforms.linux.filechooser.LinuxFileChooser",
    "بلاير_بلاتفورمس_لينوكس_فيليتشوسير_ينستانك": "plyer.platforms.linux.filechooser.instance",
    "بلاير_بلاتفورمس_لينوكس_كبو_لينوكس_CPU": "plyer.platforms.linux.cpu.LinuxCPU",
    "بلاير_بلاتفورمس_لينوكس_كبو_ينستانك": "plyer.platforms.linux.cpu.instance",
    "بلاير_بلاتفورمس_لينوكس_نوتيفيكاتيون_نوتيفي_دبوس": "plyer.platforms.linux.notification.NotifyDbus",
    "بلاير_بلاتفورمس_لينوكس_نوتيفيكاتيون_نوتيفي_ديسكتوب_بورتالس": "plyer.platforms.linux.notification.NotifyDesktopPortals",
    "بلاير_بلاتفورمس_لينوكس_نوتيفيكاتيون_نوتيفي_سيند_نوتيفيكاتيون": "plyer.platforms.linux.notification.NotifySendNotification",
    "بلاير_بلاتفورمس_لينوكس_نوتيفيكاتيون_ينستانك": "plyer.platforms.linux.notification.instance",
    "بلاير_بلاتفورمس_لينوكس_ورينتاتيون_لينوكس_ورينتاتيون": "plyer.platforms.linux.orientation.LinuxOrientation",
    "بلاير_بلاتفورمس_لينوكس_ورينتاتيون_ينستانك": "plyer.platforms.linux.orientation.instance",
    "بلاير_بلاتفورمس_لينوكس_ونيكويد_لينوكس_فريد_ID": "plyer.platforms.linux.uniqueid.LinuxUniqueID",
    "بلاير_بلاتفورمس_لينوكس_ونيكويد_ينستانك": "plyer.platforms.linux.uniqueid.instance",
    "بلاير_بلاتفورمس_لينوكس_يميل_لينوكس_يميل": "plyer.platforms.linux.email.LinuxEmail",
    "بلاير_بلاتفورمس_لينوكس_يميل_ينستانك": "plyer.platforms.linux.email.instance",
    "بلاير_بلاتفورمس_ماكوسكس_اكسيليروميتير_OSX_اكسيليروميتير": "plyer.platforms.macosx.accelerometer.OSXAccelerometer",
    "بلاير_بلاتفورمس_ماكوسكس_اكسيليروميتير_ينستانك": "plyer.platforms.macosx.accelerometer.instance",
    "بلاير_بلاتفورمس_ماكوسكس_باتيري_OSX_باتيري": "plyer.platforms.macosx.battery.OSXBattery",
    "بلاير_بلاتفورمس_ماكوسكس_باتيري_ينستانك": "plyer.platforms.macosx.battery.instance",
    "بلاير_بلاتفورمس_ماكوسكس_بلويتوث_OSX_بلويتوث": "plyer.platforms.macosx.bluetooth.OSXBluetooth",
    "بلاير_بلاتفورمس_ماكوسكس_بلويتوث_ينستانك": "plyer.platforms.macosx.bluetooth.instance",
    "بلاير_بلاتفورمس_ماكوسكس_تس_ناتيف_سي_نص_إلى_سبيتش": "plyer.platforms.macosx.tts.NativeSayTextToSpeech",
    "بلاير_بلاتفورمس_ماكوسكس_تس_يسبيك_نص_إلى_سبيتش": "plyer.platforms.macosx.tts.EspeakTextToSpeech",
    "بلاير_بلاتفورمس_ماكوسكس_تس_ينستانك": "plyer.platforms.macosx.tts.instance",
    "بلاير_بلاتفورمس_ماكوسكس_ديفيسينام_OSX_ديفيك_اسم": "plyer.platforms.macosx.devicename.OSXDeviceName",
    "بلاير_بلاتفورمس_ماكوسكس_ديفيسينام_ينستانك": "plyer.platforms.macosx.devicename.instance",
    "بلاير_بلاتفورمس_ماكوسكس_كبو_وسكسكبو": "plyer.platforms.macosx.cpu.OSXCPU",
    "بلاير_بلاتفورمس_ماكوسكس_كبو_ينستانك": "plyer.platforms.macosx.cpu.instance",
    "بلاير_بلاتفورمس_ماكوسكس_ليبس_وسكس_باثس_NS_كرر_سيرتش_باثس": "plyer.platforms.macosx.libs.osx_paths.NSIterateSearchPaths",
    "بلاير_بلاتفورمس_ماكوسكس_ليبس_وسكس_موتيون_سينسور_اقرأ_سمس": "plyer.platforms.macosx.libs.osx_motion_sensor.read_sms",
    "بلاير_بلاتفورمس_ماكوسكس_ليبس_وسكس_موتيون_سينسور_بيانات_ستروكتور": "plyer.platforms.macosx.libs.osx_motion_sensor.data_structure",
    "بلاير_بلاتفورمس_ماكوسكس_ليبس_وسكس_موتيون_سينسور_جلب_كورد": "plyer.platforms.macosx.libs.osx_motion_sensor.get_coord",
    "بلاير_بلاتفورمس_ماكوسكس_ليبس_وسكس_موتيون_سينسور_يس_وس_64_بيت": "plyer.platforms.macosx.libs.osx_motion_sensor.is_os_64bit",
    "بلاير_بلاتفورمس_ماكوسكس_ونيكويد_OSX_فريد_ID": "plyer.platforms.macosx.uniqueid.OSXUniqueID",
    "بلاير_بلاتفورمس_ماكوسكس_ونيكويد_ينستانك": "plyer.platforms.macosx.uniqueid.instance",
    "بلاير_بلاتفورمس_ماكوسكس_يميل_ماك_OSX_يميل": "plyer.platforms.macosx.email.MacOSXEmail",
    "بلاير_بلاتفورمس_ماكوسكس_يميل_ينستانك": "plyer.platforms.macosx.email.instance",
    "بلاير_بلاتفورمس_وين_تس_يسبيك_نص_إلى_سبيتش": "plyer.platforms.win.tts.EspeakTextToSpeech",
    "بلاير_بلاتفورمس_وين_تس_ينستانك": "plyer.platforms.win.tts.instance",
    "بلاير_بلاتفورمس_وين_ديفيسينام_وين_ديفيك_اسم": "plyer.platforms.win.devicename.WinDeviceName",
    "بلاير_بلاتفورمس_وين_ديفيسينام_ينستانك": "plyer.platforms.win.devicename.instance",
    "بلاير_بلاتفورمس_وين_يميل_نوافذ_يميل": "plyer.platforms.win.email.WindowsEmail",
    "بلاير_بلاتفورمس_وين_يميل_ينستانك": "plyer.platforms.win.email.instance",
    "بلاير_بلاتفورمس_يوس_فيبراتور_ينستانك": "plyer.platforms.ios.vibrator.instance",
    "بلاير_بلاتفورمس_يوس_فيبراتور_يوس_فيبراتور": "plyer.platforms.ios.vibrator.IosVibrator",
    "بلاير_بلاتفورمس_يوس_كاميرا_ي_OS_كاميرا": "plyer.platforms.ios.camera.iOSCamera",
    "بلاير_بلاتفورمس_يوس_كاميرا_ي_OS_كاميرا_فوتوس": "plyer.platforms.ios.camera.iOSCamera.photos",
    "بلاير_بلاتفورمس_يوس_كاميرا_ي_OS_كاميرا_كابتور_رد_نداء": "plyer.platforms.ios.camera.iOSCamera.capture_callback",
    "بلاير_بلاتفورمس_يوس_كاميرا_ينستانك": "plyer.platforms.ios.camera.instance",
    "بلاير_فاكاديس_استدعاء_استدعاء": "plyer.facades.call.Call",
    "بلاير_فاكاديس_استدعاء_استدعاء_ديالكال": "plyer.facades.call.Call.dialcall",
    "بلاير_فاكاديس_استدعاء_استدعاء_ماكيكال": "plyer.facades.call.Call.makecall",
    "بلاير_فاكاديس_اكسيليروميتير_اكسيليروميتير": "plyer.facades.accelerometer.Accelerometer",
    "بلاير_فاكاديس_اكسيليروميتير_اكسيليروميتير_جلب_اكسيليراتيون": "plyer.facades.accelerometer.Accelerometer.get_acceleration",
    "بلاير_فاكاديس_اكسيليروميتير_اكسيليروميتير_ديسابل": "plyer.facades.accelerometer.Accelerometer.disable",
    "بلاير_فاكاديس_اكسيليروميتير_اكسيليروميتير_ينابل": "plyer.facades.accelerometer.Accelerometer.enable",
    "بلاير_فاكاديس_اوديو_اوديو": "plyer.facades.audio.Audio",
    "بلاير_فاكاديس_اوديو_اوديو_إيقاف": "plyer.facades.audio.Audio.stop",
    "بلاير_فاكاديس_اوديو_اوديو_بدء": "plyer.facades.audio.Audio.start",
    "بلاير_فاكاديس_اوديو_اوديو_بلي": "plyer.facades.audio.Audio.play",
    "بلاير_فاكاديس_باتيري_باتيري": "plyer.facades.battery.Battery",
    "بلاير_فاكاديس_باتيري_باتيري_جلب_حالة": "plyer.facades.battery.Battery.get_state",
    "بلاير_فاكاديس_باروميتير_باروميتير": "plyer.facades.barometer.Barometer",
    "بلاير_فاكاديس_باروميتير_باروميتير_ديسابل": "plyer.facades.barometer.Barometer.disable",
    "بلاير_فاكاديس_باروميتير_باروميتير_ينابل": "plyer.facades.barometer.Barometer.enable",
    "بلاير_فاكاديس_بروسيسورس_بروسيسورس": "plyer.facades.processors.Processors",
    "بلاير_فاكاديس_بروسيسورس_بروسيسورس_جلب_حالة": "plyer.facades.processors.Processors.get_state",
    "بلاير_فاكاديس_بروكسيميتي_بروكسيميتي": "plyer.facades.proximity.Proximity",
    "بلاير_فاكاديس_بروكسيميتي_بروكسيميتي_ديسابل": "plyer.facades.proximity.Proximity.disable",
    "بلاير_فاكاديس_بروكسيميتي_بروكسيميتي_ينابل": "plyer.facades.proximity.Proximity.enable",
    "بلاير_فاكاديس_بريغتنيس_بريغتنيس": "plyer.facades.brightness.Brightness",
    "بلاير_فاكاديس_بريغتنيس_بريغتنيس_ضبط_ليفيل": "plyer.facades.brightness.Brightness.set_level",
    "بلاير_فاكاديس_بريغتنيس_بريغتنيس_كورينت_ليفيل": "plyer.facades.brightness.Brightness.current_level",
    "بلاير_فاكاديس_بلويتوث_بلويتوث": "plyer.facades.bluetooth.Bluetooth",
    "بلاير_فاكاديس_بلويتوث_بلويتوث_جلب_معلومات": "plyer.facades.bluetooth.Bluetooth.get_info",
    "بلاير_فاكاديس_تس_TTS": "plyer.facades.tts.TTS",
    "بلاير_فاكاديس_تس_TTS_سبيك": "plyer.facades.tts.TTS.speak",
    "بلاير_فاكاديس_تيمبيراتور_تيمبيراتور": "plyer.facades.temperature.Temperature",
    "بلاير_فاكاديس_تيمبيراتور_تيمبيراتور_ديسابل": "plyer.facades.temperature.Temperature.disable",
    "بلاير_فاكاديس_تيمبيراتور_تيمبيراتور_ينابل": "plyer.facades.temperature.Temperature.enable",
    "بلاير_فاكاديس_جبس_GPS": "plyer.facades.gps.GPS",
    "بلاير_فاكاديس_جبس_GPS_إيقاف": "plyer.facades.gps.GPS.stop",
    "بلاير_فاكاديس_جبس_GPS_بدء": "plyer.facades.gps.GPS.start",
    "بلاير_فاكاديس_جبس_GPS_كونفيجور": "plyer.facades.gps.GPS.configure",
    "بلاير_فاكاديس_جرافيتي_جرافيتي": "plyer.facades.gravity.Gravity",
    "بلاير_فاكاديس_جرافيتي_جرافيتي_ديسابل": "plyer.facades.gravity.Gravity.disable",
    "بلاير_فاكاديس_جرافيتي_جرافيتي_ينابل": "plyer.facades.gravity.Gravity.enable",
    "بلاير_فاكاديس_جيروسكوب_جيروسكوب": "plyer.facades.gyroscope.Gyroscope",
    "بلاير_فاكاديس_جيروسكوب_جيروسكوب_جلب_روتاتيون_ونكاليب": "plyer.facades.gyroscope.Gyroscope.get_rotation_uncalib",
    "بلاير_فاكاديس_جيروسكوب_جيروسكوب_جلب_ورينتاتيون": "plyer.facades.gyroscope.Gyroscope.get_orientation",
    "بلاير_فاكاديس_جيروسكوب_جيروسكوب_ديسابل": "plyer.facades.gyroscope.Gyroscope.disable",
    "بلاير_فاكاديس_جيروسكوب_جيروسكوب_ينابل": "plyer.facades.gyroscope.Gyroscope.enable",
    "بلاير_فاكاديس_ديفيسينام_ديفيك_اسم": "plyer.facades.devicename.DeviceName",
    "بلاير_فاكاديس_سباتيالورينتاتيون_سباتيال_ورينتاتيون": "plyer.facades.spatialorientation.SpatialOrientation",
    "بلاير_فاكاديس_سباتيالورينتاتيون_سباتيال_ورينتاتيون_ديسابل_ليستينير": "plyer.facades.spatialorientation.SpatialOrientation.disable_listener",
    "بلاير_فاكاديس_سباتيالورينتاتيون_سباتيال_ورينتاتيون_ينابل_ليستينير": "plyer.facades.spatialorientation.SpatialOrientation.enable_listener",
    "بلاير_فاكاديس_ست_STT": "plyer.facades.stt.STT",
    "بلاير_فاكاديس_ست_STT_إيقاف": "plyer.facades.stt.STT.stop",
    "بلاير_فاكاديس_ست_STT_بدء": "plyer.facades.stt.STT.start",
    "بلاير_فاكاديس_ست_STT_يكسيست": "plyer.facades.stt.STT.exist",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار": "plyer.facades.storagepath.StoragePath",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_ابليكاتيون_دير": "plyer.facades.storagepath.StoragePath.get_application_dir",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_بيكتوريس_دير": "plyer.facades.storagepath.StoragePath.get_pictures_dir",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_دوكومينتس_دير": "plyer.facades.storagepath.StoragePath.get_documents_dir",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_دونلودس_دير": "plyer.facades.storagepath.StoragePath.get_downloads_dir",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_روت_دير": "plyer.facades.storagepath.StoragePath.get_root_dir",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_سدكارد_دير": "plyer.facades.storagepath.StoragePath.get_sdcard_dir",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_فيديوس_دير": "plyer.facades.storagepath.StoragePath.get_videos_dir",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_موسيك_دير": "plyer.facades.storagepath.StoragePath.get_music_dir",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_هوم_دير": "plyer.facades.storagepath.StoragePath.get_home_dir",
    "بلاير_فاكاديس_ستوراجيباث_ستوراج_مسار_جلب_يكستيرنال_ستوراج_دير": "plyer.facades.storagepath.StoragePath.get_external_storage_dir",
    "بلاير_فاكاديس_سكرينشوت_سكرينشوت": "plyer.facades.screenshot.Screenshot",
    "بلاير_فاكاديس_سكرينشوت_سكرينشوت_كابتور": "plyer.facades.screenshot.Screenshot.capture",
    "بلاير_فاكاديس_سمس_سمس": "plyer.facades.sms.Sms",
    "بلاير_فاكاديس_سمس_سمس_سيند": "plyer.facades.sms.Sms.send",
    "بلاير_فاكاديس_فلاش_فلاش": "plyer.facades.flash.Flash",
    "بلاير_فاكاديس_فلاش_فلاش_ريليس": "plyer.facades.flash.Flash.release",
    "بلاير_فاكاديس_فلاش_فلاش_عند": "plyer.facades.flash.Flash.on",
    "بلاير_فاكاديس_فلاش_فلاش_وف": "plyer.facades.flash.Flash.off",
    "بلاير_فاكاديس_فيبراتور_فيبراتور": "plyer.facades.vibrator.Vibrator",
    "بلاير_فاكاديس_فيبراتور_فيبراتور_باتيرن": "plyer.facades.vibrator.Vibrator.pattern",
    "بلاير_فاكاديس_فيبراتور_فيبراتور_فيبرات": "plyer.facades.vibrator.Vibrator.vibrate",
    "بلاير_فاكاديس_فيبراتور_فيبراتور_كانسيل": "plyer.facades.vibrator.Vibrator.cancel",
    "بلاير_فاكاديس_فيبراتور_فيبراتور_يكسيستس": "plyer.facades.vibrator.Vibrator.exists",
    "بلاير_فاكاديس_فيليتشوسير_ملف_تشوسير": "plyer.facades.filechooser.FileChooser",
    "بلاير_فاكاديس_فيليتشوسير_ملف_تشوسير_افتح_ملف": "plyer.facades.filechooser.FileChooser.open_file",
    "بلاير_فاكاديس_فيليتشوسير_ملف_تشوسير_تشوس_دير": "plyer.facades.filechooser.FileChooser.choose_dir",
    "بلاير_فاكاديس_فيليتشوسير_ملف_تشوسير_ساف_ملف": "plyer.facades.filechooser.FileChooser.save_file",
    "بلاير_فاكاديس_كاميرا_كاميرا": "plyer.facades.camera.Camera",
    "بلاير_فاكاديس_كاميرا_كاميرا_خذ_بيكتور": "plyer.facades.camera.Camera.take_picture",
    "بلاير_فاكاديس_كاميرا_كاميرا_خذ_فيديو": "plyer.facades.camera.Camera.take_video",
    "بلاير_فاكاديس_كبو_CPU": "plyer.facades.cpu.CPU",
    "بلاير_فاكاديس_كومباس_كومباس": "plyer.facades.compass.Compass",
    "بلاير_فاكاديس_كومباس_كومباس_جلب_فيلد_ونكاليب": "plyer.facades.compass.Compass.get_field_uncalib",
    "بلاير_فاكاديس_كومباس_كومباس_جلب_ورينتاتيون": "plyer.facades.compass.Compass.get_orientation",
    "بلاير_فاكاديس_كومباس_كومباس_ديسابل": "plyer.facades.compass.Compass.disable",
    "بلاير_فاكاديس_كومباس_كومباس_ينابل": "plyer.facades.compass.Compass.enable",
    "بلاير_فاكاديس_كيستور_كيستور": "plyer.facades.keystore.Keystore",
    "بلاير_فاكاديس_كيستور_كيستور_جلب_مفتاح": "plyer.facades.keystore.Keystore.get_key",
    "بلاير_فاكاديس_كيستور_كيستور_ضبط_مفتاح": "plyer.facades.keystore.Keystore.set_key",
    "بلاير_فاكاديس_ليغت_ليغت": "plyer.facades.light.Light",
    "بلاير_فاكاديس_ليغت_ليغت_ديسابل": "plyer.facades.light.Light.disable",
    "بلاير_فاكاديس_ليغت_ليغت_ينابل": "plyer.facades.light.Light.enable",
    "بلاير_فاكاديس_نوتيفيكاتيون_نوتيفيكاتيون": "plyer.facades.notification.Notification",
    "بلاير_فاكاديس_نوتيفيكاتيون_نوتيفيكاتيون_نوتيفي": "plyer.facades.notification.Notification.notify",
    "بلاير_فاكاديس_هوميديتي_هوميديتي": "plyer.facades.humidity.Humidity",
    "بلاير_فاكاديس_هوميديتي_هوميديتي_ديسابل": "plyer.facades.humidity.Humidity.disable",
    "بلاير_فاكاديس_هوميديتي_هوميديتي_ينابل": "plyer.facades.humidity.Humidity.enable",
    "بلاير_فاكاديس_ورينتاتيون_ورينتاتيون": "plyer.facades.orientation.Orientation",
    "بلاير_فاكاديس_ورينتاتيون_ورينتاتيون_ضبط_بورتريت": "plyer.facades.orientation.Orientation.set_portrait",
    "بلاير_فاكاديس_ورينتاتيون_ورينتاتيون_ضبط_سينسور": "plyer.facades.orientation.Orientation.set_sensor",
    "بلاير_فاكاديس_ورينتاتيون_ورينتاتيون_ضبط_لاندسكاب": "plyer.facades.orientation.Orientation.set_landscape",
    "بلاير_فاكاديس_ونيكويد_فريد_ID": "plyer.facades.uniqueid.UniqueID",
    "بلاير_فاكاديس_ونيكويد_فريد_ID_جلب_ويد": "plyer.facades.uniqueid.UniqueID.get_uid",
    "بلاير_فاكاديس_ويفي_ويفي": "plyer.facades.wifi.Wifi",
    "بلاير_فاكاديس_ويفي_ويفي_بدء_سكانينج": "plyer.facades.wifi.Wifi.start_scanning",
    "بلاير_فاكاديس_ويفي_ويفي_جلب_افيلابل_ويفي": "plyer.facades.wifi.Wifi.get_available_wifi",
    "بلاير_فاكاديس_ويفي_ويفي_جلب_نيتورك_معلومات": "plyer.facades.wifi.Wifi.get_network_info",
    "بلاير_فاكاديس_ويفي_ويفي_ديسابل": "plyer.facades.wifi.Wifi.disable",
    "بلاير_فاكاديس_ويفي_ويفي_ديسكونيكت": "plyer.facades.wifi.Wifi.disconnect",
    "بلاير_فاكاديس_ويفي_ويفي_كونيكت": "plyer.facades.wifi.Wifi.connect",
    "بلاير_فاكاديس_ويفي_ويفي_يس_كونيكتيد": "plyer.facades.wifi.Wifi.is_connected",
    "بلاير_فاكاديس_ويفي_ويفي_يس_ينابليد": "plyer.facades.wifi.Wifi.is_enabled",
    "بلاير_فاكاديس_ويفي_ويفي_ينابل": "plyer.facades.wifi.Wifi.enable",
    "بلاير_فاكاديس_يربلاستير_ير_بلاستير": "plyer.facades.irblaster.IrBlaster",
    "بلاير_فاكاديس_يربلاستير_ير_بلاستير_بيريودس_إلى_ميكروسيكوندس": "plyer.facades.irblaster.IrBlaster.periods_to_microseconds",
    "بلاير_فاكاديس_يربلاستير_ير_بلاستير_ترانسميت": "plyer.facades.irblaster.IrBlaster.transmit",
    "بلاير_فاكاديس_يربلاستير_ير_بلاستير_جلب_فريكوينسيس": "plyer.facades.irblaster.IrBlaster.get_frequencies",
    "بلاير_فاكاديس_يربلاستير_ير_بلاستير_ميكروسيكوندس_إلى_بيريودس": "plyer.facades.irblaster.IrBlaster.microseconds_to_periods",
    "بلاير_فاكاديس_يربلاستير_ير_بلاستير_يكسيستس": "plyer.facades.irblaster.IrBlaster.exists",
    "بلاير_فاكاديس_يميل_يميل": "plyer.facades.email.Email",
    "بلاير_فاكاديس_يميل_يميل_سيند": "plyer.facades.email.Email.send",
    "بلاير_وتيلس_بروكسي": "plyer.utils.Proxy",
    "بلاير_وتيلس_بلاتفورم": "plyer.utils.Platform",
    "بلاير_وتيلس_ديبريكاتيد": "plyer.utils.deprecated",
    "بلاير_وتيلس_ريفي": "plyer.utils.reify",
    "بلاير_وتيلس_وهيريس_يكس": "plyer.utils.whereis_exe",
}

PLYER_CONSTS = {
    "بلاير_بلاتفورمس_لينوكس_باتيري_PIPE": "plyer.platforms.linux.battery.PIPE",
    "بلاير_بلاتفورمس_لينوكس_بروسيسورس_PIPE": "plyer.platforms.linux.processors.PIPE",
    "بلاير_بلاتفورمس_لينوكس_ستوراجيباث_USER_DIRS": "plyer.platforms.linux.storagepath.USER_DIRS",
    "بلاير_بلاتفورمس_لينوكس_كبو_PIPE": "plyer.platforms.linux.cpu.PIPE",
    "بلاير_بلاتفورمس_لينوكس_ونيكويد_PIPE": "plyer.platforms.linux.uniqueid.PIPE",
    "بلاير_بلاتفورمس_ماكوسكس_باتيري_PIPE": "plyer.platforms.macosx.battery.PIPE",
    "بلاير_بلاتفورمس_ماكوسكس_بلويتوث_PIPE": "plyer.platforms.macosx.bluetooth.PIPE",
    "بلاير_بلاتفورمس_ماكوسكس_كبو_PIPE": "plyer.platforms.macosx.cpu.PIPE",
    "بلاير_بلاتفورمس_ماكوسكس_ليبس_وسكس_موتيون_سينسور_KERN_FUNC": "plyer.platforms.macosx.libs.osx_motion_sensor.KERN_FUNC",
    "بلاير_بلاتفورمس_ماكوسكس_ليبس_وسكس_موتيون_سينسور_KERN_سوكسيس": "plyer.platforms.macosx.libs.osx_motion_sensor.KERN_SUCCESS",
    "بلاير_بلاتفورمس_ماكوسكس_ليبس_وسكس_موتيون_سينسور_MACH_PORT_NULL": "plyer.platforms.macosx.libs.osx_motion_sensor.MACH_PORT_NULL",
    "بلاير_بلاتفورمس_ماكوسكس_ونيكويد_PIPE": "plyer.platforms.macosx.uniqueid.PIPE",
}

IMPORT_MODULES = ['plyer', 'plyer.facades.accelerometer', 'plyer.facades.audio', 'plyer.facades.barometer', 'plyer.facades.battery', 'plyer.facades.bluetooth', 'plyer.facades.brightness', 'plyer.facades.call', 'plyer.facades.camera', 'plyer.facades.compass', 'plyer.facades.cpu', 'plyer.facades.devicename', 'plyer.facades.email', 'plyer.facades.filechooser', 'plyer.facades.flash', 'plyer.facades.gps', 'plyer.facades.gravity', 'plyer.facades.gyroscope', 'plyer.facades.humidity', 'plyer.facades.irblaster', 'plyer.facades.keystore', 'plyer.facades.light', 'plyer.facades.notification', 'plyer.facades.orientation', 'plyer.facades.processors', 'plyer.facades.proximity', 'plyer.facades.screenshot', 'plyer.facades.sms', 'plyer.facades.spatialorientation', 'plyer.facades.storagepath', 'plyer.facades.stt', 'plyer.facades.temperature', 'plyer.facades.tts', 'plyer.facades.uniqueid', 'plyer.facades.vibrator', 'plyer.facades.wifi', 'plyer.platforms.ios.camera', 'plyer.platforms.ios.vibrator', 'plyer.platforms.linux.accelerometer', 'plyer.platforms.linux.battery', 'plyer.platforms.linux.brightness', 'plyer.platforms.linux.cpu', 'plyer.platforms.linux.devicename', 'plyer.platforms.linux.email', 'plyer.platforms.linux.filechooser', 'plyer.platforms.linux.notification', 'plyer.platforms.linux.orientation', 'plyer.platforms.linux.processors', 'plyer.platforms.linux.screenshot', 'plyer.platforms.linux.storagepath', 'plyer.platforms.linux.tts', 'plyer.platforms.linux.uniqueid', 'plyer.platforms.macosx.accelerometer', 'plyer.platforms.macosx.battery', 'plyer.platforms.macosx.bluetooth', 'plyer.platforms.macosx.cpu', 'plyer.platforms.macosx.devicename', 'plyer.platforms.macosx.email', 'plyer.platforms.macosx.libs.osx_motion_sensor', 'plyer.platforms.macosx.libs.osx_paths', 'plyer.platforms.macosx.tts', 'plyer.platforms.macosx.uniqueid', 'plyer.platforms.win.devicename', 'plyer.platforms.win.email', 'plyer.platforms.win.tts', 'plyer.utils']
IMPORT_CHECK = r"(?<![\w.])(?:plyer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLYER_HELP = [
    "# plyer - واجهات منصات الهواتف والحاسوب",
]

_PLYER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plyer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLYER_CONSTS:
        return PLYER_CONSTS[word]
    if word in PLYER_FUNCS:
        return PLYER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLYER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLYER_TOKEN.sub(_plyer_replace, text)
