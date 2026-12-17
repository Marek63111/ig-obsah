"""Z grafík príspevku spraví krátke video pre TikTok (1080x1920, 30 fps, MP4 H.264).

Použitie: python3 video.py PRIECINOK PREFIX VYSTUP.mp4 [HUDBA]
  napr.   python3 video.py ../2026-12-v2 05-kluky ../tiktok/2026-12-v2/05-kluky.mp4 energia
  HUDBA = energia | chill | drive (súbory v nastroje/hudba, vlastná hudba z hudba.py); bez nej sa vyberie podľa názvu.

- Kolotoč (viac snímok): čas snímky podľa dĺžky textu (PREFIX-znaky.json z gen.py), aby ho bežný človek stihol prečítať
  (od 16. 12. 2026; predtým mala každá snímka 3,6 s a dlhšie texty sa nedali prečítať). Plynulé prelínanie, jemné priblíženie.
- Jedna grafika: ~9 s (aby sa dal prečítať celý text), pomalé priblíženie.
- Hore zlatý ukazovateľ priebehu (koľko snímok ešte ostáva).
Hudba je vlastná (nastroje/hudba.py), cudziu nepoužívame – TikTok by ju mohol stlmiť.
"""
import glob, json, os, subprocess, sys, zlib
from PIL import Image, ImageDraw

W, H, FPS = 1080, 1920, 30
BG = (8, 8, 7)          # ako web (#080807)
ACC = (242, 193, 78)    # zlatá (#f2c14e)
TRACK = (42, 41, 37)
FADE = 0.45          # s prelínania medzi snímkami
ZOOM = 0.035         # o koľko sa snímka priblíži počas zobrazenia


CITANIE = 18          # znakov za sekundu – pohodlné čítanie textu na obrazovke (titulky mávajú 15 – 20)


def slide_times(n, znaky=None):
    """Čas každej snímky. znaky = počet znakov textu na snímkach; bez nich pevný čas."""
    if n == 1:
        return [9.0]
    if not znaky or len(znaky) != n:
        return [3.0] + [6.0] * (n - 1)
    t = [1.0 + z / CITANIE for z in znaky]
    t = [min(max(x, 4.0), 21.0) for x in t]
    t[0] = min(max(1.0 + znaky[0] / CITANIE, 3.0), 5.0)     # obálka: rýchly začiatok
    t[-1] = min(t[-1], 5.0)                                 # záverečná výzva netreba čítať celú
    return [round(x, 1) for x in t]


def frame(img, t_local, dur):
    """Snímka v čase t_local (0..dur) s jemným priblížením, vložená do 9:16 plátna."""
    z = 1 + ZOOM * (t_local / dur)
    w, h = int(img.width * z), int(img.height * z)
    im = img.resize((w, h), Image.BICUBIC)
    left, top = (w - img.width) // 2, (h - img.height) // 2
    return im.crop((left, top, left + img.width, top + img.height))


def main(folder, prefix, out, hudba=None):
    files = sorted(glob.glob(os.path.join(folder, f"{prefix}-[0-9]*.png")) + glob.glob(os.path.join(folder, f"{prefix}-[0-9]*.jpg")),
                   key=lambda p: int(p.rsplit("-", 1)[1].split(".")[0]))
    if not files:
        sys.exit(f"Žiadne grafiky {prefix}-*.png v {folder}")
    imgs = [Image.open(f).convert("RGB").resize((1080, 1350)) for f in files]
    if len(imgs) > 1 and "tyzden" in folder:   # starý dizajn: skryť „Potiahni →“ (nový dizajn má na to samostatnú obálku bez šípky)
        ImageDraw.Draw(imgs[0]).rectangle((700, 1195, 1080, 1290), fill=BG)
    jz = os.path.join(folder, f"{prefix}-znaky.json")
    durs = slide_times(len(imgs), json.load(open(jz)) if os.path.exists(jz) else None)
    starts = [sum(durs[:i]) for i in range(len(durs))]
    total = sum(durs)
    y0 = (H - 1350) // 2

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    stopy = ["energia", "chill", "drive"]
    if not hudba:
        hudba = stopy[zlib.crc32(prefix.encode()) % 3]
    track = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hudba", f"{hudba}.m4a")
    audio_in = ["-stream_loop", "-1", "-i", track] if os.path.exists(track) else \
               ["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"]
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *audio_in,
         "-map", "0:v", "-map", "1:a", "-af", f"afade=t=in:d=0.3,afade=t=out:st={max(0, total - 1.6):.2f}:d=1.6",
         "-t", f"{total:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out],
        stdin=subprocess.PIPE)

    for k in range(int(total * FPS)):
        t = k / FPS
        i = max(j for j in range(len(imgs)) if starts[j] <= t)
        cur = frame(imgs[i], t - starts[i], durs[i])
        # prelínanie do ďalšej snímky na konci aktuálnej
        if i + 1 < len(imgs) and t > starts[i] + durs[i] - FADE:
            a = (t - (starts[i] + durs[i] - FADE)) / FADE
            nxt = frame(imgs[i + 1], 0, durs[i + 1])
            cur = Image.blend(cur, nxt, a)
        canvas = Image.new("RGB", (W, H), BG)
        canvas.paste(cur, (0, y0))
        d = ImageDraw.Draw(canvas)
        # ukazovateľ priebehu
        if len(imgs) > 1:
            gap, n = 14, len(imgs)
            seg = (W - 180 - gap * (n - 1)) / n
            for j in range(n):
                x = 90 + j * (seg + gap)
                d.rounded_rectangle((x, 170, x + seg, 180), 5, fill=TRACK)
                if j < i:
                    fill = 1
                elif j == i:
                    fill = min(1, (t - starts[i]) / durs[i])
                else:
                    fill = 0
                if fill > 0:
                    d.rounded_rectangle((x, 170, x + max(10, seg * fill), 180), 5, fill=ACC)
        else:
            d.rounded_rectangle((90, 170, 90 + (W - 180) * (t / total), 180), 5, fill=ACC)
        ff.stdin.write(canvas.tobytes())
    ff.stdin.close()
    ff.wait()
    print(f"{out}: {len(imgs)} snímok, {total:.1f} s {durs}, hudba: {hudba}")


if __name__ == "__main__":
    main(*sys.argv[1:5])
