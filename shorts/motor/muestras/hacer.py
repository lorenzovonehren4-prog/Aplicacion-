# Recorta y nivela los sonidos elegidos: python3 -I motor/muestras/hacer.py <carpeta sample de sfxmint>
# Origen: https://huggingface.co/datasets/flreey/sfxmint-cc0-sound-effects (CC0 1.0: uso libre, también comercial, sin atribución)
import sys, os, json, subprocess, tempfile, numpy as np, soundfile as sf
O, A = sys.argv[1], os.path.dirname(os.path.abspath(__file__)); L = json.load(open(f'{A}/lista.json'))
for n, m in L.items():
    t = tempfile.mktemp('.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f"{O}/{m['de']}.mp3", '-ac', '1', '-ar', '44100', t], check=True); x, r = sf.read(t); os.remove(t)
    e = np.array([np.sqrt(np.mean(x[i:i + 441] ** 2)) for i in range(0, len(x) - 441, 441)]); u = np.where(e > e.max() * .06)[0]; x = x[max(0, u[0] - 1) * 441:]; x = x[:int(m['s'] * r)].copy()
    f = min(len(x) // 3, int(.35 * r)); x[-f:] *= np.linspace(1, 0, f) ** 1.5; x[:88] *= np.linspace(0, 1, 88)
    w = max(1, int(.25 * r)); c = np.cumsum(np.concatenate([[0], x ** 2])); k = np.sqrt(((c[w:] - c[:-w]) / w).max()) if len(x) > w else np.sqrt(np.mean(x ** 2)); x = np.tanh(x * .16 / k) if k else x
    sf.write(f'{A}/{n}.ogg', x, r, format='OGG', subtype='VORBIS'); print(n, round(len(x) / r, 2), 'pico', round(float(abs(x).max()), 2))
