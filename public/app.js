'use strict';
// Tablero de producción de Draco Fénix: lee el estado (api/estado o estado.json) y pinta cuatro vistas.
const $ = (s) => document.querySelector(s);
const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const ESTADOS = { hecho: 'Hecho', en_curso: 'En curso', espera: 'Espera al creador', pendiente: 'Pendiente' };
const LARGO = { day: 'numeric', month: 'long', year: 'numeric' };
const DIA_MES = { day: 'numeric', month: 'long' };
const fmtFecha = (iso, opt = { day: 'numeric', month: 'short' }) =>
  iso ? new Date(iso + 'T12:00:00').toLocaleDateString('es-CO', opt).replace('.', '') : 'Por definir';
const isoLocal = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const hoyIso = () => isoLocal(new Date());
const num = (n) => Number(n || 0).toLocaleString('es-CO');
const pct = (a, b) => (b ? Math.max(0, Math.min(100, ((Number(a) || 0) / b) * 100)) : 0);
const mayuscula = (s) => String(s || '').charAt(0).toUpperCase() + String(s || '').slice(1);
const enlace = (url, texto) => `<a href="${esc(url)}" target="_blank" rel="noopener noreferrer">${esc(texto)}</a>`;

let datos = null;
let firma = '';
let vista = location.hash.slice(1).split('/')[0] || 'tablero';
let desfaseSemana = 0;
let verTerminados = false;

const pasoDe = (v, id) => v.pasos[String(id)] || { estado: 'pendiente' };
const estadoDe = (v, p) => pasoDe(v, p.id).estado || 'pendiente';
const hechos = (v) => datos.pasos.filter((p) => estadoDe(v, p) === 'hecho').length;
const terminado = (v) => hechos(v) === datos.pasos.length;
const porFecha = (a, b) => (a.fecha_publicacion_plan || '9999').localeCompare(b.fecha_publicacion_plan || '9999');
// Los casos se listan del video más reciente al primero (pedido del creador del 2 de diciembre de 2026).
const porNumeroDesc = (a, b) => (Number(b.numero) || 0) - (Number(a.numero) || 0) || porFecha(b, a);

const chip = (e) => `<span class="estado ${esc(e)}">${esc(ESTADOS[e] || e)}</span>`;
function barra(valor, meta, etiqueta) {
  const v = Math.min(Number(valor) || 0, meta || 0);
  return `<div class="barra" role="progressbar" aria-label="${esc(etiqueta)}" aria-valuemin="0" aria-valuemax="${esc(meta)}" aria-valuenow="${esc(v)}"><i style="width:${pct(valor, meta)}%"></i></div>`;
}

function sello(v) {
  const f = v.fecha_publicacion_plan, hoy = hoyIso();
  if (v.publicado_el) return `<span class="sello publicado">Publicado el ${fmtFecha(v.publicado_el)}</span>`;
  if (!f) return '<span class="sello sin-fecha">Sin fecha</span>';
  if (f === hoy) {
    // Los videos salen a las 6:00 p. m. de Bogotá: después de esa hora ya no «sale hoy», ya salió.
    const hora = Number(new Intl.DateTimeFormat('en-GB', { timeZone: 'America/Bogota', hour: '2-digit', hour12: false }).format(new Date()));
    return hora >= 18 ? '<span class="sello publicado">Publicado hoy</span>' : '<span class="sello hoy">Sale hoy, 6:00 p. m.</span>';
  }
  return f < hoy ? `<span class="sello publicado">Publicado el ${fmtFecha(f)}</span>` : `<span class="sello">Sale el ${fmtFecha(f)}</span>`;
}

