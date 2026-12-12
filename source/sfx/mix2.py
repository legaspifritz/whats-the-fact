"""Mix the Legendary voice-over: thunder crack, then a deep, clear "LEGENDARY!", then rumble and echo.
usage: mix2.py voice.wav out.wav pitch reverb thunder"""
import sys, numpy as np, soundfile as sf
from scipy import signal
src, out = sys.argv[1], sys.argv[2]
PITCH, REV, THU = float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
rng = np.random.default_rng(7)
SR = 44100
lp = lambda f, o=2: signal.butter(o, f, 'lowpass', fs=SR, output='sos')
hp = lambda f, o=2: signal.butter(o, f, 'highpass', fs=SR, output='sos')

x, sr = sf.read(src)
x = signal.resample_poly(x, SR, sr)
# trim silence at both ends
a = np.abs(x); th = a.max() * .02; idx = np.where(a > th)[0]; x = x[max(0, idx[0] - 400):idx[-1] + 2000]
voice = x if PITCH == 1 else signal.resample(x, int(len(x) / PITCH))
if len(sys.argv) > 7:                                       # optional octave-down layer, already pitched
    lay, lsr = sf.read(sys.argv[6]); lay = signal.resample_poly(lay, SR, lsr)[max(0, idx[0] - 400):idx[-1] + 2000]
    n = min(len(lay), len(voice)); voice = voice.copy(); voice[:n] += float(sys.argv[7]) * lay[:n] / np.abs(lay).max() * np.abs(voice).max()
voice = signal.sosfilt(hp(75), voice)
voice = voice + 0.5 * signal.sosfilt(hp(2000), voice)       # keep consonants crisp on phone speakers
# level the syllables so "-dary" is as strong as "Leg-"
e = np.sqrt(signal.sosfilt(lp(12, 1), voice ** 2) + 1e-9)
e = np.maximum(e, e.max() * 0.08)
g = (e / e.max()) ** -0.3
voice = voice * g
voice /= np.abs(voice).max()
voice = np.tanh(voice * 1.4) / np.tanh(1.4)

T = 3.2; N = int(SR * T); t = np.arange(N) / SR
VOFF = 0.30
off = int(SR * VOFF); vend = off + len(voice)
vv = np.zeros(N); vv[off:min(N, vend)] = voice[:N - off]

# thunder: sharp crack first, low rumble that stays quiet under the word and swells after it
crack = signal.sosfilt(hp(900), rng.standard_normal(N))
env = np.zeros(N)
for st, d, gg in [(0, .045, 1), (.03, .035, .7), (.075, .05, .45), (.15, .04, .25)]:
    m = t >= st; env[m] += gg * np.exp(-(t[m] - st) / d)
crack *= env
br = np.cumsum(rng.standard_normal(N)); br -= signal.savgol_filter(br, 4001, 1)
br = signal.sosfilt(lp(380, 3), br); br /= np.abs(br).max()
wob = signal.resample(rng.random(40), N); wob = 0.55 + 0.45 * wob / np.abs(wob).max()
venv = signal.sosfilt(lp(4, 1), (np.abs(vv) > .02).astype(float)); venv = np.clip(venv * 3, 0, 1)
duck = 1 - 0.85 * venv
rum = br * wob * (1 - np.exp(-t / .03)) * (np.exp(-t / 1.2) + 0.5 * np.exp(-np.maximum(t - vend / SR, 0) / .6) * (t > vend / SR)) * duck
f = 70 * np.exp(-t / 0.5) + 34
boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .5) * (1 - np.exp(-t / .01)) * duck
thunder = (crack * 0.45 + rum * 0.8 + boom * 0.6) * THU

# short hall echo, mostly heard after the word
L = int(SR * 1.6); ti = np.arange(L) / SR
ir = signal.sosfilt(lp(3000), rng.standard_normal(L) * np.exp(-ti / 0.32))
ir[:int(.03 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2))
wet = signal.fftconvolve(vv, ir)[:N] * REV
wet *= np.clip((t - vend / SR + 0.02) / 0.12, 0, 1)            # echo only rings out after the word
y = vv * 1.0 + wet + thunder
nf = int(SR * .5); y[-nf:] *= np.linspace(1, 0, nf) ** 2
y = np.tanh(y * 1.1)
y *= 0.89 / np.abs(y).max()
sf.write(out, y.astype(np.float32), SR)

def band(z, w0, w1):
    z = z[int(w0 * SR):int(w1 * SR)]; z = signal.sosfilt(signal.butter(3, [300, 4000], 'bandpass', fs=SR, output='sos'), z)
    return 10 * np.log10(np.mean(z ** 2) + 1e-12)
L3 = (vend - off) / SR / 3
print('%s: voice %.2f-%.2fs | voice vs (thunder+echo) in thirds of the word: %s dB' % (
    out.split('/')[-1], VOFF, vend / SR,
    ' '.join('%+.0f' % (band(vv, VOFF + i * L3, VOFF + (i + 1) * L3) - band(thunder + wet, VOFF + i * L3, VOFF + (i + 1) * L3)) for i in range(3))))
