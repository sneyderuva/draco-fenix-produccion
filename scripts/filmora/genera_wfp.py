#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Draco Fénix · genera el proyecto de Filmora (.wfp) de un video.

Regla del canal: planos en orden en la pista Video 1 y voz, música y efectos en
tres pistas de audio a 0 dB. El .wfp es un ZIP con project_info.json,
Medias/medias_info.json, una miniatura por plano y la línea de tiempo
(timeline.wesproj, en JSON). Este programa toma como base un .wfp ya hecho con
la misma estructura (una pista de video con planos y tres pistas de audio con un
clip cada una) y arma uno nuevo con los planos y las pistas que se le dan.

Uso (en el PC, desde device_bash, con ffmpeg y ffprobe):
  python3 genera_wfp.py --base base_filmora.wfp \
     --dir  "$HOME/mnt/Videos/YOUTUBE/NN_Caso/06_Edicion_Filmora" \
     --win  "C:/Users/Sneyder/Videos/YOUTUBE/NN_Caso/06_Edicion_Filmora" \
     --planos planos_v1 --audio sonido/1_voz.mp3 sonido/2_musica.mp3 sonido/3_cortinilla_y_efectos.mp3 \
     --nombre nombre_del_proyecto_v1 [--tmp "$HOME/wfp_tmp"]
  El audio va en el orden voz, música, efectos, en MP3 de 320 kb/s y 48 kHz, como la base.

  python3 genera_wfp.py --base proyecto_completo.wfp --hacer-base base_filmora.wfp
     (deja una base liviana: un plano, las tres pistas y ninguna miniatura)

Unidades de tiempo de Filmora: 10.000.000 por segundo. El final de cada plano
es el inicio del siguiente (cuadros acumulados / fps).
"""
import argparse, base64, copy, hashlib, json, os, shutil, subprocess, sys, time, uuid, zipfile

U = 10_000_000


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True).stdout.strip()


def guid():
    return '{' + str(uuid.uuid4()).upper() + '}'


def b64(b):
    return base64.b64encode(b).decode()


def md5(path):
    h = hashlib.md5()
    with open(path, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''):
            h.update(c)
    return h.hexdigest()


def nuevos_uid(o):
    """Cambia todos los thisUId de un clip (y de sus efectos) por otros nuevos."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'thisUId':
                o[k] = str(uuid.uuid4())
            else:
                nuevos_uid(v)
    elif isinstance(o, list):
        for v in o:
            nuevos_uid(v)


def datos_usuario(clip, media_id, nombre):
    for u in clip.get('userData', []):
        if u['key'] == 10:      # id del medio en medias_info.json
            d = media_id.encode()
        elif u['key'] == 50:    # nombre visible del clip
            d = nombre.encode()
        elif u['key'] == 3:     # identificador propio del clip (64 bytes)
            d = guid().encode().ljust(64, b'\0')
        else:
            continue
        u['data'] = b64(d)
        u['size'] = len(d)


def leer_base(base, tmp):
    if os.path.exists(tmp):
        shutil.rmtree(tmp)
    os.makedirs(tmp)
    with zipfile.ZipFile(base) as z:
        z.extractall(tmp)
    pf = os.path.join(tmp, 'ProjectFolder')
    info = json.load(open(os.path.join(pf, 'project_info.json'), encoding='utf-8'))
    medias = json.load(open(os.path.join(pf, 'Medias', 'medias_info.json'), encoding='utf-8'))
    tl_path = os.path.join(pf, 'Medias', info['timeline_mediaId'], 'timeline.wesproj')
    tl = json.load(open(tl_path, encoding='utf-8'))
    return pf, info, medias, tl, tl_path


def plantillas(medias, tl):
    ti = tl['timelineInfos'][0]
    pista_v = [t for t in ti['trackInfos'] if t['trackType'] == 1 and t['clipList']][0]
    pistas_a = [t for t in ti['trackInfos'] if t['trackType'] == 2 and t['clipList']]
    res_v = [r for r in tl['resources'] if r.get('videoStreamCount')][0]
    res_a = [r for r in tl['resources'] if r.get('audioStreamCount') and not r.get('videoStreamCount')][0]
    it = medias['media_items']
    med_v = [v for v in it.values() if v.get('media_type') == 2][0]
    med_a = [v for v in it.values() if v.get('media_type') == 4][0]
    med_t = [v for v in it.values() if v.get('media_type') == 1048576][0]
    return ti, pista_v, pistas_a, res_v, res_a, med_v, med_a, med_t


