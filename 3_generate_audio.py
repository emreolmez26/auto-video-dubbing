import json
import os
import asyncio
import edge_tts

# --- AYARLAR ---
# DEĞİŞİKLİK BURADA: Ahmet yerine Emel yaptık
VOICE = "tr-TR-EmelNeural"  
INPUT_FILE = "translation_tr.json"
OUTPUT_FOLDER = "audio_segments"

async def generate_audio():
    # Klasör yoksa oluştur
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    # JSON dosyasını oku
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("❌ HATA: 'translation_tr.json' dosyası bulunamadı!")
        return

    print(f"🎤 Kadın Sesi (Emel) ile Seslendirme Başlıyor...")
    print("-" * 40)

    for i, item in enumerate(data):
        text = item['translated_text']
        file_name = f"segment_{i}.mp3"
        save_path = os.path.join(OUTPUT_FOLDER, file_name)
        
        # Dosya varsa silip yeniden yazsın (Eski erkek sesleri kalsın istemeyiz)
        if os.path.exists(save_path):
            os.remove(save_path)

        print(f"🔊 Üretiliyor ({i+1}/{len(data)}): {text[:40]}...")
        
        communicate = edge_tts.Communicate(text, VOICE)
        await communicate.save(save_path)

    print("-" * 40)
    print(f"✅ TÜM SESLER YENİLENDİ: {OUTPUT_FOLDER} klasörüne bak.")

if __name__ == "__main__":
    asyncio.run(generate_audio())