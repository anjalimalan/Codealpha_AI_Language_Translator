import customtkinter as ctk
from deep_translator import GoogleTranslator
import pyttsx3
history = []

def translate():
    text = input_text.get("1.0", "end").strip()

    src = source_lang.get()
    dest = target_lang.get()

    try:
        translated = GoogleTranslator(
            source=src,
            target=dest
        ).translate(text)

        output_text.delete("1.0", "end")
        output_text.insert("end", translated)

        words = len(text.split())
        characters = len(text)

        counter_label.configure(
        text=f"Words: {words} | Characters: {characters}"
        )

        history.append(
            text + " → " + translated
        )

        history_box.delete("1.0", "end")

        for item in history:
            history_box.insert(
                "end",
                item + "\n"
            )

    except Exception:
        output_text.delete("1.0", "end")
        output_text.insert(
            "end",
            "Translation Error"
        )


def copy_text():
    root.clipboard_clear()

    root.clipboard_append(
        output_text.get(
            "1.0",
            "end"
        )
    )


def clear_text():
    input_text.delete(
        "1.0",
        "end"
    )

    output_text.delete(
        "1.0",
        "end"
    )


def swap_language():
    s = source_lang.get()
    t = target_lang.get()

    source_lang.set(t)
    target_lang.set(s)


def save_text():
    with open(
        "translation.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            output_text.get(
                "1.0",
                "end"
            )
        )

def speak_text():
    from gtts import gTTS
    from playsound import playsound
    import time
    import os

    lang_code = {
        "english": "en",
        "hindi": "hi",
        "bengali": "bn",
        "telugu": "te",
        "marathi": "mr",
        "urdu": "ur",
        "french": "fr",
        "german": "de",
        "spanish": "es",
        "japanese": "ja",
        "korean": "ko",
        "chinese (simplified)": "zh-CN",
        "arabic": "ar",
        "russian": "ru",
        "italian": "it",
        "portuguese": "pt",
        "turkish": "tr",
        "dutch": "nl",
        "greek": "el",
        "thai": "th"
    }

    text = output_text.get("1.0", "end").strip()

    if text:
        target = target_lang.get()

        filename = f"voice_{int(time.time()*1000)}.mp3"

        tts = gTTS(
            text=text,
            lang=lang_code.get(target, "en")
        )

        tts.save(filename)

        playsound(filename)

        try:
            os.remove(filename)
        except:
            pass



def toggle_mode():
    current = ctk.get_appearance_mode()

    if current == "Light":
        ctk.set_appearance_mode("dark")
    else:
        ctk.set_appearance_mode("light")


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.configure(fg_color="#0B1120")
root.title("🌍 AI Language Translator")
root.geometry("1200x950")

main_frame = ctk.CTkScrollableFrame(root)
main_frame.pack(fill="both", expand=True)


# Header
title = ctk.CTkLabel(
    main_frame,
    text="🌍 AI LANGUAGE TRANSLATOR",
    font=("Segoe UI", 42, "bold"),
    text_color="#F472B6"
)
title.pack(pady=(20,5))

subtitle = ctk.CTkLabel(
    main_frame,
    text="🌐 Translate • 🔊 Listen • 💾 Save • 📜 History",
    font=("Segoe UI",18,"bold"),
    text_color="#38BDF8"

)
subtitle.pack(pady=(0,20))

status_label = ctk.CTkLabel(
    main_frame,
    text="🟢 Ready to Translate",
    font=("Segoe UI",15,"bold"),
    text_color="#22C55E"
)

status_label.pack(pady=5)

# Input Card
input_frame = ctk.CTkFrame(
    main_frame,
    corner_radius=20,
    border_width=2,
    border_color="#D946EF",
    fg_color="#111827"
)
input_frame.pack(fill="x", padx=25, pady=10)

input_label = ctk.CTkLabel(
    input_frame,
    text="📝 Input Text",
    font=("Segoe UI",22,"bold"),
    text_color="#E879F9"
)
input_label.pack(anchor="w", padx=20, pady=10)

input_text = ctk.CTkTextbox(
    input_frame,
    height=180
    
)
input_text.pack(fill="x", padx=20, pady=(0,20))

# Language Card

lang_frame = ctk.CTkFrame(
    main_frame,
    corner_radius=20,
    border_width=2,
    border_color="#3B82F6",
    fg_color="#111827"

)
lang_frame.pack(fill="x", padx=25, pady=10)

languages = [
    "english",
    "hindi",
    "bengali",
    "telugu",
    "marathi",
    "urdu",
    "french",
    "german",
    "spanish",
    "japanese",
    "korean",
    "chinese (simplified)",
    "arabic",
    "russian",
    "italian",
    "portuguese",
    "turkish",
    "dutch",
    "greek",
    "thai"
]

