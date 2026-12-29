#!/usr/bin/env python3
"""Pódcast en español de un artículo del portal, con la API de Gemini.

Uso:
  python3 scripts/podcast.py guion ia/articulo-agentico.md   # borrador del guion (revisarlo antes de grabar)
  python3 scripts/podcast.py audio ia/articulo-agentico.md   # graba el guion → audio/<slug>.mp3

Archivos (junto al artículo):
  audio/<slug>-guion.md   una línea por turno: «Ana: …» o «Tomás: …». Las líneas que empiezan con # se ignoran.
  audio/<slug>.mp3        lo que se publica; inyectar_js.py lo copia a _build/html/audio/<slug>.mp3.

El artículo lo muestra con <div class="pod-lugar pod-src-<slug>"></div> (js/resumen-visual.js monta el reproductor).
Clave: ~/.config/gemini/api_key. Requiere ffmpeg.
Los tramos ya grabados se guardan en ~/.cache/podcast-portal/ por su texto: si corriges una línea, solo se regraba su tramo.
"""
import base64, hashlib, json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path

API = "https://generativelanguage.googleapis.com/v1beta/models/"
MODELO_GUION = "gemini-flash-latest"
MODELO_VOZ = "gemini-3.8-flash-tts"
VOCES = {"Ana": "Aoede", "Tomás": "Charon"}
TRAMO = 2800  # caracteres por petición de voz (unos 2,5 min de audio). Gratis: 10 peticiones/día por modelo.
# Un guion puede fijar el suyo con una línea «# tramo: N» (los episodios grabados antes del 2026-12-10 usan 1400,
# para que al corregir una línea se reutilicen sus tramos en caché).
CACHE = Path.home() / ".cache" / "podcast-portal"

INSTRUCCIONES = """Escribe el guion de un pódcast de divulgación en español latinoamericano, de 8 a 10 minutos (unas 1300 palabras), \
entre dos presentadores: Ana (conduce y pregunta) y Tomás (explica). Basado SOLO en el artículo que sigue.
Reglas:
- Formato estricto: una línea por turno, que empieza con «Ana: » o «Tomás: ». Nada más: sin títulos, acotaciones, efectos ni markdown.
- No inventes datos, cifras, autores ni ejemplos que no estén en el artículo. Las cifras, dilas como en el artículo.
- Conserva el estatus de la evidencia: si el artículo dice que algo es un preprint, una propuesta o una inferencia, dilo.
- Cubre: la pregunta central, los conceptos clave, la evidencia principal, el contraste de posturas, la conclusión y qué hacer con esto.
- Tono cálido y claro, frases cortas, sin muletillas excesivas. Cita autores con apellido y año, sin enlaces ni DOI.
- Ana abre presentando el tema y el título del artículo; al cierre, Tomás invita a leer el artículo completo en el portal.

ARTÍCULO:
"""


def clave():
    return (Path.home() / ".config/gemini/api_key").read_text().strip()


def llamar(modelo, cuerpo, intentos=6):
    req = urllib.request.Request(API + modelo + ":generateContent", data=json.dumps(cuerpo).encode(),
                                 headers={"x-goog-api-key": clave(), "Content-Type": "application/json"})
    for i in range(intentos):
        try:
            return json.load(urllib.request.urlopen(req, timeout=300))
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code in (429, 500, 502, 503, 504) and i < intentos - 1:
                espera = 20 * (i + 1)
                print(f"  {e.code}, reintento en {espera} s", file=sys.stderr)
                time.sleep(espera)
                continue
            sys.exit(f"Error {e.code} de Gemini: {msg}")
        except (ConnectionError, TimeoutError, urllib.error.URLError) as e:
            # Conexión cortada o sin respuesta: un tramo largo tarda minutos y la red puede caerse.
            motivo = getattr(e, "reason", e)
            if i < intentos - 1:
                espera = 20 * (i + 1)
                print(f"  conexión fallida ({motivo}), reintento en {espera} s", file=sys.stderr)
                time.sleep(espera)
                continue
            sys.exit(f"No se pudo conectar con Gemini tras {intentos} intentos: {motivo}")


def rutas(md):
    md = Path(md)
    d = md.parent / "audio"
    d.mkdir(exist_ok=True)
    return md, d / f"{md.stem}-guion.md", d / f"{md.stem}.mp3"


