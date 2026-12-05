"""Vlastná podkladová hudba do TikTok videí (bez licencií, celá vytvorená v kóde).

Použitie: python3 hudba.py   -> vytvorí nastroje/hudba/energia.m4a, chill.m4a, drive.m4a
Štýly:
  energia – 100 BPM, energický beat (Am – F – C – G)
  chill   – 84 BPM, pokojný lo-fi so zamatovými akordmi (Dm7 – G7 – Cmaj7 – Am7)
  drive   – 120 BPM, tanečný „house“ beat (Em – C – G – D)
"""
import os, subprocess, wave
import numpy as np

SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hudba")


def n2f(n):                      # MIDI číslo -> frekvencia
    return 440.0 * 2 ** ((n - 69) / 12)


class Track:
    def __init__(self, bpm, bars, seed=1):
        self.bpm, self.beat = bpm, 60 / bpm
        self.L = int(SR * self.beat * 4 * bars)
        self.buf = np.zeros((self.L, 2))
        self.rng = np.random.default_rng(seed)

    def add(self, sig, t, gain=1.0, pan=0.0):
        s = int(t * SR)
        if s >= self.L:
            return
        e = min(self.L, s + len(sig))
        x = sig[: e - s] * gain
        self.buf[s:e, 0] += x * (1 - max(0, pan))
        self.buf[s:e, 1] += x * (1 + min(0, pan))

    # ---- nástroje
    def kick(self, punch=1.0, length=.4):
        n = int(length * SR); t = np.arange(n) / SR
        f = 45 + 110 * punch * np.exp(-t * 35)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8) * (1 + .3 * np.exp(-t * 200))

    def snare(self, tone=200, length=.22, noise=.7):
        n = int(length * SR); t = np.arange(n) / SR
        nz = self.rng.standard_normal(n)
        nz = np.diff(np.concatenate([[0], nz]))          # jasnejší šum
        return (nz * noise + np.sin(2 * np.pi * tone * t) * (1 - noise)) * np.exp(-t * 20)

    def clap(self):
        n = int(.25 * SR); t = np.arange(n) / SR
        nz = np.diff(np.concatenate([[0], self.rng.standard_normal(n)]))
        env = np.exp(-t * 25) + .6 * np.exp(-((t - .012) * 300) ** 2) + .5 * np.exp(-((t - .024) * 300) ** 2)
        return nz * env * .6

    def hat(self, open_=False):
        n = int((.22 if open_ else .05) * SR); t = np.arange(n) / SR
        x = np.diff(np.concatenate([[0], self.rng.standard_normal(n)]))
        x = np.diff(np.concatenate([[0], x]))
        return x * np.exp(-t * (11 if open_ else 80)) * .5

    def epiano(self, f, dur):
        n = int(dur * SR); t = np.arange(n) / SR
        s = (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t + .3) + .08 * np.sin(2 * np.pi * 3 * f * t)
             + .5 * np.sin(2 * np.pi * f * 1.003 * t))
        trem = 1 + .12 * np.sin(2 * np.pi * 4.5 * t)
        return s * trem * np.minimum(1, t / .008) * np.exp(-t / (dur * .9)) * .5

    def pad(self, f, dur):
        n = int(dur * SR); t = np.arange(n) / SR
        s = sum(np.sin(2 * np.pi * f * d * t) for d in (1, 1.004, .996)) / 3
        att = np.minimum(1, t / .25); rel = np.minimum(1, (dur - t) / .3)
        return s * att * np.clip(rel, 0, 1)

    def saw(self, f, dur, bright=6, decay=.6):
        n = int(dur * SR); t = np.arange(n) / SR
        s = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, bright + 1))
        return s * np.minimum(1, t / .005) * np.exp(-t / (dur * decay))

    def bass(self, f, dur):
        n = int(dur * SR); t = np.arange(n) / SR
        s = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2 * f * t) + .1 * np.sign(np.sin(2 * np.pi * f * t))
        return s * np.minimum(1, t / .004) * np.clip(np.minimum(1, (dur - t) / .02), 0, 1) * np.exp(-t * 1.5)

    def vinyl(self):
        x = self.rng.standard_normal(self.L) * .004
        crackle = (self.rng.random(self.L) > .9993) * self.rng.standard_normal(self.L) * .05
        return x + crackle

    def finish(self, path, fade_in=.3, fade_out=1.8):
        b = self.buf
        fi, fo = int(SR * fade_in), int(SR * fade_out)
        b[:fi] *= np.linspace(0, 1, fi)[:, None]
        b[-fo:] *= np.linspace(1, 0, fo)[:, None]
        b /= np.max(np.abs(b)) * 1.12
        wav = path[:-4] + ".wav"
        w = wave.open(wav, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((b * 32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-15:TP=-1.5:LRA=9,alimiter=limit=0.84:level=false",
                        "-ar", "44100", "-c:a", "aac", "-b:a", "160k", path], check=True)
        os.remove(wav)
        print(path, round(self.L / SR, 1), "s")


def energia():
    T = Track(100, 10, seed=3)
    prog = [(57, [69, 72, 76]), (53, [65, 69, 72]), (48, [67, 72, 76]), (55, [67, 71, 74])]   # Am F C G
    for bar in range(10):
        b0 = bar * 4 * T.beat
        root, ch = prog[bar % 4]
        for q in range(4):
            T.add(T.kick(), b0 + q * T.beat, .95)
            if q in (1, 3):
                T.add(T.snare(), b0 + q * T.beat, .42)
            for e in range(2):
                T.add(T.hat(e == 1 and q == 3), b0 + q * T.beat + e * T.beat / 2, .18, .3)
        for e in range(8):
            T.add(T.bass(n2f(root - 12), T.beat / 2 * .92), b0 + e * T.beat / 2, .5)
        if bar >= 2:
            for s16 in range(16):
                f = n2f(ch[s16 % 3] + (12 if s16 % 8 > 4 else 0))
                T.add(T.saw(f, T.beat / 4 * .9, 5, .5), b0 + s16 * T.beat / 4, .06, -.3 + .6 * (s16 % 2))
        for n in ch:
            T.add(T.pad(n2f(n), T.beat * 4), b0, .07)
    T.finish(os.path.join(OUT, "energia.m4a"))


def chill():
    T = Track(84, 8, seed=7)
    prog = [(50, [62, 65, 69, 72]), (55, [62, 65, 67, 71]), (48, [64, 67, 71, 74]), (57, [60, 64, 67, 69])]  # Dm7 G7 Cmaj7 Am7
    T.buf[:, 0] += T.vinyl(); T.buf[:, 1] += T.vinyl()
    swing = T.beat * .08
    for bar in range(8):
        b0 = bar * 4 * T.beat
        root, ch = prog[bar % 4]
        T.add(T.kick(.6, .5), b0, .8); T.add(T.kick(.6, .5), b0 + 2.5 * T.beat, .7)
        T.add(T.snare(180, .25, .55), b0 + T.beat, .3); T.add(T.snare(180, .25, .55), b0 + 3 * T.beat, .3)
        for e in range(8):
            T.add(T.hat(), b0 + e * T.beat / 2 + (swing if e % 2 else 0), .11 if e % 2 else .16, .25)
        for i, n in enumerate(ch):                       # rozložený akord
            T.add(T.epiano(n2f(n), T.beat * 3.6), b0 + i * .018, .22)
        T.add(T.epiano(n2f(ch[-1] + 12), T.beat * 1.2), b0 + 2.5 * T.beat, .12, .2)
        T.add(T.bass(n2f(root - 12), T.beat * 1.8), b0, .45)
        T.add(T.bass(n2f(root - 12 + 7), T.beat * 1.3), b0 + 2.5 * T.beat, .35)
    T.finish(os.path.join(OUT, "chill.m4a"))


def drive():
    T = Track(120, 12, seed=11)
    prog = [(52, [64, 67, 71]), (48, [64, 67, 72]), (55, [62, 67, 71]), (50, [62, 66, 69])]   # Em C G D
    for bar in range(12):
        b0 = bar * 4 * T.beat
        root, ch = prog[bar % 4]
        for q in range(4):
            T.add(T.kick(1.1, .35), b0 + q * T.beat, 1.0)
            T.add(T.hat(True), b0 + q * T.beat + T.beat / 2, .22, .25)
            for s in range(4):
                T.add(T.hat(), b0 + q * T.beat + s * T.beat / 4, .07, -.25)
            if q in (1, 3):
                T.add(T.clap(), b0 + q * T.beat, .5)
            T.add(T.bass(n2f(root - 12), T.beat / 2 * .8), b0 + q * T.beat + T.beat / 2, .55)
        if bar >= 1:
            for hit in (0, 1.5, 3):                       # akordové „stab“ údery
                for n in ch:
                    T.add(T.saw(n2f(n), T.beat * .45, 7, .35), b0 + hit * T.beat, .07)
        for n in ch:
            T.add(T.pad(n2f(n + 12), T.beat * 4), b0, .04)
    T.finish(os.path.join(OUT, "drive.m4a"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    energia(); chill(); drive()
