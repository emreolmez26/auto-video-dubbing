import os
from faster_whisper import WhisperModel
import json
import time

# --- AYARLAR ---
VIDEO_FILE = "input.mp4" 
MODEL_SIZE = "small" # GTX 1650 için 'small' idealdir.

def transcribe_audio():
    start_time = time.time()
    print(f"🚀 Whisper Modeli ({MODEL_SIZE}) GPU'ya yükleniyor...")
    
    # GTX 1650'de VRAM hatası almamak için int8 kullanıyoruz
    try:
        model = WhisperModel(MODEL_SIZE, device="cuda", compute_type="int8_float16")
    except Exception as e:
        print(f"⚠️ GPU Hatası: {e}")
        print("🔄 CPU moduna geçiliyor (Biraz yavaş olabilir)...")
        model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")

    print(f"🎤 '{VIDEO_FILE}' işleniyor...")
    
    # Sesi işle
    segments, info = model.transcribe(VIDEO_FILE, beam_size=5)

    output_data = []
    
    print("\n📝 BULUNAN METİNLER:")
    print("-" * 50)
    
    for segment in segments:
        # Ekrana yazdır
        print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}")
        
        # Listeye ekle
        output_data.append({
            "start": segment.start,
            "end": segment.end,
            "text": segment.text.strip()
        })

    # JSON Olarak Kaydet
    with open("transcription.json", "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=4)
    
    end_time = time.time()
    print("-" * 50)
    print(f"✅ İŞLEM TAMAMLANDI! Süre: {end_time - start_time:.2f} saniye.")
    print(f"📁 Dosya oluşturuldu: transcription.json")

if __name__ == "__main__":
    if os.path.exists(VIDEO_FILE):
        transcribe_audio()
    else:
        print(f"❌ HATA: '{VIDEO_FILE}' bulunamadı! Lütfen klasöre bir video atıp adını değiştirin.")