# usage: words.py <audio> <out.txt>   word times with faster-whisper if it is installed, else HyperFrames' transcriber
import sys, json, subprocess, tempfile, importlib.util, shutil
from pathlib import Path
src, out = sys.argv[1], Path(sys.argv[2]); hub = Path.home() / ".cache/huggingface/hub"
model = next((m for m in ("large-v3", "medium") if (hub / f"models--Systran--faster-whisper-{m}").exists()), None)
if importlib.util.find_spec("faster_whisper"):
    from faster_whisper import WhisperModel
    model = model or "medium"; print(f"transcribing with faster-whisper {model} (first use downloads the model)...", flush=True)
    seg, _ = WhisperModel(model, device="cpu", compute_type="int8").transcribe(src, language="ms", word_timestamps=True)
    W = [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]
else:
    d = tempfile.mkdtemp(); subprocess.run([shutil.which("npx") or "npx", "-y", "hyperframes", "transcribe", src, "--dir", d, "--model", "small", "--language", "ms"], check=True)
    j = json.loads((Path(d) / "transcript.json").read_text(encoding="utf-8")); W = [(w["start"], w["end"], w.get("text", w.get("word", ""))) for w in (j["words"] if isinstance(j, dict) else j)]
txt = "\n".join(f"{a:7.2f} {b:7.2f}  {t}" for a, b, t in W); out.write_text(txt + "\n", encoding="utf-8"); print(txt); print(f"{len(W)} words -> {out}")
