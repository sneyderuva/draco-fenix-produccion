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


def param_velocidad(seg):
    """speedParam con el formato exacto de Filmora (espacio después de los dos puntos, ninguno después de la coma, 8 decimales)."""
    return ('{"Version": 3,"ParameterType": 0,"keyframeSets": [{"_time": 0.0,"Interpolation": 6,"_value": 1.0},'
            '{"_time": %.8f,"Interpolation": 6,"_value": 1.0}],"_totalTime": %.8f}' % (seg, seg))


def datos_usuario(clip, media_id, nombre, ruta_win=None):
    for u in clip.get('userData', []):
        if u['key'] == 10:      # id del medio en medias_info.json
            d = media_id.encode()
        elif u['key'] in (73, 74) and ruta_win:   # estilizador de IA (apagado): lleva la ruta del archivo del clip
            try:
                j = json.loads(base64.b64decode(u['data']).decode())
                for e in j.get('effectList', []):
                    for p_ in e.get('paramList', []):
                        if p_.get('name') == 'OriginPath' and isinstance(p_.get('fxParam'), dict):
                            p_['fxParam']['unValue'] = ruta_win
                d = json.dumps(j, ensure_ascii=False, separators=(',', ':')).encode()
            except Exception:
                continue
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


def clip_guid(c):
    for u in c.get('userData', []):
        if u['key'] == 3:
            return base64.b64decode(u['data']).rstrip(b'\0').decode()


def escribir_extra(tl_path, tl, mapa):
    """extra.json: Filmora busca aquí el medio de cada clip (mediaClipsMapInfo) y sus marcadores."""
    p = os.path.join(os.path.dirname(tl_path), 'extra.json')
    ex = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
    ex.setdefault('fontNameInfo', []); ex.setdefault('usedBizFont', []); ex.setdefault('usedTemplateResInfo', {})
    ex['mediaClipsMapInfo'] = {g: {"mediaId": m, "subClips": {}} for g, m in mapa.items()}
    ex.setdefault('allMarkersInfo', {})['beatDetectInfo'] = {g: {"algorithmType": 0, "level": 0} for g in mapa}
    ex.setdefault('pendingMarkersInfo', {}); ex.setdefault('highlightInfo', {}); ex.setdefault('TextSentence', {"TextSentence": []})
    json.dump(ex, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))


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


def texto_medios(medias, carpeta):
    """medias_info.json como lo guarda Filmora: en media_structure cada medio es una clave "media_item"
    REPETIDA dentro de su carpeta (145 veces en un proyecto de 145 planos). json.load deja solo la última y
    json.dump escribe una sola: con esa biblioteca incompleta Filmora 16.2 responde «Unable to open project».
    Por eso la estructura se escribe a mano: planos en su carpeta, audios en «Folder» y la línea de tiempo en la raíz."""
    it = medias['media_items']
    v = [k for k, x in it.items() if x.get('media_type') == 2]
    au = [k for k, x in it.items() if x.get('media_type') == 4]
    lt = [k for k, x in it.items() if x.get('media_type') == 1048576]
    otros = [k for k in it if k not in set(v + au + lt)]
    ms = medias.get('media_structure', {})
    t0 = ms.get('create_time') or int(time.time())
    t1 = max([it[k].get('import_time') or t0 for k in v] or [t0])
    cab = lambda s: '"visible":"true","SerializeDataOnlyProjectUsered":"false","folder_type":9,"create_time":%d' % s
    mi = lambda ids: ''.join(',"media_item":' + json.dumps(i) for i in ids)
    est = ('{' + cab(t0) + ',"Folder":{' + cab(t0) + ',' + json.dumps(carpeta, ensure_ascii=False) + ':{' + cab(t1) + mi(v) + '}'
           + mi(au + otros) + '}' + mi(lt) + '}')
    return '{"media_structure":' + est + ',"media_items":' + json.dumps(it, ensure_ascii=False, separators=(',', ':')) + '}'


def carpeta_de(medias, defecto='planos_v1'):
    carp = medias.get('media_structure', {}).get('Folder', {})
    return next((k for k, v in carp.items() if isinstance(v, dict)), defecto)


