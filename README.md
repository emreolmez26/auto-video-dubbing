# 🌍 Video Babel

Otomatik video çeviri ve dublaj pipeline'ı. Videolarınızı farklı dillere çevirin ve AI seslendirmesi ile yeniden oluşturun.

## ✨ Özellikler

- 🎤 **Otomatik Transkripsiyon**: Faster Whisper ile GPU-hızlandırılmış ses metne dönüştürme
- 🌐 **Çeviri**: Google Translate altyapısı ile otomatik çeviri
- 🗣️ **AI Seslendirme**: Edge-TTS ile doğal sesli dublaj
- 🎬 **Video Rendering**: Orijinal video üzerine çevrilmiş sesleri yerleştirme

## 🚀 Kurulum

### Gereksinimler

- Python 3.8+
- NVIDIA GPU (önerilir, CPU ile de çalışır)
- CUDA Toolkit (GPU kullanımı için)

### Bağımlılıkları Yükle

```bash
pip install -r requirements.txt
```

## 📖 Kullanım

### 1. Video Hazırlığı

`input.mp4` adında bir video dosyasını proje klasörüne koyun.

### 2. İşlem Adımları

```bash
# Adım 1: Video sesini metne dönüştür
python 1_transcribe.py

# Adım 2: Metni Türkçe'ye çevir
python 2_translate.py

# Adım 3: Türkçe seslendirme oluştur
python 3_generate_audio.py

# Adım 4: Final videoyu oluştur
python 4_render.py
```

### 3. Sonuç

`FINAL_TURKCE.mp4` dosyanız hazır! 🎉

## ⚙️ Ayarlar

Her script dosyasının başında ayarlar bulunur:

- **1_transcribe.py**: `MODEL_SIZE` (tiny, base, small, medium, large)
- **3_generate_audio.py**: `VOICE` (tr-TR-AhmetNeural, tr-TR-EmelNeural, vb.)

## 🎯 Desteklenen Diller

- Transkripsiyon: 100+ dil (Whisper)
- Çeviri: Google Translate destekli tüm diller
- Seslendirme: Edge-TTS destekli diller

## 🛠️ Teknik Detaylar

- **GPU Desteği**: CUDA ile hızlandırılmış Whisper modeli
- **Bellek Optimizasyonu**: GTX 1650 gibi düşük VRAM için int8 quantization
- **Ses Kalitesi**: Edge-TTS ile doğal Türkçe seslendirme
- **Video İşleme**: MoviePy ile non-destructive editing

## 📋 Proje Yapısı

```
project_babel/
├── 1_transcribe.py       # Whisper transkripsiyon
├── 2_translate.py         # Google Translate çeviri
├── 3_generate_audio.py    # Edge-TTS seslendirme
├── 4_render.py            # Video montajı
├── transcription.json     # Orijinal transkript
├── translation_tr.json    # Çevrilmiş metin
├── audio_segments/        # Oluşturulan ses dosyaları
└── input.mp4             # Kaynak video
```

## 🤝 Katkıda Bulunma

Pull request'ler memnuniyetle karşılanır. Büyük değişiklikler için lütfen önce bir issue açın.

## 📝 Lisans

MIT License

## ⚠️ Önemli Notlar

- İlk çalıştırmada Whisper modeli indirilecektir (~500MB)
- GPU kullanımı önerilir (10x daha hızlı)
- Video dosya boyutu ve uzunluğu işlem süresini etkiler
- İnternet bağlantısı gereklidir (çeviri ve TTS için)

## 🙏 Teşekkürler

- [Faster Whisper](https://github.com/guillaumekln/faster-whisper)
- [Deep Translator](https://github.com/nidhaloff/deep-translator)
- [Edge-TTS](https://github.com/rany2/edge-tts)
- [MoviePy](https://github.com/Zulko/moviepy)