// Tablero
function expediente(v) {
  const total = datos.pasos.length, n = hechos(v);
  const abiertos = datos.pasos.filter((p) => estadoDe(v, p) !== 'hecho');
  const cerrados = datos.pasos.filter((p) => estadoDe(v, p) === 'hecho');
  const fila = (p) => {
    const s = pasoDe(v, p.id), e = estadoDe(v, p);
    const nota = (e === 'en_curso' || e === 'espera') && s.nota ? `<p class="nota">${esc(s.nota)}</p>` : '';
    const plan = s.plan ? `, plan ${fmtFecha(s.plan)}` : '';
    return `<li><span class="n">${p.id}</span><span class="nombre">${esc(p.nombre)}</span>${chip(e)}<span class="resp">${esc(p.responsable)}${plan}</span>${nota}</li>`;
  };
  const plegado = cerrados.length
    ? `<details class="cerrados" data-clave="cerrados-${esc(v.id)}"><summary>${cerrados.length} ${cerrados.length === 1 ? 'paso terminado' : 'pasos terminados'}</summary>
       <ol>${cerrados.map((p) => `<li><span class="n">${p.id}</span>${esc(p.nombre)}</li>`).join('')}</ol></details>`
    : '';
  return `<article class="expediente" aria-labelledby="exp-${esc(v.id)}">
    <span class="pestana">Video ${esc(v.numero)}</span>${sello(v)}
    <h3 id="exp-${esc(v.id)}">${esc(v.caso)}</h3>
    <p class="titulo-trabajo">${esc(v.titulo_trabajo)}</p>
    <div class="avance"><span><b>${n}</b> de ${total} pasos</span>${barra(n, total, `Pasos terminados: ${v.caso}`)}</div>
    ${abiertos.length ? `<ol class="pasos-abiertos" aria-label="Pasos abiertos">${abiertos.map(fila).join('')}</ol>` : ''}
    ${plegado}
    <div class="pie-exp"><a class="boton-tinta" href="#videos/${esc(v.id)}">Abrir expediente</a></div>
  </article>`;
}

// Primera meta de cada plataforma que se puede alcanzar desde Colombia.
function primerasMetas() {
  const c = datos.canal, m = c.metricas || {}, meta = c.meta_corto_plazo, items = [];
  const n1 = meta && meta.niveles && meta.niveles[0];
  if (n1 && n1.requisitos && n1.requisitos.suscriptores) {
    items.push({ nombre: 'YouTube', programa: n1.nombre, valor: m.suscriptores, meta: n1.requisitos.suscriptores, medida: 'suscriptores' });
  }
  for (const pl of ((c.metas_plataformas || {}).plataformas || [])) {
    const g = (pl.programas || []).filter((x) => x.meta && x.colombia !== 'no').sort((a, b) => a.meta - b.meta)[0];
    if (g) items.push({ nombre: pl.nombre, programa: g.nombre, valor: pl.seguidores, meta: g.meta, medida: pl.medida || 'seguidores' });
  }
  return items;
}

// Alcance: vistas de todas las redes, con su total.
function alcance() {
  const r = datos.canal.resumen_redes;
  if (!r || !(r.redes || []).length) return '';
  const total = r.redes.reduce((a, x) => a + (Number(x.vistas) || 0), 0);
  return `<section class="alcance" aria-labelledby="t-alcance">
    <div class="medidores-cabeza"><h2 id="t-alcance">Vistas en todas las redes</h2><span class="sub">Al ${fmtFecha(r.actualizado, DIA_MES)}</span></div>
    <div class="alcance-total"><b>${num(total)}</b><span>vistas sumadas en YouTube, TikTok, Instagram y Facebook${r.nota ? `. ${esc(r.nota)}` : ''}</span></div>
    <div class="medidores-fila">${r.redes.map((x) => `<div class="medidor red"><b>${esc(x.nombre)}</b>
      <span class="vistas"><strong>${num(x.vistas)}</strong> vistas</span>
      <span class="programa">${esc(x.periodo)}</span>
      <span class="cuenta">${num(x.seguidores)} ${esc(x.medida || 'seguidores')}</span>
      ${x.destacado ? `<span class="destacado">${esc(x.destacado)}</span>` : ''}</div>`).join('')}</div>
  </section>`;
}