source_label = ctk.CTkLabel(
    lang_frame,
    text="🌐 SOURCE LANGUAGE",
    font=("Arial",18,"bold"),
    text_color="#22C55E"
)
source_label.grid(row=0,column=0,padx=30,pady=15)

target_label = ctk.CTkLabel(
    lang_frame,
    text="🎯 TARGET LANGUAGE",
    font=("Arial",18,"bold"),
    text_color="#F59E0B"
)
target_label.grid(row=0,column=2,padx=30,pady=15)

source_lang = ctk.CTkComboBox(
    lang_frame,
    values=languages,
    width=250
)
source_lang.set("english")
source_lang.grid(row=1,column=0,padx=30,pady=15)

swap_btn = ctk.CTkButton(
    lang_frame,
    text="⇄",
    width=60,
    height=40,
    command=swap_language
    
    
)
swap_btn.grid(row=1,column=1,padx=20)

target_lang = ctk.CTkComboBox(
    lang_frame,
    values=languages,
    width=250
)
target_lang.set("hindi")
target_lang.grid(row=1,column=2,padx=30,pady=15)

# Button Card

button_frame = ctk.CTkFrame(
    main_frame,
    corner_radius=20,
    border_width=2,
    border_color="#F59E0B",
    fg_color="#111827"
)
button_frame.pack(fill="x", padx=25, pady=15)

button_frame.grid_columnconfigure(0, weight=1)
button_frame.grid_columnconfigure(1, weight=1)
button_frame.grid_columnconfigure(2, weight=1)

translate_btn = ctk.CTkButton(
    button_frame,
    text="🌍 Translate",
    width=200,
    height=50,
    command=translate
)
translate_btn.grid(row=0,column=0,padx=15,pady=15)

copy_btn = ctk.CTkButton(
    button_frame,
    text="📋 Copy",
    width=200,
    height=50,
    command=copy_text
)
copy_btn.grid(row=0,column=1,padx=15,pady=15)

clear_btn = ctk.CTkButton(
    button_frame,
    text="🗑 Clear",
    width=200,
    height=50,
    command=clear_text
)
clear_btn.grid(row=0,column=2,padx=15,pady=15)

save_btn = ctk.CTkButton(
    button_frame,
    text="💾 Save",
    width=200,
    height=50,
    command=save_text
)
save_btn.grid(row=1,column=0,padx=15,pady=15)

speak_btn = ctk.CTkButton(
    button_frame,
    text="🔊 Speak",
    width=200,
    height=50,
    command=speak_text
    
)
speak_btn.grid(row=1,column=1,padx=15,pady=15)

dark_btn = ctk.CTkButton(
    button_frame,
    text="🌓 Theme",
    width=200,
    height=50,
    command=toggle_mode
)
dark_btn.grid(row=1,column=2,padx=15,pady=15)

translate_btn.configure(
    fg_color="#22C55E",
    hover_color="#16A34A"
)

copy_btn.configure(
    fg_color="#3B82F6",
    hover_color="#2563EB"
)

clear_btn.configure(
    fg_color="#EF4444",
    hover_color="#DC2626"
)

save_btn.configure(
    fg_color="#8B5CF6",
    hover_color="#7C3AED"
)

speak_btn.configure(
    fg_color="#14B8A6",
    hover_color="#0F766E"
)

dark_btn.configure(
    fg_color="#F59E0B",
    hover_color="#D97706"
)

# Output Card

output_frame = ctk.CTkFrame(
    main_frame,
    corner_radius=20,
    border_width=2,
    border_color="#14B8A6",
    fg_color="#111827"
)
output_frame.pack(fill="x", padx=25, pady=10)

output_label = ctk.CTkLabel(
    output_frame,
    text="🌐 TRANSLATED TEXT",
    font=("Arial",20,"bold"),
    text_color="#38BDF8"
)
output_label.pack(anchor="w", padx=20, pady=10)

output_text = ctk.CTkTextbox(
    output_frame,
    height=150
)
output_text.pack(fill="x", padx=20, pady=(0,20))

counter_label = ctk.CTkLabel(
    output_frame,
    text="Words: 0 | Characters: 0",
    font=("Arial",14)
)

counter_label.pack(pady=(0,10))

# History Card

history_frame = ctk.CTkFrame(
    main_frame,
    corner_radius=20,
    border_width=2,
    border_color="#EC4899",
    fg_color="#111827"

)
history_frame.pack(fill="x", padx=25, pady=10)

history_label = ctk.CTkLabel(
    history_frame,
    text="📜 TRANSLATION HISTORY",
    font=("Arial",20,"bold"),
    text_color="#EC4899"
)
history_label.pack(anchor="w", padx=20, pady=10)

history_box = ctk.CTkTextbox(
    history_frame,
    height=120
)
history_box.pack(fill="x", padx=20, pady=(0,20))

footer = ctk.CTkLabel(
    main_frame,
    text="CodeAlpha Internship Project",
    font=("Segoe UI",12)
)

footer.pack(pady=15)

root.mainloop()