"""مولّد تلقائياً — مكتبة miniaudio لـ APL.

مكتبة miniaudio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية miniaudio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINIAUDIO_FUNCS = {
    "مينياوديو_ابحث_وريجين": "miniaudio.SeekOrigin",
    "مينياوديو_اقرأ_ملف": "miniaudio.read_file",
    "مينياوديو_باكيند": "miniaudio.Backend",
    "مينياوديو_بليباك_ديفيك": "miniaudio.PlaybackDevice",
    "مينياوديو_بليباك_ديفيك_بدء": "miniaudio.PlaybackDevice.start",
    "مينياوديو_تدفق_أي": "miniaudio.stream_any",
    "مينياوديو_تدفق_بولسيواف": "miniaudio.stream_pulsewave",
    "مينياوديو_تدفق_راو_بكم_ميموري": "miniaudio.stream_raw_pcm_memory",
    "مينياوديو_تدفق_ملف": "miniaudio.stream_file",
    "مينياوديو_تدفق_ميموري": "miniaudio.stream_memory",
    "مينياوديو_تدفق_نويس": "miniaudio.stream_noise",
    "مينياوديو_تدفق_وافيفورم": "miniaudio.stream_waveform",
    "مينياوديو_تدفق_ويث_كالباكس": "miniaudio.stream_with_callbacks",
    "مينياوديو_تشانيل_ميكس_نمط": "miniaudio.ChannelMixMode",
    "مينياوديو_ثريد_بريوريتي": "miniaudio.ThreadPriority",
    "مينياوديو_جلب_ملف_معلومات": "miniaudio.get_file_info",
    "مينياوديو_جلب_ينابليد_باكيندس": "miniaudio.get_enabled_backends",
    "مينياوديو_جينيرات_بولسيواف": "miniaudio.generate_pulsewave",
    "مينياوديو_جينيرات_نويس": "miniaudio.generate_noise",
    "مينياوديو_جينيرات_وافيفورم": "miniaudio.generate_waveform",
    "مينياوديو_دوبليكس_تدفق": "miniaudio.DuplexStream",
    "مينياوديو_دوبليكس_تدفق_بدء": "miniaudio.DuplexStream.start",
    "مينياوديو_ديثير_نمط": "miniaudio.DitherMode",
    "مينياوديو_ديفيسيس": "miniaudio.Devices",
    "مينياوديو_ديفيسيس_جلب_بليباكس": "miniaudio.Devices.get_playbacks",
    "مينياوديو_ديفيسيس_جلب_كابتوريس": "miniaudio.Devices.get_captures",
    "مينياوديو_ديفيك_نوع": "miniaudio.DeviceType",
    "مينياوديو_ديكود": "miniaudio.decode",
    "مينياوديو_ديكود_خطأ": "miniaudio.DecodeError",
    "مينياوديو_ديكود_ملف": "miniaudio.decode_file",
    "مينياوديو_ديكوديد_ساوند_ملف": "miniaudio.DecodedSoundFile",
    "مينياوديو_ساوند_ملف_معلومات": "miniaudio.SoundFileInfo",
    "مينياوديو_ستريمابل_ساورك": "miniaudio.StreamableSource",
    "مينياوديو_ستريمابل_ساورك_أغلق": "miniaudio.StreamableSource.close",
    "مينياوديو_ستريمابل_ساورك_ابحث": "miniaudio.StreamableSource.seek",
    "مينياوديو_ستريمابل_ساورك_اقرأ": "miniaudio.StreamableSource.read",
    "مينياوديو_عينة_فورمات": "miniaudio.SampleFormat",
    "مينياوديو_فلاك_اقرأ_س_16": "miniaudio.flac_read_s16",
    "مينياوديو_فلاك_اقرأ_س_32": "miniaudio.flac_read_s32",
    "مينياوديو_فلاك_اقرأ_ف_32": "miniaudio.flac_read_f32",
    "مينياوديو_فلاك_اقرأ_ملف_س_16": "miniaudio.flac_read_file_s16",
    "مينياوديو_فلاك_اقرأ_ملف_س_32": "miniaudio.flac_read_file_s32",
    "مينياوديو_فلاك_اقرأ_ملف_ف_32": "miniaudio.flac_read_file_f32",
    "مينياوديو_فلاك_تدفق_ملف": "miniaudio.flac_stream_file",
    "مينياوديو_فلاك_جلب_معلومات": "miniaudio.flac_get_info",
    "مينياوديو_فلاك_جلب_ملف_معلومات": "miniaudio.flac_get_file_info",
    "مينياوديو_فوربيس_اقرأ": "miniaudio.vorbis_read",
    "مينياوديو_فوربيس_اقرأ_ملف": "miniaudio.vorbis_read_file",
    "مينياوديو_فوربيس_تدفق_ملف": "miniaudio.vorbis_stream_file",
    "مينياوديو_فوربيس_جلب_معلومات": "miniaudio.vorbis_get_info",
    "مينياوديو_فوربيس_جلب_ملف_معلومات": "miniaudio.vorbis_get_file_info",
    "مينياوديو_فولوم_دب_إلى_لينير": "miniaudio.volume_db_to_linear",
    "مينياوديو_فولوم_لينير_إلى_دب": "miniaudio.volume_linear_to_db",
    "مينياوديو_كابتور_ديفيك": "miniaudio.CaptureDevice",
    "مينياوديو_كابتور_ديفيك_بدء": "miniaudio.CaptureDevice.start",
    "مينياوديو_كونفيرت_عينة_فورمات": "miniaudio.convert_sample_format",
    "مينياوديو_كونفيرت_فراميس": "miniaudio.convert_frames",
    "مينياوديو_ليب_فيرسيون": "miniaudio.lib_version",
    "مينياوديو_مب_3_اقرأ_س_16": "miniaudio.mp3_read_s16",
    "مينياوديو_مب_3_اقرأ_ف_32": "miniaudio.mp3_read_f32",
    "مينياوديو_مب_3_اقرأ_ملف_س_16": "miniaudio.mp3_read_file_s16",
    "مينياوديو_مب_3_اقرأ_ملف_ف_32": "miniaudio.mp3_read_file_f32",
    "مينياوديو_مب_3_تدفق_ملف": "miniaudio.mp3_stream_file",
    "مينياوديو_مب_3_جلب_معلومات": "miniaudio.mp3_get_info",
    "مينياوديو_مب_3_جلب_ملف_معلومات": "miniaudio.mp3_get_file_info",
    "مينياوديو_مجرد_ديفيك": "miniaudio.AbstractDevice",
    "مينياوديو_مجرد_ديفيك_أغلق": "miniaudio.AbstractDevice.close",
    "مينياوديو_مجرد_ديفيك_إيقاف": "miniaudio.AbstractDevice.stop",
    "مينياوديو_مجرد_ديفيك_بدء": "miniaudio.AbstractDevice.start",
    "مينياوديو_مجرد_ديفيك_جلب_ماستير_فولوم": "miniaudio.AbstractDevice.get_master_volume",
    "مينياوديو_مجرد_ديفيك_ضبط_ماستير_فولوم": "miniaudio.AbstractDevice.set_master_volume",
    "مينياوديو_ملف_فورمات": "miniaudio.FileFormat",
    "مينياوديو_مينياوديو_خطأ": "miniaudio.MiniaudioError",
    "مينياوديو_نويس_نوع": "miniaudio.NoiseType",
    "مينياوديو_هل_باكيند_ينابليد": "miniaudio.is_backend_enabled",
    "مينياوديو_هل_لوباك_سوبورتيد": "miniaudio.is_loopback_supported",
    "مينياوديو_واف_اقرأ_س_16": "miniaudio.wav_read_s16",
    "مينياوديو_واف_اقرأ_س_32": "miniaudio.wav_read_s32",
    "مينياوديو_واف_اقرأ_ف_32": "miniaudio.wav_read_f32",
    "مينياوديو_واف_اقرأ_ملف_س_16": "miniaudio.wav_read_file_s16",
    "مينياوديو_واف_اقرأ_ملف_س_32": "miniaudio.wav_read_file_s32",
    "مينياوديو_واف_اقرأ_ملف_ف_32": "miniaudio.wav_read_file_f32",
    "مينياوديو_واف_اكتب_ملف": "miniaudio.wav_write_file",
    "مينياوديو_واف_تدفق_ملف": "miniaudio.wav_stream_file",
    "مينياوديو_واف_جلب_معلومات": "miniaudio.wav_get_info",
    "مينياوديو_واف_جلب_ملف_معلومات": "miniaudio.wav_get_file_info",
    "مينياوديو_واف_ملف_اقرأ_تدفق": "miniaudio.WavFileReadStream",
    "مينياوديو_واف_ملف_اقرأ_تدفق_أغلق": "miniaudio.WavFileReadStream.close",
    "مينياوديو_واف_ملف_اقرأ_تدفق_اقرأ": "miniaudio.WavFileReadStream.read",
    "مينياوديو_وافيفورم_نوع": "miniaudio.WaveformType",
    "مينياوديو_ويدث_فروم_فورمات": "miniaudio.width_from_format",
    "مينياوديو_يك_كاست_كلينت": "miniaudio.IceCastClient",
    "مينياوديو_يك_كاست_كلينت_أغلق": "miniaudio.IceCastClient.close",
    "مينياوديو_يك_كاست_كلينت_اقرأ": "miniaudio.IceCastClient.read",
    "مينياوديو_يك_كاست_كلينت_بارس_ميتاداتا": "miniaudio.IceCastClient.parse_metadata",
    "مينياوديو_يك_كاست_كلينت_ديتيرمين_اوديو_فورمات": "miniaudio.IceCastClient.determine_audio_format",
}

MINIAUDIO_CONSTS = {
    "مينياوديو_يك_كاست_كلينت_BLOCK_SIZE": "miniaudio.IceCastClient.BLOCK_SIZE",
    "مينياوديو_يك_كاست_كلينت_بوفير_SIZE": "miniaudio.IceCastClient.BUFFER_SIZE",
}

IMPORT_MODULES = ['miniaudio']
IMPORT_CHECK = r"(?<![\w.])(?:miniaudio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINIAUDIO_HELP = [
    "# miniaudio - مكتبة miniaudio للغة APL",
]

_MINIAUDIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _miniaudio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINIAUDIO_CONSTS:
        return MINIAUDIO_CONSTS[word]
    if word in MINIAUDIO_FUNCS:
        return MINIAUDIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINIAUDIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINIAUDIO_TOKEN.sub(_miniaudio_replace, text)
