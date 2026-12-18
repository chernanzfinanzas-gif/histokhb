#!/usr/bin/env python3
"""Voces de la sección «Inglés con historia» (datos/ingles.json) con Gemini-TTS de AI Studio.

Cada tema tiene tres niveles (easy, medium, hard) y cada nivel una lista de frases [inglés, castellano].
Se graba cada nivel en UNA petición, con una pausa tras cada frase; luego se buscan esas pausas para saber
en qué segundo empieza cada frase (la app resalta la frase que suena y deja oír una sola).
Sale audio/en-<tema>-<nivel>.mp3 a 96 kbps (a 48 se pierden las consonantes finales y las sibilantes).

Uso:  GEMINI_API_KEY_FILE=/ruta/aistudio.txt python3 herramientas/voces_ingles.py balmis [otro…]
      ... voces_ingles.py unidades have-got,was-were   (historias de las unidades de gramática → audio/en-u-<id>.mp3)
      NIVELES=easy,hard ...  (solo esos niveles)
Después: python3 herramientas/medios.py subir audio/en-<tema>-*.mp3   (y git checkout datos/sincro.json)
"""
import base64, json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voces as V
from comun import REPO, TMP

P = {'easy': "Read this in clear, standard {ACENTO} English for an adult who is learning English (level A2): slowly and very clearly, "
             "pronouncing the end of every word, with a pause of about one second after each sentence. Calm and friendly, like a good teacher.",
     'medium': "Read this in clear, standard {ACENTO} English for an intermediate learner (level B1): a little slower than normal conversation, "
               "very clear, with a pause of about one second after each sentence. Warm and interested, like a documentary narrator.",
     'hard': "Read this in natural, standard {ACENTO} English at a normal documentary pace, warm and clear, "
             "with a short pause of about one second after each sentence."}
# Una voz distinta en cada historia y el acento alternando (Carlos, 10-nov-2026: «cambiarlas cada día para adaptarnos a distintas voces»)
VOCES_EN = [('Iapetus', 'British'), ('Aoede', 'American'), ('Achird', 'British'), ('Despina', 'American'),
            ('Algieba', 'British'), ('Leda', 'American'), ('Sadaltager', 'British'), ('Vindemiatrix', 'American')]
MALO = ('british english', 'american english', 'learner', 'documentary', 'teacher', 'pause of about', 'level a2', 'level b1')

def oye_en(dst, a, d, clave):
    """Dictado en inglés de d segundos desde a (para comprobar si Gemini ha leído la instrucción)."""
    import requests, tempfile
    t = tempfile.mktemp(suffix='.mp3')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(a), '-t', str(d), '-i', dst, '-ac', '1', '-ar', '16000', '-b:a', '32k', t])
    au = {"inline_data": {"mime_type": "audio/mp3", "data": base64.b64encode(open(t, 'rb').read()).decode()}}
    for m in list(V.MODELOS_OIDO):
        b = {"contents": [{"parts": [au, {"text": "Transcribe" if 'transcribe' in m else "Transcribe this English audio literally. Only the text."}]}]}
        try:
            r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", headers={"x-goog-api-key": clave}, json=b, timeout=120)
            if r.ok:
                pt = r.json()['candidates'][0]['content']['parts'][0]
                x = (pt.get('audioTranscription') or {}).get('text') or pt.get('text') or ''
                if x.strip(): return x.lower()
        except Exception: pass
    return None

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)

def silencios(p, d=0.3):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', f'silencedetect=noise=-35dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    a = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]; b = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    return list(zip(a, b))

