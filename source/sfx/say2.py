import sys, soundfile as sf
from kokoro_onnx import Kokoro
model, voices, out = sys.argv[1], sys.argv[2], sys.argv[3]
k = Kokoro(model, voices)
takes = {
    'A_text_080': ('Legendary!', False, 0.80),
    'B_ph_080': ('lˈɛdʒəndˌɛɹi!', True, 0.80),
    'C_ph_085': ('lˈɛdʒəndˌɛɹi!', True, 0.85),
    'D_ph2_080': ('lˈɛdʒənˈdɛɹi!', True, 0.80),
}
for name, (txt, ph, sp) in takes.items():
    s, sr = k.create(txt, voice='am_onyx', speed=sp, lang='en-us', is_phonemes=ph, trim=False)
    sf.write(f'{out}/take_{name}.wav', s, sr)
    print(name, sr, '%.2fs' % (len(s) / sr))
