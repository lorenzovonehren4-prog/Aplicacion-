# Comprueba que cada wav de voz dice su frase: python3 motor/revisar_voz.py <carpeta> [...]  (faster-whisper, local)
import sys, json, re, difflib, unicodedata, soundfile as sf
from scipy import signal
from faster_whisper import WhisperModel
M = WhisperModel('base', device='cpu', compute_type='int8', cpu_threads=1)
def lee(f): a, r = sf.read(f, dtype='float32'); return signal.resample_poly(a, 2, 3).astype('float32') if r == 24000 else signal.resample(a, int(len(a) * 16000 / r)).astype('float32')
def n(t): return re.sub(r'[^a-z0-9 ]', '', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())
for d in sys.argv[1:]:
    mal = 0
    for s in json.load(open(f'{d}/guion.json')):
        o = ' '.join(x.text for x in M.transcribe(lee(f"{d}/voz/{s['id']}.wav"), language='es', beam_size=1)[0]); r = difflib.SequenceMatcher(None, n(s['t']), n(o)).ratio()
        if r < .62: mal += 1; print('  ?', s['id'], round(r, 2), '|', s['t'], '|', o)
    print(d, 'frases dudosas:', mal)
    if mal > 1: sys.exit(1)