function medidores() {
  const items = primerasMetas();
  if (!items.length) return '';
  return `<section class="medidores" aria-labelledby="t-metas">
    <div class="medidores-cabeza"><h2 id="t-metas">Primera meta de monetización</h2><a href="#canal">Ver las metas de cada plataforma</a></div>
    <div class="medidores-fila">${items.map((x) => `<div class="medidor"><b>${esc(x.nombre)}</b><span class="programa">${esc(x.programa)}</span>
      ${barra(x.valor, x.meta, `${x.nombre}: ${x.programa}`)}<span class="cuenta">${num(x.valor)} de ${num(x.meta)} ${esc(x.medida)}</span></div>`).join('')}</div>
  </section>`;
}

function tablero() {
  const esperas = datos.videos.flatMap((v) => datos.pasos.filter((p) => estadoDe(v, p) === 'espera').map((p) => ({ v, p, s: pasoDe(v, p.id) })));
  const alerta = esperas.length
    ? `<section class="alerta" aria-labelledby="t-espera"><h2 id="t-espera">Espera al creador</h2><ul>${esperas.map(({ v, p, s }) =>
      `<li><b>${esc(v.caso)}</b>: ${p.id}. ${esc(p.nombre)}${s.nota ? `<span>${esc(s.nota)}</span>` : ''}</li>`).join('')}</ul></section>`
    : '<p class="alerta vacia">Nada espera al creador en este momento.</p>';
  const abiertos = datos.videos.filter((v) => !terminado(v)).sort(porNumeroDesc);
  const cerrados = datos.videos.filter(terminado).sort(porNumeroDesc);
  const archivo = cerrados.length
    ? `<details class="archivo" data-clave="archivo"><summary>Casos cerrados (${cerrados.length})</summary><ul>${cerrados.map((v) =>
      `<li><a href="#videos/${esc(v.id)}">Video ${esc(v.numero)}: ${esc(v.caso)}</a><span>${fmtFecha(v.fecha_publicacion_plan, LARGO)}</span></li>`).join('')}</ul></details>`
    : '';
  return `<div class="cabeza"><h1>Tablero</h1><p class="sub">Lo que falta en cada caso, del video más reciente al primero. Lo terminado queda plegado.</p></div>
    ${alerta}${alcance()}${medidores()}
    <h2>Casos en producción</h2>
    ${abiertos.length ? `<div class="expedientes">${abiertos.map(expediente).join('')}</div>` : '<p class="sub">No hay casos abiertos. El siguiente caso se registra con su archivo en data/videos.</p>'}
    ${archivo}`;
}

// Cronograma
function cronograma() {
  const hoy = new Date(), hoyI = isoLocal(hoy);
  const lunes = new Date(hoy);
  lunes.setDate(hoy.getDate() - ((hoy.getDay() + 6) % 7) + desfaseSemana * 7);
  const dias = [...Array(7)].map((_, i) => { const d = new Date(lunes); d.setDate(lunes.getDate() + i); return d; });
  const hitos = (datos.canal.meta_corto_plazo || {}).hitos || [];
  let ocultos = 0;
  const celdas = dias.map((d) => {
    const iso = isoLocal(d);
    const pub = datos.videos.filter((v) => v.fecha_publicacion_plan === iso)
      .map((v) => `<div class="evento publicacion"><span>Sale el video ${esc(v.numero)}</span><small>${esc(v.caso)}</small></div>`);
    const delDia = datos.videos.flatMap((v) => datos.pasos.filter((p) => pasoDe(v, p.id).plan === iso).map((p) => ({ v, p, e: estadoDe(v, p) })));
    ocultos += delDia.filter((x) => x.e === 'hecho').length;
    const ev = delDia.filter((x) => verTerminados || x.e !== 'hecho')
      .map(({ v, p, e }) => `<div class="evento ${esc(e)}"><span>${p.id}. ${esc(p.nombre)}</span><small>${esc(v.caso)}, ${esc(p.responsable)}</small></div>`);
    const hi = hitos.filter((h) => h.fecha === iso).map((h) => `<div class="evento meta"><span>${esc(h.texto)}</span><small>Meta del canal</small></div>`);
    const todo = pub.concat(ev, hi);
    const clases = ['dia', iso === hoyI ? 'hoy' : '', iso < hoyI ? 'pasado' : '', todo.length ? '' : 'vacio'].filter(Boolean).join(' ');
    const nombre = d.toLocaleDateString('es-CO', { weekday: 'long' });
    return `<div class="${clases}"><h3><b>${d.getDate()}</b> ${esc(nombre)}${iso === hoyI ? '<em>Hoy</em>' : ''}</h3>${todo.join('')}</div>`;
  }).join('');
  return `<div class="cabeza"><h1>Cronograma</h1><p class="sub">Semana del ${fmtFecha(isoLocal(dias[0]), DIA_MES)} al ${fmtFecha(isoLocal(dias[6]), LARGO)}.</p></div>
    <div class="controles"><button class="boton" data-semana="-1">Semana anterior</button><button class="boton" data-semana="0"${desfaseSemana === 0 ? ' aria-pressed="true"' : ''}>Esta semana</button><button class="boton" data-semana="1">Semana siguiente</button>
      ${ocultos || verTerminados ? `<button class="boton terminados" data-terminados aria-pressed="${verTerminados}">${verTerminados ? 'Ocultar lo terminado' : `Mostrar lo terminado (${ocultos})`}</button>` : ''}</div>
    <div class="semana-scroll"><div class="semana">${celdas}</div></div>
    <p class="leyenda"><span class="publicacion">Publicación</span><span class="en_curso">En curso</span><span class="espera">Espera al creador</span><span class="hecho">Hecho</span><span class="meta">Meta del canal</span></p>`;
}

