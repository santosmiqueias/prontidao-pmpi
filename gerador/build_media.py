import os, re, sys, subprocess, textwrap
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import AULAS

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out"); TMP = os.path.join(ROOT, "tmp")
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
W, H = 720, 1280
NAVY, BLUE, GOLD, WHITE, PALE = (12, 31, 92), (22, 58, 160), (245, 190, 30), (255, 255, 255), (205, 216, 245)
VOICE = ["-v", "mb-br4", "-s", "150", "-p", "60"]

def font(p, s): return ImageFont.truetype(p, s)

def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def slide(aula, idx, total, title, body, path):
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    for y in range(H):  # vertical gradient
        t = y / H; c = tuple(int(NAVY[i] * (1 - t) + BLUE[i] * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    d.rectangle([0, 0, W, 14], fill=GOLD)
    d.text((56, 70), aula["area"].upper(), font=font(B, 24), fill=GOLD)
    d.text((56, 104), f"PM-PI • Soldado • {idx}/{total}", font=font(R, 22), fill=PALE)
    y = 300
    for ln in wrap(d, title, font(B, 54), W - 112):
        d.text((56, y), ln, font=font(B, 54), fill=WHITE); y += 68
    d.rectangle([56, y + 18, 176, y + 26], fill=GOLD); y += 80
    fb = font(R, 38)
    for item in body:
        for ln in wrap(d, item, fb, W - 112):
            d.text((56, y), ln, font=fb, fill=WHITE); y += 52
        y += 18
    d.rounded_rectangle([56, H - 170, W - 56, H - 100], radius=34, fill=WHITE)
    lbl = aula["titulo"]; f = font(B, 24)
    while d.textlength(lbl, font=f) > W - 160: lbl = lbl[:-2]
    if lbl != aula["titulo"]: lbl = lbl.rstrip() + "…"
    d.text((W / 2, H - 135), lbl, font=f, fill=NAVY, anchor="mm")
    im.save(path)

VOZ, VELOCIDADE, PAUSA = "pt-BR-FranciscaNeural", "-10%", 0.45  # pausa em segundos entre frases

def falar(texto, destino):
    """Gera uma frase com edge-tts (com até 4 tentativas)."""
    proxy = ["--proxy", os.environ["HTTPS_PROXY"]] if os.environ.get("HTTPS_PROXY") else []
    for _ in range(4):
        r = subprocess.run(["edge-tts", *proxy, "--voice", VOZ, f"--rate={VELOCIDADE}",
                            "--text", texto, "--write-media", destino], capture_output=True)
        if r.returncode == 0 and os.path.exists(destino) and os.path.getsize(destino) > 1000: return
    raise RuntimeError("tts falhou: " + texto[:40])

def narrar(texto, destino, base):
    """Fala frase por frase, com uma pausa curta entre elas, para a voz não emendar as palavras."""
    frases = [f.strip() for f in re.split(r"(?<=[.!?])\s+", texto) if f.strip()]
    partes = []
    for k, f in enumerate(frases):
        p = os.path.join(TMP, f"{base}-f{k}.mp3"); falar(f, p); partes.append(p)
    entradas, filtro = [], ""
    for k, p in enumerate(partes):
        entradas += ["-i", p]
        filtro += f"[{k}:a]aresample=24000,apad=pad_dur={PAUSA}[a{k}];"
    filtro += "".join(f"[a{k}]" for k in range(len(partes))) + f"concat=n={len(partes)}:v=0:a=1[out]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *entradas, "-filter_complex", filtro,
                    "-map", "[out]", "-c:a", "libmp3lame", "-q:a", "3", destino], check=True)

def build(n, aula):
    tag = aula.get("tag") or f"{n:02d}-{aula['id']}"; parts = []
    for i, (t, body, narr) in enumerate(aula["slides"]):
        png, wav, mp4 = [os.path.join(TMP, f"{tag}-{i}.{e}") for e in ("png", "voz.mp3", "mp4")]
        slide(aula, i + 1, len(aula["slides"]), t, body, png)
        narrar(narr, wav, f"{tag}-{i}")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "25", "-i", png, "-i", wav,
                        "-af", "apad=pad_dur=0.9,aresample=44100", "-shortest", "-c:v", "libx264", "-tune", "stillimage",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", mp4], check=True)
        parts.append(mp4)
    lst = os.path.join(TMP, tag + ".txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    vid = os.path.join(OUT, f"{tag}.mp4"); aud = os.path.join(OUT, f"{tag}.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-vn", "-c:a", "libmp3lame", "-q:a", "4", aud], check=True)
    return tag

if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex:
        for t in ex.map(lambda a: build(*a), enumerate(AULAS, 1)): print("ok", t)