def cortes(w, frases):
    """Segundo en que empieza cada frase. Candidatas: todas las pausas (≥0,12 s) que no son la del principio ni la del final.
    Cada corte se busca cerca de donde caería si la voz fuera pareja (proporcional a las letras), prefiriendo las pausas
    largas: así una coma no se confunde con un punto."""
    D = dur(w); cand = [(a, b) for a, b in silencios(w, 0.12) if a > 0.3 and b < D - 0.3]
    if len(cand) < len(frases) - 1: return None
    # Lo normal: las pausas entre frases (~1 s, se piden así) son claramente más largas que todas las de dentro
    # (comas, ≤0,6 s). Si las n-1 más largas se separan bien del resto, son esas y no hace falta adivinar.
    lar = sorted(cand, key=lambda ab: ab[1] - ab[0], reverse=True); n = len(frases) - 1
    if n and len(lar) >= n and (len(lar) == n or (lar[n-1][1] - lar[n-1][0]) >= 1.5 * (lar[n][1] - lar[n][0])):
        return [0.0] + [round(b - 0.12, 2) for a, b in sorted(lar[:n])]
    L = [len(f) for f in frases]; tot = sum(L); t = [0.0]; acc = 0; usadas = set()
    for i in range(len(frases) - 1):
        acc += L[i]; e = D * acc / tot
        mejor = min((c for c in cand if c[1] > t[-1] + 0.5 and c not in usadas),
                    key=lambda ab: abs(ab[1] - e) - 3 * (ab[1] - ab[0]), default=None)
        if mejor is None: return None
        usadas.add(mejor); t.append(round(mejor[1] - 0.12, 2))
    return t

def cortes_limpios(w, frases):
    """Solo si las n-1 pausas más largas se separan claramente de las demás (la voz hizo caso a «pausa de un segundo»)."""
    D = dur(w); cand = [(a, b) for a, b in silencios(w, 0.12) if a > 0.3 and b < D - 0.3]
    lar = sorted(cand, key=lambda ab: ab[1] - ab[0], reverse=True); n = len(frases) - 1
    if n and len(lar) >= n and (len(lar) == n or (lar[n-1][1] - lar[n-1][0]) >= 1.5 * (lar[n][1] - lar[n][0])):
        return [0.0] + [round(b - 0.12, 2) for a, b in sorted(lar[:n])]
    return None

def cortes_dictado(w, frases, clave):
    """Si la voz no hizo pausas largas (Atapuerca, nivel hard, 11-nov-2026): se trocea por todas las pausas de 0,3 s o más,
    se dicta cada trozo y se marca como fin de frase el trozo cuyo final coincide con el final de la frase que toca."""
    D = dur(w); c = [b for a, b in silencios(w, 0.12) if a > 0.3 and b < D - 0.3 and b - a >= 0.3]
    if len(c) < len(frases) - 1 or len(c) > 3 * len(frases): return None
    pts = [0.0] + c + [D]; fin = lambda x: re.findall(r"[a-z]+", x.lower())[-2:]
    t = [0.0]; i = 0
    for j in range(len(pts) - 1):
        if i >= len(frases) - 1: break
        x = oye_en(w, pts[j], pts[j+1] - pts[j], clave)
        if x is None: return None
        if fin(x) and fin(x) == fin(frases[i]): t.append(round(pts[j+1] - 0.12, 2)); i += 1
    return t if len(t) == len(frases) else None

def graba(tema, k, nv, voz, acento, clave):
    frases = [f[0] for f in nv['fr']]
    w = os.path.join(TMP, f'en-{tema}-{k}.wav')
    for q in (w, w[:-4] + '.lb.wav'):   # nunca reutilizar un intento anterior (ni su copia limpia)
        if os.path.exists(q): os.remove(q)
    if not V.tts_aistudio('\n\n'.join(frases), voz, P[k].replace('{ACENTO}', acento), w, clave): return None
    x = oye_en(w, 0, 6, clave)
    if x is None: print('ERR: sin cupo de dictado para comprobar la instrucción', tema, k); os.remove(w); return None
    if any(m in x for m in MALO): print('ERR: ha leído la instrucción en voz alta', tema, k); os.remove(w); return None
    w = V.limpia_bordes(w); D = dur(w)
    car = sum(len(f) for f in frases)
    if car / D > 22: print(f'ERR: audio incompleto ({car / D:.1f} letras/s)', tema, k); return None
    if any(b - a > 6 for a, b in silencios(w, 6)): print('ERR: silencio de más de 6 s', tema, k); return None
    # comienzo de cada frase (ver cortes)
    t = cortes_limpios(w, frases) or cortes_dictado(w, frases, clave) or cortes(w, frases)
    if t is None: print(f'ERR: no encuentro las pausas entre frases', tema, k); return None
    out = f'audio/en-{tema}-{k}.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-ac', '1', '-b:a', '96k', os.path.join(REPO, out)], check=True)
    return {'audio': out, 's': round(D), 't': t}