// Ficha de cada video
const NOMBRES_ENLACE = { youtube: 'Video en YouTube', documento: 'Documento de producción', guion: 'Guion', voz: 'Voz grabada', cobertura_material_real: 'Cobertura de material real', enlaces_material: 'Enlaces para descargar', audio_real: 'Audio real ubicado', filtro_de_prensa: 'Filtro de prensa', miniaturas: 'Miniaturas', canva: 'Diseño en Canva' };

function videos() {
  const id = location.hash.split('/')[1];
  const lista = datos.videos.slice().sort(porNumeroDesc);
  // Sin video elegido, abre el próximo que sale.
  const v = lista.find((x) => x.id === id) || datos.videos.slice().sort(porFecha).find((x) => !terminado(x)) || lista[0];
  if (!v) return '<div class="cabeza"><h1>Videos</h1><p class="sub">Aún no hay videos. Cada video nuevo es un archivo en data/videos.</p></div>';
  const selector = lista.length > 1
    ? `<nav class="selector" aria-label="Videos">${lista.map((x) => `<a href="#videos/${esc(x.id)}"${x.id === v.id ? ' aria-current="page"' : ''}><span>Video ${esc(x.numero)}</span>${esc(x.caso)}</a>`).join('')}</nav>`
    : '';
  const cabezaTabla = '<thead><tr><th scope="col">Paso</th><th scope="col">Nombre</th><th scope="col">Estado</th><th scope="col">Plan</th><th scope="col">Hecho</th><th scope="col">Nota</th></tr></thead>';
  const fila = (p) => {
    const s = pasoDe(v, p.id), e = estadoDe(v, p);
    return `<tr class="${esc(e)}"><td class="n">${p.id}</td><td><b>${esc(p.nombre)}</b><small>${esc(p.responsable)}</small></td><td>${chip(e)}</td>
      <td class="fecha">${fmtFecha(s.plan)}</td><td class="fecha">${s.real ? fmtFecha(s.real) : ''}</td><td class="nota">${esc(s.nota)}</td></tr>`;
  };
  const tabla = (pasos) => `<div class="tabla-scroll"><table class="tabla">${cabezaTabla}<tbody>${pasos.map(fila).join('')}</tbody></table></div>`;
  const abiertos = datos.pasos.filter((p) => estadoDe(v, p) !== 'hecho');
  const cerrados = datos.pasos.filter((p) => estadoDe(v, p) === 'hecho');
  const enlaces = Object.entries(v.enlaces || {}).filter(([, u]) => typeof u === 'string' && /^https?:\/\//.test(u));
  const fuentes = (v.fuentes || []).map((f) => `<li>${f.url ? enlace(f.url, f.titulo || f.url) : esc(f.titulo)}${f.nota ? ` <small>${esc(f.nota)}</small>` : ''}</li>`).join('');
  const bit = (v.bitacora || []).slice().reverse();
  const entrada = (b) => `<li><time datetime="${esc(b.fecha)}">${fmtFecha(b.fecha)}</time><span>${esc(b.texto)}</span></li>`;
  const m = v.metricas;
  const resultados = m
    ? `<section class="cifras" aria-label="Resultados"><div><b>${num(m.vistas)}</b><span>Vistas</span></div><div><b>${esc(m.ctr_pct ?? '—')} %</b><span>Clics sobre impresiones</span></div><div><b>${esc(m.retencion_pct ?? '—')} %</b><span>Retención media</span></div></section>`
    : '<p class="sub">Se llenan después de publicar.</p>';
  return `<div class="cabeza"><h1>${esc(v.caso)}</h1><p class="sub">Video ${esc(v.numero)}. ${hechos(v)} de ${datos.pasos.length} pasos terminados.</p></div>
    ${selector}
    <section class="caratula" aria-label="Datos del caso"><span class="pestana">Video ${esc(v.numero)}</span>${sello(v)}
      <dl>
        <div><dt>Título</dt><dd>${esc(v.titulo_trabajo)}${v.titulo_nota ? `<small>${esc(v.titulo_nota)}</small>` : ''}</dd></div>
        <div><dt>Ángulo</dt><dd>${esc(v.angulo)}</dd></div>
        <div><dt>Demanda</dt><dd>${esc(v.demanda)}</dd></div>
        <div><dt>Formato</dt><dd>${esc(v.formato)}</dd></div>
        <div><dt>Duración objetivo</dt><dd>${esc(v.duracion_objetivo_min)} minutos</dd></div>
        <div><dt>Publicación</dt><dd>${fmtFecha(v.fecha_publicacion_plan, LARGO)}</dd></div>
      </dl>
      ${enlaces.length ? `<p class="enlaces">${enlaces.map(([k, u]) => enlace(u, NOMBRES_ENLACE[k] || mayuscula(k))).join('')}</p>` : ''}
    </section>
    <h2>Pasos abiertos</h2>${abiertos.length ? tabla(abiertos) : '<p class="sub">Todos los pasos están terminados.</p>'}
    ${cerrados.length ? `<details class="plegable" data-clave="ficha-cerrados-${esc(v.id)}"><summary>Pasos terminados (${cerrados.length})</summary>${tabla(cerrados)}</details>` : ''}
    <h2>Resultados</h2>${resultados}
    <h2>Fuentes verificadas</h2>${fuentes ? `<ol class="fuentes">${fuentes}</ol>` : '<p class="sub">Se llenan al terminar la investigación y la verificación.</p>'}
    <h2>Bitácora</h2>${bit.length ? `<ol class="bitacora">${bit.slice(0, 8).map(entrada).join('')}</ol>
      ${bit.length > 8 ? `<details class="plegable" data-clave="bitacora-${esc(v.id)}"><summary>Entradas anteriores (${bit.length - 8})</summary><ol class="bitacora">${bit.slice(8).map(entrada).join('')}</ol></details>` : ''}`
      : '<p class="sub">Sin entradas todavía.</p>'}`;
}

// Canal y metas
const PAIS = { si: 'Disponible en Colombia', no: 'No disponible en Colombia', invitacion: 'Por invitación', por_confirmar: 'Por confirmar en Colombia' };
const REQUISITOS = {
  suscriptores: 'Suscriptores',
  videos_90_dias: 'Videos públicos en los últimos 90 días',
  horas_reproduccion: 'Horas de reproducción en los últimos 12 meses',
};

function tarjetaYoutube(c, m, meta) {
  if (!meta || !meta.niveles) return '';
  return `<article class="plataforma youtube">
    <header><h3>YouTube</h3>${enlace(c.url, c.identificador)}<p class="seguidores"><b>${num(m.suscriptores)}</b> suscriptores al ${fmtFecha(m.actualizado, DIA_MES)}</p></header>
    ${meta.niveles.map((n) => `<section class="programa"><div class="programa-cabeza"><h4>${esc(n.nombre)}</h4><span class="pais si">${PAIS.si}</span></div>
      <p>${esc(n.habilita)}</p>
      ${Object.entries(n.requisitos || {}).map(([k, obj]) => `<div class="requisito"><span>${esc(REQUISITOS[k] || mayuscula(k))}</span><span class="cifra-req">${num(m[k])} de ${num(obj)}</span></div>${barra(m[k], obj, REQUISITOS[k] || k)}`).join('')}
      ${n.alternativa ? `<p class="nota">${esc(n.alternativa)}</p>` : ''}${n.aviso ? `<p class="nota aviso">${esc(n.aviso)}</p>` : ''}
    </section>`).join('')}
  </article>`;
}

function tarjetaPlataforma(pl) {
  const medida = pl.medida || 'seguidores';
  return `<article class="plataforma ${esc(pl.id)}">
    <header><h3>${esc(pl.nombre)}</h3>${pl.url ? enlace(pl.url, pl.cuenta) : esc(pl.cuenta)}<p class="seguidores"><b>${num(pl.seguidores)}</b> ${esc(medida)} al ${fmtFecha(pl.fecha_dato, DIA_MES)}</p></header>
    ${(pl.programas || []).map((g) => `<section class="programa${g.colombia === 'no' ? ' cerrado' : ''}">
      <div class="programa-cabeza"><h4>${esc(g.nombre)}</h4><span class="pais ${esc(g.colombia)}">${esc(PAIS[g.colombia] || g.colombia)}</span></div>
      <p>${esc(g.requisitos)}</p>
      ${g.meta ? `<div class="requisito"><span>${esc(mayuscula(medida))}</span><span class="cifra-req">${num(pl.seguidores)} de ${num(g.meta)}</span></div>${barra(pl.seguidores, g.meta, `${pl.nombre}: ${g.nombre}`)}` : ''}
      ${g.nota ? `<p class="nota">${esc(g.nota)}</p>` : ''}
      ${g.fuente && g.fuente.url ? `<p class="fuente">Fuente: ${enlace(g.fuente.url, g.fuente.titulo || g.fuente.url)}</p>` : ''}
    </section>`).join('')}
  </article>`;
}

function canal() {
  const c = datos.canal, m = c.metricas || {}, meta = c.meta_corto_plazo, mp = c.metas_plataformas || {};
  const hoy = hoyIso();
  const hitos = (meta && meta.hitos) || [];
  const proximos = hitos.filter((h) => h.fecha >= hoy), pasados = hitos.filter((h) => h.fecha < hoy);
  const hito = (h) => `<li><time datetime="${esc(h.fecha)}">${fmtFecha(h.fecha, LARGO)}</time><span>${esc(h.texto)}</span></li>`;
  const bloqueHitos = hitos.length ? `<h2>Hitos</h2>${proximos.length ? `<ol class="hitos">${proximos.map(hito).join('')}</ol>` : '<p class="sub">No hay hitos próximos.</p>'}
    ${pasados.length ? `<details class="plegable" data-clave="hitos-cumplidos"><summary>Hitos cumplidos (${pasados.length})</summary><ol class="hitos pasados">${pasados.map(hito).join('')}</ol></details>` : ''}` : '';
  const plan = meta && (meta.acciones || []).length ? `<h2>Plan</h2><ol class="plan">${meta.acciones.map((a) => `<li>${esc(a)}</li>`).join('')}</ol>` : '';
  const ideas = (c.ideas || []).length ? `<h2>Ideas guardadas</h2><ul class="ideas">${c.ideas.map((i) => `<li><span class="etiqueta">${esc(i.formato)}</span>
    <div><b>${esc(i.tema)}</b>${i.nota ? `<p>${esc(i.nota)}</p>` : ''}<small>Guardada el ${fmtFecha(i.registrada, LARGO)}</small></div></li>`).join('')}</ul>` : '';
  return `<div class="cabeza"><h1>Canal y metas</h1><p class="sub">${enlace(c.url, `${c.nombre} en YouTube`)}. Cifras de YouTube Studio al ${fmtFecha(m.actualizado, LARGO)}.</p></div>
    <section class="cifras" aria-label="Cifras del canal">
      <div><b>${num(m.suscriptores)}</b><span>Suscriptores</span></div>
      <div><b>${num(m.horas_reproduccion)}</b><span>Horas de reproducción</span></div>
      <div><b>${num(m.videos_publicados)}</b><span>Videos publicados</span></div>
      <div><b>${datos.videos.filter((v) => !terminado(v)).length}</b><span>Casos en producción</span></div>
    </section>
    <h2>Metas de monetización</h2>
    ${meta ? `<p class="sub ancho"><b>${esc(meta.titulo)}.</b> ${esc(meta.enfoque)}</p>` : ''}
    ${mp.nota ? `<p class="sub ancho">${esc(mp.nota)}</p>` : ''}
    <div class="plataformas">${tarjetaYoutube(c, m, meta)}${(mp.plataformas || []).map(tarjetaPlataforma).join('')}</div>
    ${plan}${bloqueHitos}${ideas}`;
}

const VISTAS = { tablero, cronograma, videos, canal };

function pie() {
  $('#pie').textContent = 'Datos del ' + new Date(datos.generado).toLocaleString('es-CO', { dateStyle: 'long', timeStyle: 'short' });
}

function pintar() {
  if (!datos) return;
  if (!VISTAS[vista]) vista = 'tablero';
  // Los plegables abiertos siguen abiertos cuando los datos se recargan.
  const abiertos = new Set([...document.querySelectorAll('details[open][data-clave]')].map((d) => d.dataset.clave));
  if (datos.canal.lema) $('#lema').textContent = datos.canal.lema;
  document.querySelectorAll('nav button').forEach((b) => b.setAttribute('aria-selected', String(b.dataset.vista === vista)));
  $('#contenido').innerHTML = VISTAS[vista]();
  document.querySelectorAll('details[data-clave]').forEach((d) => { if (abiertos.has(d.dataset.clave)) d.open = true; });
  pie();
}

async function cargar() {
  try {
    let r = await fetch('api/estado', { cache: 'no-store' });
    if (r.status === 401) { location.href = 'login'; return; }
    if (!r.ok) {
      // Versión estática (GitHub Pages): los datos vienen en un archivo y no hay sesión.
      r = await fetch('estado.json', { cache: 'no-store' });
      if (!r.ok) throw new Error(r.status);
      $('#salir').hidden = true;
    }
    const nuevo = await r.json();
    const nuevaFirma = JSON.stringify({ ...nuevo, generado: 0 });
    if (datos && nuevaFirma === firma) { datos.generado = nuevo.generado; pie(); return; }
    datos = nuevo;
    firma = nuevaFirma;
    pintar();
  } catch (e) {
    if (!datos) $('#contenido').innerHTML = '<div class="aviso">No se pudieron cargar los datos del tablero. Se intenta de nuevo en un minuto.</div>';
  }
}

document.addEventListener('click', (e) => {
  const tab = e.target.closest('nav button[data-vista]');
  if (tab) { location.hash = tab.dataset.vista; return; }
  if (e.target.closest('[data-terminados]')) { verTerminados = !verTerminados; pintar(); return; }
  const sem = e.target.closest('[data-semana]');
  if (sem) { const n = Number(sem.dataset.semana); desfaseSemana = n === 0 ? 0 : desfaseSemana + n; pintar(); }
});
window.addEventListener('hashchange', () => {
  vista = location.hash.slice(1).split('/')[0] || 'tablero';
  pintar();
  window.scrollTo(0, 0);
});

cargar();
setInterval(cargar, 60000);
