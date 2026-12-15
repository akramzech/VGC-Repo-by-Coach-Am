import json, sys
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
seg, info = m.transcribe("build/voice16k.wav", language="ms", word_timestamps=True, vad_filter=False, beam_size=5)
words = []; lines = []
for s in seg:
    lines.append((round(s.start, 2), round(s.end, 2), s.text.strip()))
    for w in s.words: words.append([w.word.strip(), round(w.start, 2), round(w.end, 2)])
json.dump(words, open("build/words_raw.json", "w"), ensure_ascii=False)
for l in lines: print(l)