def frases_parrafo(p):
    """Frases de un párrafo de las historias de las unidades (la página las resalta con estos mismos cortes)."""
    return [f for f in re.split(r'(?<=[.!?])\s+(?=[A-Z"“])', p.strip()) if f]

# ---- gasto de la clave de pago: el mismo contador y el mismo tope que los audiolibros ----
# Contador común (lo usa también libro_audio.py): segundos de audio grabados con la clave de pago por mes.
GASTO = os.environ.get('GASTO_PAGO') or ('/home/claude/histokhb/herramientas/gasto_pago.json' if os.path.isdir('/home/claude/histokhb/herramientas') else os.path.join(REPO, 'herramientas', 'gasto_pago.json'))
TOPE = float(os.environ.get('TOPE_PAGO_SEG', '0'))  # 17-dic: Carlos no quiere gastar el saldo de pago; solo con su permiso expreso
PAGO = 'pago' in os.path.basename(os.environ.get('GEMINI_API_KEY_FILE', ''))
import datetime
def gasto(add=0):
    mes = datetime.date.today().strftime('%Y-%m')
    g = json.load(open(GASTO)) if os.path.exists(GASTO) else {}
    if add:
        g[mes] = round(g.get(mes, 0) + add, 1); json.dump(g, open(GASTO, 'w'), indent=1)
    return g.get(mes, 0)
def tope():
    if PAGO and gasto() >= TOPE:
        print(f'TOPE de pago alcanzado ({gasto():.0f} s este mes, tope {TOPE:.0f} s): paro.', flush=True); sys.exit(0)

def unidades(ids, clave):
    """Historias de las unidades de gramática (fuentes-ingles/gramatica/<id>.json): audio/en-u-<id>.mp3.
    Misma grabación que los temas; el nivel de lectura sale del nivel de la unidad y la voz alterna con su número."""
    K = {'A1': 'easy', 'A2': 'easy', 'B1': 'medium', 'B2': 'hard', 'C1': 'hard'}
    NUM = {u['id']: u['n'] for u in json.load(open(os.path.join(REPO, 'datos', 'ingles-plan.json'), encoding='utf-8'))['unidades']}
    hechos = 0
    for uid in ids:
        tope()
        f = os.path.join(REPO, 'fuentes-ingles', 'gramatica', uid + '.json'); U = json.load(open(f, encoding='utf-8')); H = U['historia']
        voz, acento = H.get('voz') or VOCES_EN[NUM.get(uid, 0) % len(VOCES_EN)][0], H.get('acento') or VOCES_EN[NUM.get(uid, 0) % len(VOCES_EN)][1]
        fr = [x for p in H['texto'] for x in frases_parrafo(p)]
        r = graba('u-' + uid, K[U['nivel']], {'fr': [[x, ''] for x in fr]}, voz, acento, clave)
        if r:
            os.replace(os.path.join(REPO, r['audio']), os.path.join(REPO, f'audio/en-u-{uid}.mp3')); r['audio'] = f'audio/en-u-{uid}.mp3'
            H.update(r, voz=voz, acento=acento); json.dump(U, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            if PAGO: gasto(r['s'])
            hechos += 1; print('OK', uid, r['s'], 's', voz, acento, flush=True)
        else: print('FALTA', uid, flush=True)
    print('FIN', hechos)

if __name__ == '__main__':
    clave = V._clave(); assert clave, 'falta GEMINI_API_KEY_FILE'
    if sys.argv[1] == 'unidades': unidades(sys.argv[2].split(','), clave); sys.exit()
    p = os.path.join(REPO, 'datos', 'ingles.json'); I = json.load(open(p, encoding='utf-8'))
    niv = (os.environ.get('NIVELES') or 'easy,medium,hard').split(',')
    temas = {t['id']: (i, t) for i, t in enumerate(I['temas'])}
    hechos = 0
    for tema in sys.argv[1:]:
        i, T = temas[tema]
        if not T.get('voz'): T['voz'], T['acento'] = VOCES_EN[i % len(VOCES_EN)]
        voz, acento = T['voz'], T.get('acento', 'British')
        for k in niv:
            tope()
            r = graba(tema, k, T['niveles'][k], voz, acento, clave)
            if r:
                if PAGO: gasto(r['s'])
                T['niveles'][k].update(r); hechos += 1; print('OK', tema, k, r['s'], 's')
            else: print('FALTA', tema, k)
            json.dump(I, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('FIN', hechos)
