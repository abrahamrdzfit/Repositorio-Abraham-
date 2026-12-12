// Carruseles de valor (confianza y pre-lanzamiento) · diciembre.
// Fuente: Notion «Calendario de contenido». Mismos tipos de slide que contenido.js, más «pasos» (lista en claro).
// Regla: no afirmar qué músculo trabaja más; hablar de técnica, control y progreso.
module.exports = [
  {
    id: '01-sentadilla-mismo-peso', palabra: 'RUTINA', fecha: '2026-12-16',
    slides: [
      { tipo: 'gancho', kicker: 'SENTADILLA', titulo: 'Meses con el <span>mismo peso</span> en sentadilla', aclaracion: 'Y no sabes por qué.' },
      { tipo: 'identificacion', texto: 'Cada semana pones los mismos discos y sales igual que la semana <span>pasada</span>.', aclaracion: 'No es falta de ganas.' },
      { tipo: 'bucle', kicker: 'POR QUÉ PASA', titulo: 'Casi siempre es <span>esto</span>', items: [
        { t: 'No anotas', d: 'Si no registras, no sabes qué superar' },
        { t: 'Cambias de rutina', d: 'Cada semana empiezas de cero' },
        { t: 'Te quedas cómodo', d: 'Siempre terminas igual de lejos del fallo' } ] },
      { tipo: 'pasos', kicker: 'QUÉ HACER', titulo: 'Tres cosas desde tu <span>próxima</span> sesión', items: [
        { n: '01', t: 'Anota cada serie', d: 'Peso, repeticiones y RIR' },
        { n: '02', t: 'Usa el RIR', d: 'Cuántas reps te quedaron en reserva' },
        { n: '03', t: 'Reps antes que peso', d: 'Llega al tope del rango y luego súbele' } ] },
      { tipo: 'precio', kicker: 'TE LA REGALO', titulo: 'Una semana para que lo <span>pruebes</span>', texto: 'Rutina Express: 3 rutinas, tabla de registro y cómo usar el RIR.', precio: { tipo: 'gratis' } },
      { tipo: 'cta', aclaracion: 'y te mando la semana gratis' },
    ],
  },
  {
    id: '02-enero-febrero', palabra: 'GLUTEO', fecha: '2026-12-23',
    slides: [
      { tipo: 'gancho', kicker: 'AÑO NUEVO', titulo: 'Empiezas enero con todo y en febrero lo <span>dejas</span>', aclaracion: 'Este año, no.' },
      { tipo: 'identificacion', texto: 'Seis días de gym, cero tortillas y dormir ocho horas. Para el 20 de enero ya no puedes <span>más</span>.', aclaracion: 'No te faltó disciplina. Te sobró plan.' },
      { tipo: 'bucle', kicker: 'POR QUÉ PASA', titulo: 'Un plan que no <span>aguantas</span>', items: [
        { t: 'Demasiados días', d: 'Lo que no cabe en tu semana no dura' },
        { t: 'Sin orden', d: 'No sabes qué sigue después de la semana 2' },
        { t: 'Sin registro', d: 'No ves que avanzas y te desanimas' } ] },
      { tipo: 'pasos', kicker: 'QUÉ HACER', titulo: 'Arranca con <span>estructura</span>', items: [
        { n: '01', t: 'Pocos días, pero fijos', d: 'Los que sí vas a cumplir' },
        { n: '02', t: 'Un plan por fases', d: 'Sabes qué toca cada semana' },
        { n: '03', t: 'Anota tus cargas', d: 'Para ver que sí avanzas' } ] },
      { tipo: 'precio', kicker: 'PROGRAMA NUEVO', titulo: 'Glúteo <span>12 semanas</span>', lista: ['2 días de pierna a la semana', '3 fases de 4 semanas', 'Principiante, intermedio y avanzado'], precio: { tipo: 'fecha', k: 'ABRE EL', fecha: '4 ENE', der: 'Precio fundador<br><b>por 72 horas</b>' } },
      { tipo: 'cta', aclaracion: 'y te aviso primero' },
    ],
  },
  {
    id: '03-semana-gluteo', palabra: 'GLUTEO', fecha: '2026-12-30',
    slides: [
      { tipo: 'gancho', kicker: 'GLÚTEO 12 SEMANAS', titulo: '¿Quieres que te ayude a entrenar pierna con <span>orden</span>?', aclaracion: 'Así se ve una semana del programa.' },
      { tipo: 'pasos', kicker: 'DÍA 1 · FASE 1 · INTERMEDIO', titulo: 'Día <span>1</span>', tam: 110, items: [
        { n: '01', t: 'Hip thrust con barra', d: '4 × 10–12 · RIR 2 · pausa arriba' },
        { n: '02', t: 'Peso muerto rumano', d: '3 × 10–12 · RIR 2 · baja en 3 s' },
        { n: '03', t: 'Sentadilla búlgara', d: '3 × 10–12 por pierna · RIR 2' },
        { n: '04', t: 'Curl femoral acostado', d: '3 × 12–15 · RIR 1–2' },
        { n: '05', t: 'Superserie con banda', d: 'Abducción + puente de glúteo' } ] },
      { tipo: 'bucle', kicker: 'DÍA 2 · FASE 1 · INTERMEDIO', titulo: 'Día <span>2</span>', tam: 110, items: [
        { n: '01', t: 'Sentadilla o hack', d: '3 × 10–12 · RIR 2' },
        { n: '02', t: 'Hip thrust a una pierna', d: '3 × 12 por pierna · RIR 2' },
        { n: '03', t: 'Zancada atrás en Smith', d: '3 × 10–12 por pierna · RIR 2' },
        { n: '04', t: 'Extensión de cadera 45°', d: '3 × 12–15 · RIR 1–2' },
        { n: '05', t: 'Superserie', d: 'Patada en polea + abducción con banda' } ] },
      { tipo: 'pasos', kicker: 'CÓMO SE USA', titulo: 'Solo llegas y lo <span>haces</span>', items: [
        { t: 'Lunes y jueves', d: 'Deja 2 o 3 días entre el Día 1 y el Día 2' },
        { t: 'Anota tu carga', d: 'Cada serie, en la tabla del PDF' },
        { t: 'Cada 4 semanas, nueva fase', d: 'Técnica, luego carga, luego intensidad' } ] },
      { tipo: 'precio', kicker: 'ABRE EL 4 DE ENERO', titulo: 'Tu plan de <span>12 semanas</span>', lista: ['Principiante, intermedio y avanzado', 'PDF por fase y tabla de cargas', 'Cupón para asesoría 1 a 1'], precio: { tipo: 'fundador', fundador: 449, normal: 699 } },
      { tipo: 'cta', aclaracion: 'y te aparto el precio fundador' },
    ],
  },
];
