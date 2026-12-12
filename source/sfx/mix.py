import sys, numpy as np, soundfile as sf
from scipy import signal
src, out = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(7)
SR = 44100

x, sr = sf.read(src)
x = signal.resample_poly(x, SR, sr)            # to 44.1k
def slow(v, f):                                 # lower the pitch (and slow down) by factor f
    n = int(len(v) / f)
    return signal.resample(v, n)
v1 = slow(x, 0.84)                              # about 3 semitones down
v2 = slow(x, 0.825) * 0.32                      # slightly detuned double for a bigger voice
voice = np.zeros(max(len(v1), len(v2))); voice[:len(v1)] += v1; voice[:len(v2)] += v2
# warm low end, gentle presence
b, a = signal.butter(2, [70, 7000], 'bandpass', fs=SR); voice = signal.lfilter(b, a, voice)
sos = signal.butter(2, 200, 'lowpass', fs=SR, output='sos'); lowv = signal.sosfilt(sos, voice)
sos = signal.butter(2, 1800, 'highpass', fs=SR, output='sos'); voice = voice + 0.3 * lowv + 0.9 * signal.sosfilt(sos, voice)
voice = np.tanh(voice * 1.6) / np.tanh(1.6)

T = 3.4; N = int(SR * T); t = np.arange(N) / SR
mix = np.zeros(N)

# thunder crack
crack = rng.standard_normal(N)
sos = signal.butter(2, 900, 'highpass', fs=SR, output='sos'); crack = signal.sosfilt(sos, crack)
env = np.zeros(N)
for st, d, g in [(0, .05, 1), (.035, .04, .7), (.08, .06, .5), (.16, .05, .3)]:
    m = t >= st; env[m] += g * np.exp(-(t[m] - st) / d)
mix += crack * env * 0.4

# voice enters on the slam
off = int(SR * 0.22)
vv = np.zeros(N); vv[off:off + len(voice)] = voice[:N - off]
venv = signal.sosfilt(signal.butter(1, 6, 'lowpass', fs=SR, output='sos'), np.abs(vv)); venv = np.clip(venv / venv.max() * 2, 0, 1)
duck = 1 - 0.6 * venv
thunder = np.zeros(N)
# rumble (brown noise, wobbling)
br = np.cumsum(rng.standard_normal(N)); br -= signal.savgol_filter(br, 4001, 1)
sos = signal.butter(3, 380, 'lowpass', fs=SR, output='sos'); br = signal.sosfilt(sos, br); br /= np.abs(br).max()
wob = signal.resample(rng.random(40), N); wob = 0.55 + 0.45 * wob / np.abs(wob).max()
renv = (1 - np.exp(-t / .04)) * np.exp(-t / 1.1) * wob
thunder += br * renv * 0.9 * duck

# low boom
f = 75 * np.exp(-t / 0.6) + 32
boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .55) * (1 - np.exp(-t / .01))
thunder += boom * 0.6 * duck
mix += thunder

mix += vv * 1.15

# cathedral reverb on everything (more on the voice)
L = int(SR * 2.4); ti = np.arange(L) / SR
ir = rng.standard_normal(L) * np.exp(-ti / 0.55)
sos = signal.butter(2, 3500, 'lowpass', fs=SR, output='sos'); ir = signal.sosfilt(sos, ir)
for d, g in [(.023, .6), (.041, .5), (.067, .45), (.089, .35), (.121, .3)]:
    ir[int(d * SR)] += g * 8
ir[:int(.012 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2))
wet = signal.fftconvolve(mix * 0.5 + vv * 0.7, ir)[:N]
y = mix + wet * 0.55

fade = np.ones(N); nf = int(SR * .6); fade[-nf:] = np.linspace(1, 0, nf) ** 2
y *= fade
y = np.tanh(y * 1.2)
y *= 0.89 / np.abs(y).max()
def band(z, w):
    i0, i1 = int(w[0] * SR), int(w[1] * SR); z = z[i0:i1]
    sos = signal.butter(3, [300, 4000], 'bandpass', fs=SR, output='sos'); z = signal.sosfilt(sos, z)
    return 10 * np.log10(np.mean(z ** 2) + 1e-12)
w = (off / SR + .05, (off + len(voice)) / SR)
print('speech band 300-4000 Hz during the word: voice %.1f dB, thunder+crack %.1f dB' % (band(vv * 1.15, w), band(thunder + crack * env * 0.4, w)))
sf.write(out, y.astype(np.float32), SR)
print('written', out, '%.2fs' % (N / SR), 'voice from %.2f to %.2fs' % (off / SR, (off + len(voice)) / SR))