def escribir(pf, info, medias, tl, tl_path, salida, carpeta=None):
    json.dump(info, open(os.path.join(pf, 'project_info.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=4)
    # JSON compacto, como lo escribe Filmora (los proyectos con espacios no abrieron en Filmora 16.2)
    open(os.path.join(pf, 'Medias', 'medias_info.json'), 'w', encoding='utf-8').write(texto_medios(medias, carpeta or carpeta_de(medias)))
    json.dump(tl, open(tl_path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    raiz = os.path.dirname(pf)
    tmpzip = salida + '.parcial'
    todos = []
    for d, _, fs in sorted(os.walk(pf)):
        for f in sorted(fs):
            todos.append(os.path.relpath(os.path.join(d, f), raiz).replace(os.sep, '/'))
    tid = info['timeline_mediaId']
    primero = ['ProjectFolder/Medias/mediainfo.db', 'ProjectFolder/Anon/AppData/Windows/functionExtraData.json',
               'ProjectFolder/Medias/medias_info.json', 'ProjectFolder/Medias/smart_medias_info.json',
               f'ProjectFolder/Medias/{tid}/extra.json', f'ProjectFolder/Medias/{tid}/timeline.wesproj',
               'ProjectFolder/project_info.json', 'ProjectFolder/Anon/Cover/thumb.fsthumb']
    orden = [n for n in primero if n in todos] + [n for n in todos if n not in primero]
    with zipfile.ZipFile(tmpzip, 'w', zipfile.ZIP_DEFLATED) as z:
        for n in orden:
            z.write(os.path.join(raiz, n), n)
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
    viejo = {}
    pex = os.path.join(os.path.dirname(tl_path), 'extra.json')
    if os.path.exists(pex):
        viejo = json.load(open(pex, encoding='utf-8')).get('mediaClipsMapInfo', {})
    mapa, ids = {}, set()
    for t in [pista_v] + pistas_a:
        c = t['clipList'][0]
        g = clip_guid(c)
        mid = viejo.get(g, {}).get('mediaId')
        if not mid:  # proyectos sin extra.json: el id del medio está en la clave 10 del clip
            mid = next((base64.b64decode(u['data']).decode() for u in c['userData'] if u['key'] == 10), '')
        mapa[g] = mid
        ids.add(mid)
    medias['media_items'] = {k: v for k, v in medias['media_items'].items() if k in ids or v.get('media_type') == 1048576}
    quitar_miniaturas(pf, {info['timeline_mediaId']})
    escribir_extra(tl_path, tl, mapa)
    escribir(pf, info, medias, tl, tl_path, a.hacer_base)
    print('base liviana:', a.hacer_base, os.path.getsize(a.hacer_base), 'bytes', 'medios', len(medias['media_items']))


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
    recursos, clips, items, mapa = [], [], {}, {}
    acum = 0
    ancho = alto = None
    for f in archivos:
        ruta = os.path.join(a.dir, a.planos, f)
        pr = sh('ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,nb_frames', '-of', 'csv=p=0', ruta).split('\n')[0].split(',')
        w_, h_, n = int(pr[0]), int(pr[1]), int(pr[2])
        if ancho is None:
            ancho, alto = w_, h_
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
        r['vidStreamInfo'][0].update(bitRate=bps, streamLength=largo, totalFrames=n, width=w_, height=h_, xRatio=w_, yRatio=h_)
        recursos.append(r)
        c = copy.deepcopy(clip_v)
        nuevos_uid(c)
        seg = largo / U
        c.update(filename='file:/' + win, sourceUuid=su, inPoint=0, outPoint=largo, tlBegin=ini, tlEnd=fin)
        c['speed'].update(offset=0.0, offsetEnd=round(seg, 3), reverse=False,
                          speedParam=param_velocidad(seg))
        datos_usuario(c, mid, nombre, win)
        mapa[clip_guid(c)] = mid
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
                c['speed']['speedParam'] = param_velocidad(seg)
        datos_usuario(c, nombre, nombre)
        mapa[clip_guid(c)] = mid
        pista['clipList'] = [c]
        m = copy.deepcopy(med_a)
        m.update(download_url=win, id=mid, media_length=largo, create_time=ahora, import_time=ahora, name=nombre, src_md5=md5(ruta))
        items[mid] = m

    tl['resources'] = recursos
    tl['projectName'] = a.nombre
    if a.res:
        ancho, alto = [int(x) for x in a.res.lower().split('x')]
    ti['resolutionWidth'], ti['resolutionHeight'] = ancho, alto
    info['project_timeline_resolution'] = [ancho, alto]
    escribir_extra(tl_path, tl, mapa)
    med_t = copy.deepcopy(med_t)
    med_t.update(duration=total, media_length=total)
    items[med_t['id']] = med_t
    medias['media_items'] = items
    # project_date_create y project_date_modify NO se tocan: con la fecha de hoy Filmora 16.2 responde
    # «Unable to open project» (prueba E1B2 del 28 de diciembre de 2026); van ligadas a project_source, que
    # tampoco se cambia. El proyecto conserva las fechas de la base hasta que el creador lo guarde en Filmora.
    info.update(project_file_name=a.nombre, project_timeline_duration=total, project_current_position=0,
                project_guid=guid(), proj_zip_save_path=f'{a.win}/{a.nombre}.wfp')
    salida = a.salida or os.path.join(a.dir, a.nombre + '.wfp')
    # la carpeta de planos de la biblioteca toma el nombre de la carpeta real
    escribir(pf, info, medias, tl, tl_path, salida, carpeta=os.path.basename(a.planos))
    print(json.dumps({"proyecto": salida, "bytes": os.path.getsize(salida), "planos": len(clips), "cuadros": acum,
                      "duracion_s": round(total / U, 3), "pistas_audio": len(a.audio), "linea_de_tiempo": f"{ancho}x{alto}"}, ensure_ascii=False))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--base', required=True)
    p.add_argument('--hacer-base')
    p.add_argument('--reescribir', help='prueba: vuelve a escribir el proyecto de --base sin cambiarlo')
    p.add_argument('--dir')
    p.add_argument('--win')
    p.add_argument('--planos', default='planos_v1')
    p.add_argument('--audio', nargs='*', default=[])
    p.add_argument('--nombre')
    p.add_argument('--salida', help='ruta del .wfp (por defecto, <dir>/<nombre>.wfp)')
    p.add_argument('--res', help='resolución de la línea de tiempo, p. ej. 3840x2160 (por defecto, la del primer plano)')
    p.add_argument('--tmp', default=os.path.expanduser('~/wfp_tmp'))
    a = p.parse_args()
    if a.reescribir:
        pf, info, medias, tl, tl_path = leer_base(a.base, a.tmp)
        escribir(pf, info, medias, tl, tl_path, a.reescribir)
        print('reescrito sin cambios:', a.reescribir, os.path.getsize(a.reescribir), 'bytes')
    elif a.hacer_base:
        hacer_base(a)
    else:
        if not (a.dir and a.win and a.nombre):
            sys.exit('faltan --dir, --win o --nombre')
        generar(a)
