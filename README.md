Last updated: 2026-12-04

# مكتبة miniaudio للغة APL

مكتبة miniaudio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `miniaudio`.

## التثبيت

```
عمار مكتبة تحميل miniaudio
```

أو من داخل مشروعك:

```apl
استورد miniaudio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `miniaudio`، فلازم تكون متسطبة:

```
pip install miniaudio
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 96، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مينياوديو_ابحث_وريجين` | `miniaudio.SeekOrigin` | دالة |
| `مينياوديو_اقرأ_ملف` | `miniaudio.read_file` | دالة |
| `مينياوديو_باكيند` | `miniaudio.Backend` | دالة |
| `مينياوديو_بليباك_ديفيك` | `miniaudio.PlaybackDevice` | دالة |
| `مينياوديو_بليباك_ديفيك_بدء` | `miniaudio.PlaybackDevice.start` | دالة |
| `مينياوديو_تدفق_أي` | `miniaudio.stream_any` | دالة |
| `مينياوديو_تدفق_بولسيواف` | `miniaudio.stream_pulsewave` | دالة |
| `مينياوديو_تدفق_راو_بكم_ميموري` | `miniaudio.stream_raw_pcm_memory` | دالة |
| `مينياوديو_تدفق_ملف` | `miniaudio.stream_file` | دالة |
| `مينياوديو_تدفق_ميموري` | `miniaudio.stream_memory` | دالة |
| `مينياوديو_تدفق_نويس` | `miniaudio.stream_noise` | دالة |
| `مينياوديو_تدفق_وافيفورم` | `miniaudio.stream_waveform` | دالة |
| `مينياوديو_تدفق_ويث_كالباكس` | `miniaudio.stream_with_callbacks` | دالة |
| `مينياوديو_تشانيل_ميكس_نمط` | `miniaudio.ChannelMixMode` | دالة |
| `مينياوديو_ثريد_بريوريتي` | `miniaudio.ThreadPriority` | دالة |
| `مينياوديو_جلب_ملف_معلومات` | `miniaudio.get_file_info` | دالة |
| `مينياوديو_جلب_ينابليد_باكيندس` | `miniaudio.get_enabled_backends` | دالة |
| `مينياوديو_جينيرات_بولسيواف` | `miniaudio.generate_pulsewave` | دالة |
| `مينياوديو_جينيرات_نويس` | `miniaudio.generate_noise` | دالة |
| `مينياوديو_جينيرات_وافيفورم` | `miniaudio.generate_waveform` | دالة |
| `مينياوديو_دوبليكس_تدفق` | `miniaudio.DuplexStream` | دالة |
| `مينياوديو_دوبليكس_تدفق_بدء` | `miniaudio.DuplexStream.start` | دالة |
| `مينياوديو_ديثير_نمط` | `miniaudio.DitherMode` | دالة |
| `مينياوديو_ديفيسيس` | `miniaudio.Devices` | دالة |
| `مينياوديو_ديفيسيس_جلب_بليباكس` | `miniaudio.Devices.get_playbacks` | دالة |
| `مينياوديو_ديفيسيس_جلب_كابتوريس` | `miniaudio.Devices.get_captures` | دالة |
| `مينياوديو_ديفيك_نوع` | `miniaudio.DeviceType` | دالة |
| `مينياوديو_ديكود` | `miniaudio.decode` | دالة |
| `مينياوديو_ديكود_خطأ` | `miniaudio.DecodeError` | دالة |
| `مينياوديو_ديكود_ملف` | `miniaudio.decode_file` | دالة |
| `مينياوديو_ديكوديد_ساوند_ملف` | `miniaudio.DecodedSoundFile` | دالة |
| `مينياوديو_ساوند_ملف_معلومات` | `miniaudio.SoundFileInfo` | دالة |
| `مينياوديو_ستريمابل_ساورك` | `miniaudio.StreamableSource` | دالة |
| `مينياوديو_ستريمابل_ساورك_أغلق` | `miniaudio.StreamableSource.close` | دالة |
| `مينياوديو_ستريمابل_ساورك_ابحث` | `miniaudio.StreamableSource.seek` | دالة |
| `مينياوديو_ستريمابل_ساورك_اقرأ` | `miniaudio.StreamableSource.read` | دالة |
| `مينياوديو_عينة_فورمات` | `miniaudio.SampleFormat` | دالة |
| `مينياوديو_فلاك_اقرأ_س_16` | `miniaudio.flac_read_s16` | دالة |
| `مينياوديو_فلاك_اقرأ_س_32` | `miniaudio.flac_read_s32` | دالة |
| `مينياوديو_فلاك_اقرأ_ف_32` | `miniaudio.flac_read_f32` | دالة |
| `مينياوديو_فلاك_اقرأ_ملف_س_16` | `miniaudio.flac_read_file_s16` | دالة |
| `مينياوديو_فلاك_اقرأ_ملف_س_32` | `miniaudio.flac_read_file_s32` | دالة |
| `مينياوديو_فلاك_اقرأ_ملف_ف_32` | `miniaudio.flac_read_file_f32` | دالة |
| `مينياوديو_فلاك_تدفق_ملف` | `miniaudio.flac_stream_file` | دالة |
| `مينياوديو_فلاك_جلب_معلومات` | `miniaudio.flac_get_info` | دالة |
| `مينياوديو_فلاك_جلب_ملف_معلومات` | `miniaudio.flac_get_file_info` | دالة |
| `مينياوديو_فوربيس_اقرأ` | `miniaudio.vorbis_read` | دالة |
| `مينياوديو_فوربيس_اقرأ_ملف` | `miniaudio.vorbis_read_file` | دالة |
| `مينياوديو_فوربيس_تدفق_ملف` | `miniaudio.vorbis_stream_file` | دالة |
| `مينياوديو_فوربيس_جلب_معلومات` | `miniaudio.vorbis_get_info` | دالة |
| `مينياوديو_فوربيس_جلب_ملف_معلومات` | `miniaudio.vorbis_get_file_info` | دالة |
| `مينياوديو_فولوم_دب_إلى_لينير` | `miniaudio.volume_db_to_linear` | دالة |
| `مينياوديو_فولوم_لينير_إلى_دب` | `miniaudio.volume_linear_to_db` | دالة |
| `مينياوديو_كابتور_ديفيك` | `miniaudio.CaptureDevice` | دالة |
| `مينياوديو_كابتور_ديفيك_بدء` | `miniaudio.CaptureDevice.start` | دالة |
| `مينياوديو_كونفيرت_عينة_فورمات` | `miniaudio.convert_sample_format` | دالة |
| `مينياوديو_كونفيرت_فراميس` | `miniaudio.convert_frames` | دالة |
| `مينياوديو_ليب_فيرسيون` | `miniaudio.lib_version` | دالة |
| `مينياوديو_مب_3_اقرأ_س_16` | `miniaudio.mp3_read_s16` | دالة |
| `مينياوديو_مب_3_اقرأ_ف_32` | `miniaudio.mp3_read_f32` | دالة |
| `مينياوديو_مب_3_اقرأ_ملف_س_16` | `miniaudio.mp3_read_file_s16` | دالة |
| `مينياوديو_مب_3_اقرأ_ملف_ف_32` | `miniaudio.mp3_read_file_f32` | دالة |
| `مينياوديو_مب_3_تدفق_ملف` | `miniaudio.mp3_stream_file` | دالة |
| `مينياوديو_مب_3_جلب_معلومات` | `miniaudio.mp3_get_info` | دالة |
| `مينياوديو_مب_3_جلب_ملف_معلومات` | `miniaudio.mp3_get_file_info` | دالة |
| `مينياوديو_مجرد_ديفيك` | `miniaudio.AbstractDevice` | دالة |
| `مينياوديو_مجرد_ديفيك_أغلق` | `miniaudio.AbstractDevice.close` | دالة |
| `مينياوديو_مجرد_ديفيك_إيقاف` | `miniaudio.AbstractDevice.stop` | دالة |
| `مينياوديو_مجرد_ديفيك_بدء` | `miniaudio.AbstractDevice.start` | دالة |
| `مينياوديو_مجرد_ديفيك_جلب_ماستير_فولوم` | `miniaudio.AbstractDevice.get_master_volume` | دالة |
| `مينياوديو_مجرد_ديفيك_ضبط_ماستير_فولوم` | `miniaudio.AbstractDevice.set_master_volume` | دالة |
| `مينياوديو_ملف_فورمات` | `miniaudio.FileFormat` | دالة |
| `مينياوديو_مينياوديو_خطأ` | `miniaudio.MiniaudioError` | دالة |
| `مينياوديو_نويس_نوع` | `miniaudio.NoiseType` | دالة |
| `مينياوديو_هل_باكيند_ينابليد` | `miniaudio.is_backend_enabled` | دالة |
| `مينياوديو_هل_لوباك_سوبورتيد` | `miniaudio.is_loopback_supported` | دالة |
| `مينياوديو_واف_اقرأ_س_16` | `miniaudio.wav_read_s16` | دالة |
| `مينياوديو_واف_اقرأ_س_32` | `miniaudio.wav_read_s32` | دالة |
| `مينياوديو_واف_اقرأ_ف_32` | `miniaudio.wav_read_f32` | دالة |
| `مينياوديو_واف_اقرأ_ملف_س_16` | `miniaudio.wav_read_file_s16` | دالة |
| `مينياوديو_واف_اقرأ_ملف_س_32` | `miniaudio.wav_read_file_s32` | دالة |
| `مينياوديو_واف_اقرأ_ملف_ف_32` | `miniaudio.wav_read_file_f32` | دالة |
| `مينياوديو_واف_اكتب_ملف` | `miniaudio.wav_write_file` | دالة |
| `مينياوديو_واف_تدفق_ملف` | `miniaudio.wav_stream_file` | دالة |
| `مينياوديو_واف_جلب_معلومات` | `miniaudio.wav_get_info` | دالة |
| `مينياوديو_واف_جلب_ملف_معلومات` | `miniaudio.wav_get_file_info` | دالة |
| `مينياوديو_واف_ملف_اقرأ_تدفق` | `miniaudio.WavFileReadStream` | دالة |
| `مينياوديو_واف_ملف_اقرأ_تدفق_أغلق` | `miniaudio.WavFileReadStream.close` | دالة |
| `مينياوديو_واف_ملف_اقرأ_تدفق_اقرأ` | `miniaudio.WavFileReadStream.read` | دالة |
| `مينياوديو_وافيفورم_نوع` | `miniaudio.WaveformType` | دالة |
| `مينياوديو_ويدث_فروم_فورمات` | `miniaudio.width_from_format` | دالة |
| `مينياوديو_يك_كاست_كلينت` | `miniaudio.IceCastClient` | دالة |
| `مينياوديو_يك_كاست_كلينت_أغلق` | `miniaudio.IceCastClient.close` | دالة |
| `مينياوديو_يك_كاست_كلينت_اقرأ` | `miniaudio.IceCastClient.read` | دالة |
| `مينياوديو_يك_كاست_كلينت_بارس_ميتاداتا` | `miniaudio.IceCastClient.parse_metadata` | دالة |
| `مينياوديو_يك_كاست_كلينت_ديتيرمين_اوديو_فورمات` | `miniaudio.IceCastClient.determine_audio_format` | دالة |
| `مينياوديو_يك_كاست_كلينت_BLOCK_SIZE` | `miniaudio.IceCastClient.BLOCK_SIZE` | ثابت |
| `مينياوديو_يك_كاست_كلينت_بوفير_SIZE` | `miniaudio.IceCastClient.BUFFER_SIZE` | ثابت |
