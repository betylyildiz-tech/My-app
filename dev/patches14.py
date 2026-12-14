# On dördüncü tur: seri sayfasının başlığı "Glow-up" yerine "Streak" (seri).
# - Seri sayfası başlığı: "Your glow-up" → "Your streak", "Start your glow-up" → "Start your streak".
#   Yerleşik sözlüğü olan dillerde: Türkçe "Serin" / "Serini başlat", Fince "Sarjasi" /
#   "Aloita sarja", İsveççe "Din streak" / "Starta din streak". Diğer diller l10n/*.json'dan.
# - Menüdeki boş seri kartı: "Start a glow-up" → "Start a streak".
# 30 günlük program adları ("Skin glow-up" vb.) aynı kalır.
# Geri almak için patches.py'deki patches14 exec satırı kaldırılıp yeniden derlenir.
# patches.py içinden exec ile çalışır.

p("r14-en-title", """      "glow.title": `Your glow-up`,
      "glow.start": `Start your glow-up`,""", """      "glow.title": `Your streak`,
      "glow.start": `Start your streak`,""")
p("r14-tr-title", """        "glow.title": `Glow-up’ın`,
        "glow.start": `Glow-up’ını başlat`,""", """        "glow.title": `Serin`,
        "glow.start": `Serini başlat`,""")
p("r14-fi-title", """        "glow.title": `Glow-upisi`,
        "glow.start": `Aloita glow-up`,""", """        "glow.title": `Sarjasi`,
        "glow.start": `Aloita sarja`,""")
p("r14-sv-title", """        "glow.title": `Din glow-up`,
        "glow.start": `Starta din glow-up`,""", """        "glow.title": `Din streak`,
        "glow.start": `Starta din streak`,""")
p("r14-menu-card", """(0, R.jsx)(`strong`, { children: I(`Start a glow-up`) }, `a`),""",
  """(0, R.jsx)(`strong`, { children: I(`Start a streak`) }, `a`),""")
