import json
from deep_translator import GoogleTranslator

def translate_text():
    print("🌍 Çeviri işlemi başlıyor (Google Translate Altyapısı)...")

    # 1. JSON dosyasını oku
    try:
        with open("transcription.json", "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("❌ HATA: 'transcription.json' bulunamadı. Önce 1. adımı çalıştırın.")
        return

    translated_data = []
    translator = GoogleTranslator(source='auto', target='tr')

    # 2. Her cümleyi çevir
    for item in data:
        original_text = item['text']
        
        # Çeviri yap
        try:
            tr_text = translator.translate(original_text)
        except Exception as e:
            print(f"Çeviri hatası: {e}")
            tr_text = original_text # Hata olursa orijinalini bırak

        print(f"🇬🇧: {original_text}")
        print(f"🇹🇷: {tr_text}")
        print("-" * 30)
        
        # Yeni veriyi hazırla
        item['translated_text'] = tr_text
        translated_data.append(item)

    # 3. Yeni JSON olarak kaydet
    output_file = "translation_tr.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(translated_data, f, ensure_ascii=False, indent=4)
    
    print(f"✅ Çeviri bitti! Dosya: {output_file}")
    print("⚠️ MÜHENDİS NOTU: Oluşan JSON dosyasını açıp teknik terimleri (API vb.) kontrol etmeyi unutma!")

if __name__ == "__main__":
    translate_text()