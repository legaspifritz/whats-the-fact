import sys, numpy as np, soundfile as sf
from scipy import signal
from pocketsphinx import Decoder
JSGF = '#JSGF V1.0;\ngrammar g;\npublic <w> = legend | legendary | legends | ledger | lesson | led;\n'
full = Decoder(samprate=16000)
gram = Decoder(samprate=16000)
gram.add_jsgf_string('g', JSGF); gram.activate_search('g')
import os
CROP = [float(v) for v in os.environ.get("CROP", "").split(":")] if os.environ.get("CROP") else []
def pcm(path, c0=None, c1=None):
    x, sr = sf.read(path)
    if x.ndim > 1: x = x.mean(1)
    if c0 is not None: x = x[int(c0 * sr):int(c1 * sr)]
    x = signal.resample_poly(x, 16000, sr)
    x = x / (np.abs(x).max() + 1e-9) * 0.8
    return (x * 32767).astype(np.int16).tobytes()
def run(d, b):
    d.start_utt(); d.process_raw(b, full_utt=True); d.end_utt()
    h = d.hyp(); return h.hypstr if h else ''
for p in sys.argv[1:]:
    b = pcm(p, *CROP)
    print('%-28s full: %-28r grammar: %r' % (p.split('/')[-1], run(full, b), run(gram, b)))
