from moviepy.editor import TextClip, concatenate_videoclips
import pyttsx3
import os

ai_texts = [
    "Assalomu alaykum! Men suniy intellektman.",
    "Sizga qanday yordam bera olishim mumkin?",
    "Ismingizni ayting, iltimos.",
    "Juda yaxshi! Men siz bilan suhbatdan mamnunman."
]

# Ovoz yaratish
engine = pyttsx3.init()
for i, text in enumerate(ai_texts):
    engine.save_to_file(text, f"ai_audio_{i}.mp3")
engine.runAndWait()

# Video qismlarini yasash
clips = []
for i, text in enumerate(ai_texts):
    txt_clip = TextClip(text, fontsize=50, color='white', size=(1000, 250), bg_color='black', duration=4)
    txt_clip = txt_clip.set_audio(f"ai_audio_{i}.mp3")
    clips.append(txt_clip)

# Hammasini birlashtirib video qilish
final_video = concatenate_videoclips(clips)
final_video.write_videofile("ai_speaking_video.mp4", fps=24)
