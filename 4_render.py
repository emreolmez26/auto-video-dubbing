from moviepy.editor import VideoFileClip, AudioFileClip, CompositeAudioClip
import json
import os

# --- AYARLAR ---
VIDEO_FILE = "input.mp4"
JSON_FILE = "translation_tr.json"
AUDIO_FOLDER = "audio_segments"
OUTPUT_FILE = "FINAL_TURKCE.mp4"

def render_video():
    print("🎬 VİDEO MONTAJI (ORİJİNAL HIZ) BAŞLIYOR...")
    
    try:
        video = VideoFileClip(VIDEO_FILE)
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"❌ Dosya hatası: {e}")
        return

    audio_clips = []
    
    print("⏳ Sesler yerleştiriliyor (Hızlandırma yok, doğal akış)...")
    
    for i, item in enumerate(data):
        start_time = item['start']
        
        # Dosya yolunu oluştur
        audio_path = os.path.join(AUDIO_FOLDER, f"segment_{i}.mp3")
        
        if os.path.exists(audio_path):
            audioclip = AudioFileClip(audio_path)
            
            # Sadece başlangıç zamanını ayarla, süreye dokunma
            audioclip = audioclip.set_start(start_time)
            
            audio_clips.append(audioclip)
        else:
            print(f"⚠️ Ses yok: {audio_path}")

    if audio_clips:
        # Sesleri üst üste bindir
        final_audio = CompositeAudioClip(audio_clips)
        
        # Videonun orijinal sesini silip yenisini ekle
        final_video = video.set_audio(final_audio)
        
        print(f"🚀 Render işlemi başladı... ({OUTPUT_FILE})")
        # preset='ultrafast' ile hızlı render
        final_video.write_videofile(OUTPUT_FILE, codec="libx264", audio_codec="aac", fps=video.fps, preset="ultrafast")
        
        print("-" * 50)
        print(f"✅ FINAL_TURKCE.mp4 hazır! Doğal ses, sıfır oynama.")
    else:
        print("❌ Hiçbir ses dosyası bulunamadı!")

if __name__ == "__main__":
    render_video()