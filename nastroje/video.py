"""Z grafík príspevku spraví krátke video pre TikTok (1080x1920, 30 fps, MP4 H.264).

Použitie: python3 video.py PRIECINOK PREFIX VYSTUP.mp4
  napr.   python3 video.py ../2026-12-tyzden2 01-kluky ../tiktok/2026-12-tyzden2/01-kluky.mp4

- Kolotoč (viac snímok): každá snímka ~3,5 s, plynulé prelínanie, jemné priblíženie.
- Jedna grafika: ~9 s (aby sa dal prečítať celý text), pomalé priblíženie.
- Hore limetkový ukazovateľ priebehu (koľko snímok ešte ostáva).
Video je bez zvuku – hudbu cez Buffer pridať nejde a cudziu hudbu nepoužívame.
"""
import glob, os, subprocess, sys
from PIL import Image, ImageDraw

W, H, FPS = 1080, 1920, 30
BG = (15, 17, 21)
ACC = (184, 243, 74)
TRACK = (40, 44, 52)
FADE = 0.45          # s prelínania medzi snímkami
ZOOM = 0.035         # o koľko sa snímka priblíži počas zobrazenia


def slide_times(n):
    if n == 1:
        return [9.0]
    return [3.0] + [3.6] * (n - 1)   # titulná snímka kratšia


def frame(img, t_local, dur):
    """Snímka v čase t_local (0..dur) s jemným priblížením, vložená do 9:16 plátna."""
    z = 1 + ZOOM * (t_local / dur)
    w, h = int(img.width * z), int(img.height * z)
    im = img.resize((w, h), Image.BICUBIC)
    left, top = (w - img.width) // 2, (h - img.height) // 2
    return im.crop((left, top, left + img.width, top + img.height))


def main(folder, prefix, out):
    files = sorted(glob.glob(os.path.join(folder, f"{prefix}-*.png")),
                   key=lambda p: int(p.rsplit("-", 1)[1].split(".")[0]))
    if not files:
        sys.exit(f"Žiadne grafiky {prefix}-*.png v {folder}")
    imgs = [Image.open(f).convert("RGB").resize((1080, 1350)) for f in files]
    if len(imgs) > 1:   # „Potiahni →“ na titulnej snímke vo videu nedáva zmysel, video sa posúva samo
        ImageDraw.Draw(imgs[0]).rectangle((700, 1195, 1080, 1290), fill=BG)
    durs = slide_times(len(imgs))
    starts = [sum(durs[:i]) for i in range(len(durs))]
    total = sum(durs)
    y0 = (H - 1350) // 2

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
         "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", out],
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
    print(f"{out}: {len(imgs)} snímok, {total:.1f} s")


if __name__ == "__main__":
    main(*sys.argv[1:4])