def escribir(pf, info, medias, tl, tl_path, salida):
    json.dump(info, open(os.path.join(pf, 'project_info.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=4)
    json.dump(medias, open(os.path.join(pf, 'Medias', 'medias_info.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(tl, open(tl_path, 'w', encoding='utf-8'), ensure_ascii=False)
    raiz = os.path.dirname(pf)
    tmpzip = salida + '.parcial'
    with zipfile.ZipFile(tmpzip, 'w', zipfile.ZIP_DEFLATED) as z:
        for d, _, fs in sorted(os.walk(pf)):
            for f in sorted(fs):
                p = os.path.join(d, f)
                z.write(p, os.path.relpath(p, raiz).replace(os.sep, '/'))
    os.replace(tmpzip, salida)


def quitar_miniaturas(pf, conservar):
    md = os.path.join(pf, 'Medias')
    for n in os.listdir(md):
        p = os.path.join(md, n)
        if os.path.isdir(p) and n not in conservar:
            shutil.rmtree(p)


def hacer_base(a):
    pf, info, medias, tl, tl_path = leer_base(a.base, a.tmp)
    ti, pista_v, pistas_a, res_v, res_a, med_v, med_a, med_t = plantillas(medias, tl)
    pista_v['clipList'] = pista_v['clipList'][:1]
    usados = {pista_v['clipList'][0]['sourceUuid']} | {t['clipList'][0]['sourceUuid'] for t in pistas_a}
    tl['resources'] = [r for r in tl['resources'] if r['sourceUuid'] in usados]
    ids = set()
    for t in [pista_v] + pistas_a:
        for u in t['clipList'][0]['userData']:
            if u['key'] == 10:
                ids.add(base64.b64decode(u['data']).decode())
    medias['media_items'] = {k: v for k, v in medias['media_items'].items() if k in ids or v.get('media_type') == 1048576}
    quitar_miniaturas(pf, {info['timeline_mediaId']})
    escribir(pf, info, medias, tl, tl_path, a.hacer_base)
    print('base liviana:', a.hacer_base, os.path.getsize(a.hacer_base), 'bytes')


def generar(a):
    pf, info, medias, tl, tl_path = leer_base(a.base, a.tmp)
    ti, pista_v, pistas_a, res_v, res_a, med_v, med_a, med_t = plantillas(medias, tl)
    if len(pistas_a) != len(a.audio):
        sys.exit(f'la base tiene {len(pistas_a)} pistas de audio con clip y se dieron {len(a.audio)}')
    fps = ti['frameRate']['num'] / ti['frameRate']['den']
    ahora = int(time.time())
    clip_v = pista_v['clipList'][0]
    clips_a = [t['clipList'][0] for t in pistas_a]
    quitar_miniaturas(pf, {info['timeline_mediaId']})

    archivos = sorted(f for f in os.listdir(os.path.join(a.dir, a.planos)) if f.lower().endswith('.mp4'))
    if not archivos:
        sys.exit('no hay planos en ' + a.planos)
    recursos, clips, items = [], [], {}
    acum = 0
    for f in archivos:
        ruta = os.path.join(a.dir, a.planos, f)
        n = int(sh('ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', ruta).split('\n')[0])
        largo = round(n / fps * U)
        ini, fin = round(acum / fps * U), round((acum + n) / fps * U)
        acum += n
        tam = os.path.getsize(ruta)
        bps = int(tam * 8 / (n / fps))
        win = f'{a.win}/{a.planos}/{f}'
        nombre = os.path.splitext(f)[0]
        su, mid = str(uuid.uuid4()), guid()
        r = copy.deepcopy(res_v)
        r.update(filename='file:/' + win, mediaLength=largo, sourceUuid=su, bitRate=bps, createDate=ahora, modifyDate=ahora)
        r['vidStreamInfo'][0].update(bitRate=bps, streamLength=largo, totalFrames=n)
        recursos.append(r)
        c = copy.deepcopy(clip_v)
        nuevos_uid(c)
        seg = largo / U
        c.update(filename='file:/' + win, sourceUuid=su, inPoint=0, outPoint=largo, tlBegin=ini, tlEnd=fin)
        c['speed'].update(offset=0.0, offsetEnd=round(seg, 3), reverse=False,
                          speedParam=json.dumps({"Version": 3, "ParameterType": 0, "keyframeSets": [
                              {"_time": 0.0, "Interpolation": 6, "_value": 1.0},
                              {"_time": round(seg, 7), "Interpolation": 6, "_value": 1.0}], "_totalTime": round(seg, 7)}))
        datos_usuario(c, mid, nombre)
        clips.append(c)
        m = copy.deepcopy(med_v)
        m.update(download_url=win, id=mid, media_length=largo, create_time=ahora, import_time=ahora, name=nombre, src_md5=md5(ruta))
        items[mid] = m
        os.makedirs(os.path.join(pf, 'Medias', mid))
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', ruta, '-frames:v', '1', '-vf', 'scale=320:180', os.path.join(pf, 'Medias', mid, 'thumbnail.png')])
    total = round(acum / fps * U)
    pista_v['clipList'] = clips

    # --audio se da en el orden Audio 1, Audio 2, Audio 3 (voz, música, efectos). En la línea de tiempo
    # de Filmora la pista Audio 1 es la última pista de audio con clip, así que se asignan al revés.
    for pista, plantilla, rel in zip(reversed(pistas_a), reversed(clips_a), a.audio):
        ruta = os.path.join(a.dir, rel)
        dur = float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', ruta))
        s = sh('ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=sample_rate,channels,bit_rate', '-of', 'csv=p=0', ruta).split(',')
        sr, ch, br = int(s[0]), int(s[1]), int(s[2])
        largo = round(dur * U)
        win = f'{a.win}/{rel}'
        nombre = os.path.splitext(os.path.basename(rel))[0]
        su, mid = str(uuid.uuid4()), guid()
        r = copy.deepcopy(res_a)
        r.update(filename='file:/' + win, mediaLength=largo, sourceUuid=su, bitRate=br, createDate=ahora, modifyDate=ahora)
        r['audStreamInfo'][0].update(bitRate=br, bytesPerSecond=br // 8, channels=ch, duration=round(dur, 2), sampleRate=sr, streamLength=largo)
        recursos.append(r)
        c = copy.deepcopy(plantilla)
        nuevos_uid(c)
        c.update(filename='file:/' + win, sourceUuid=su, inPoint=0, outPoint=largo, tlBegin=0, tlEnd=largo)
        if isinstance(c.get('speed'), dict):
            seg = largo / U
            c['speed'].update(offset=0.0, offsetEnd=round(seg, 3))
            if 'speedParam' in c['speed']:
                c['speed']['speedParam'] = json.dumps({"Version": 3, "ParameterType": 0, "keyframeSets": [
                    {"_time": 0.0, "Interpolation": 6, "_value": 1.0},
                    {"_time": round(seg, 7), "Interpolation": 6, "_value": 1.0}], "_totalTime": round(seg, 7)})
        datos_usuario(c, mid, nombre)
        pista['clipList'] = [c]
        m = copy.deepcopy(med_a)
        m.update(download_url=win, id=mid, media_length=largo, create_time=ahora, import_time=ahora, name=nombre, src_md5=md5(ruta))
        items[mid] = m

    tl['resources'] = recursos
    tl['projectName'] = a.nombre
    med_t = copy.deepcopy(med_t)
    med_t.update(duration=total, media_length=total)
    items[med_t['id']] = med_t
    medias['media_items'] = items
    # la carpeta de planos de la biblioteca toma el nombre de la carpeta real
    carp = medias['media_structure'].get('Folder', {})
    for k in [k for k, v in carp.items() if isinstance(v, dict)]:
        carp[os.path.basename(a.planos)] = carp.pop(k)
    info.update(project_file_name=a.nombre, project_date_create=ahora, project_date_modify=ahora,
                project_timeline_duration=total, project_current_position=0, project_guid=guid(),
                proj_zip_save_path=f'{a.win}/{a.nombre}.wfp')
    salida = os.path.join(a.dir, a.nombre + '.wfp')
    escribir(pf, info, medias, tl, tl_path, salida)
    print(json.dumps({"proyecto": salida, "bytes": os.path.getsize(salida), "planos": len(clips), "cuadros": acum,
                      "duracion_s": round(total / U, 3), "pistas_audio": len(a.audio)}, ensure_ascii=False))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--base', required=True)
    p.add_argument('--hacer-base')
    p.add_argument('--dir')
    p.add_argument('--win')
    p.add_argument('--planos', default='planos_v1')
    p.add_argument('--audio', nargs='*', default=[])
    p.add_argument('--nombre')
    p.add_argument('--tmp', default=os.path.expanduser('~/wfp_tmp'))
    a = p.parse_args()
    if a.hacer_base:
        hacer_base(a)
    else:
        if not (a.dir and a.win and a.nombre):
            sys.exit('faltan --dir, --win o --nombre')
        generar(a)
