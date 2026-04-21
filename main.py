import grapheme

text = "தமிழ் மொழி அழகானது. வணக்கம்!"

masked = "".join("X" if not g.isspace() else g for g in grapheme.graphemes(text))

print(text)
print(masked)