def texto_articulo(md):
    t = md.read_text()
    t = re.sub(r"^---.*?---", "", t, count=1, flags=re.S)          # front matter
    t = re.sub(r"<[^>]+>", "", t)                                    # html
    t = re.sub(r"\(([a-z-]+)\)=\n", "", t)                           # etiquetas MyST
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)                   # enlaces → texto
    t = t.split("(referencias)=")[0].split("## Referencias")[0]      # sin bibliografía
    return t


def guion(md):
    md, g, _ = rutas(md)
    if g.exists() and "--forzar" not in sys.argv:
        sys.exit(f"{g} ya existe (usa --forzar para reemplazarlo).")
    d = llamar(MODELO_GUION, {"contents": [{"parts": [{"text": INSTRUCCIONES + texto_articulo(md)}]}]})
    t = "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"])
    lineas = [l.strip() for l in t.splitlines() if re.match(r"^(Ana|Tomás):\s", l.strip())]
    g.write_text(f"# Guion del pódcast de {md.name}. Borrador de {MODELO_GUION}: revisarlo contra el artículo antes de grabar.\n"
                 + "\n".join(lineas) + "\n")
    print(f"{g}: {len(lineas)} turnos, {sum(len(l.split()) for l in lineas)} palabras")


def turnos(g):
    out = []
    for l in g.read_text().splitlines():
        m = re.match(r"^(Ana|Tomás):\s*(.+)$", l.strip())
        if m:
            out.append((m[1], m[2]))
    if not out:
        sys.exit(f"{g} no tiene turnos «Ana: …» / «Tomás: …».")
    return out


def largo_tramo(g):
    m = re.search(r"^#\s*tramo:\s*(\d+)", g.read_text(), re.M)
    return int(m[1]) if m else TRAMO


def tramos(ts, largo=TRAMO):
    grupo, n = [], 0
    for t in ts:
        if grupo and n + len(t[1]) > largo:
            yield grupo
            grupo, n = [], 0
        grupo.append(t)
        n += len(t[1])
    if grupo:
        yield grupo


def grabar(grupo):
    h = hashlib.sha256(json.dumps([MODELO_VOZ, VOCES, grupo], ensure_ascii=False).encode()).hexdigest()[:20]
    wav = CACHE / f"{h}.wav"
    if wav.exists():
        return wav, True
    cuerpo = {"contents": [{"parts": [{"text": x, "speechMetadata": {"speaker": s}} for s, x in grupo]}],
              "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"multiSpeakerVoiceConfig": {
                  "speakerVoiceConfigs": [{"speaker": s, "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}}
                                          for s, v in VOCES.items()]}}}}
    d = llamar(MODELO_VOZ, cuerpo)
    p = d["candidates"][0]["content"]["parts"][0]["inlineData"]
    datos = base64.b64decode(p["data"])
    if not datos.startswith(b"RIFF"):   # PCM crudo (modelos antiguos): ponerle cabecera WAV
        crudo = wav.with_suffix(".pcm")
        crudo.write_bytes(datos)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", crudo, wav], check=True)
        crudo.unlink()
    else:
        wav.write_bytes(datos)
    return wav, False


def audio(md):
    md, g, mp3 = rutas(md)
    CACHE.mkdir(parents=True, exist_ok=True)
    partes = list(tramos(turnos(g), largo_tramo(g)))
    wavs = []
    for i, grupo in enumerate(partes, 1):
        w, cache = grabar(grupo)
        seg = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", w],
                                   capture_output=True, text=True).stdout)
        chars = sum(len(x) for _, x in grupo)
        aviso = "  ¡AVISO: audio corto para su texto, puede estar cortado!" if seg < 0.035 * chars else ""
        print(f"  tramo {i}/{len(partes)}: {'en caché' if cache else 'grabado'} ({seg:.0f} s, {chars} caracteres){aviso}")
        wavs.append(w)
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        f.writelines(f"file '{w}'\n" for w in wavs)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f.name,
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ac", "1", "-b:a", "64k",
                    "-metadata", f"title=Pódcast: {md.stem}", "-metadata", "artist=Mauricio Romero Torres (voz sintética, Gemini)",
                    mp3], check=True)
    os.unlink(f.name)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3],
                               capture_output=True, text=True).stdout)
    print(f"{mp3}: {dur / 60:.1f} min, {mp3.stat().st_size / 1e6:.1f} MB")
    print("Falta: scripts/compilar.sh, que lo añade a la página Podcast (podcast.md).")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("guion", "audio"):
        sys.exit(__doc__)
    {"guion": guion, "audio": audio}[sys.argv[1]](sys.argv[2])
