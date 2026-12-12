import sys, soundfile as sf
from kokoro_onnx import Kokoro
model, voices, out = sys.argv[1], sys.argv[2], sys.argv[3]
k = Kokoro(model, voices)
print(sorted(k.get_voices()))
for v in ['am_fenrir', 'am_onyx', 'am_michael', 'am_adam', 'bm_george', 'bm_lewis', 'am_puck', 'bm_fable']:
    try:
        for sp in (0.8, 0.95):
            s, sr = k.create('LEGENDARY!', voice=v, speed=sp, lang='en-us')
            sf.write(f'{out}/raw_{v}_{sp}.wav', s, sr)
        print('ok', v, sr, len(s) / sr)
    except Exception as e:
        print('fail', v, e)
