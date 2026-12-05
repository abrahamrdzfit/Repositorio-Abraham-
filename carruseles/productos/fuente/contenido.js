// Carruseles de productos · Mes 1. Fuente: Notion «Plan de productos · Abraham Rodríguez».
// Tipos de slide: gancho, identificacion, producto, bucle (carbón), precio, cta.
module.exports = [
  {
    id: '01-rutina-express', palabra: 'RUTINA',
    slides: [
      { tipo: 'gancho', kicker: 'SEMANA GRATIS', titulo: '¿Quieres ver cómo programo antes de <span>pagar</span> algo?', aclaracion: 'Te mando una semana completa.' },
      { tipo: 'identificacion', texto: 'Bajas rutinas de internet y a la semana ya no sabes ni qué te <span>toca</span>.', aclaracion: 'Sin registro, sin progresión, sin estructura.' },
      { tipo: 'producto', kicker: 'TE LA REGALO', titulo: ['RUTINA', 'EXPRESS'], sub: '7 DÍAS', texto: 'Una semana armada igual que se la armo a mis clientes.', chips: ['3 SESIONES', 'FULL BODY', 'PDF'] },
      { tipo: 'bucle', kicker: 'QUÉ TE LLEGA', titulo: 'Todo para que la <span>uses</span> bien', items: [
        { t: '3 rutinas full body', d: 'Series, reps, RIR y descansos claros' },
        { t: 'Tabla de registro', d: 'Para anotar tus cargas cada sesión' },
        { t: 'Qué es el RIR', d: 'Y cómo usarlo para saber cuánto pesar' },
        { t: 'Cupón', d: 'Para el programa estrella, con fecha límite' } ] },
      { tipo: 'precio', kicker: 'PARA QUIÉN', titulo: 'Para ti si quieres <span>probar</span> cómo entreno', texto: 'Nivel intermedio sencillo. Si ya vas al gym, la puedes hacer desde el lunes.', precio: { tipo: 'gratis' } },
      { tipo: 'cta', aclaracion: 'y te la mando por DM' },
    ],
  },
  {
    id: '02-recetario', palabra: 'RECETAS',
    slides: [
      { tipo: 'gancho', kicker: 'RECETARIO GRATIS', titulo: 'Comer bien no es vivir a <span>pechuga y arroz</span>', aclaracion: 'Ni en diciembre.' },
      { tipo: 'identificacion', texto: 'El lunes arrancas con todo y para el miércoles ya te <span>aburriste</span> de comer lo mismo.', aclaracion: 'No te falta fuerza de voluntad. Te faltan opciones.' },
      { tipo: 'producto', kicker: 'TE LO REGALO', titulo: ['RECETARIO'], sub: '16 RECETAS', texto: 'Recetas fáciles, con sus porciones, de alguien que entrena y estudia nutrición.', chips: ['16 RECETAS', 'PLAN DEL DOMINGO', 'PDF'] },
      { tipo: 'bucle', kicker: 'QUÉ TRAE', titulo: 'Comida <span>rica</span> y con estructura', items: [
        { t: '16 recetas', d: 'Fáciles, con sus porciones' },
        { t: 'Plan del domingo', d: 'Cocinas una vez y comes toda la semana' },
        { t: 'Modo posada', d: 'Cómo comer en fiestas sin culpa' } ] },
      { tipo: 'precio', kicker: 'MODO POSADA', titulo: 'Es diciembre. <span>Se vale.</span>', texto: 'Te digo cómo disfrutar las fiestas sin tirar todo lo que llevas del año.', precio: { tipo: 'gratis' } },
      { tipo: 'cta', aclaracion: 'y te lo mando por DM' },
    ],
  },
  {
    id: '03-gluteo-12', palabra: 'GLUTEO',
    slides: [
      { tipo: 'gancho', kicker: 'PROGRAMA NUEVO', titulo: 'Ya vas al gym. Te falta el <span>plan</span>.', aclaracion: '12 semanas de tren inferior con estructura.' },
      { tipo: 'identificacion', texto: 'Cada semana haces ejercicios distintos y nunca sabes si vas <span>progresando</span>.', aclaracion: 'Sin plan, cada día empiezas de cero.' },
      { tipo: 'producto', kicker: 'PROGRAMA ESTRELLA', titulo: ['GLÚTEO'], sub: '12 SEMANAS', texto: 'Tren inferior con enfoque en glúteo, en 3 fases de 4 semanas.', chips: ['PRINCIPIANTE', 'INTERMEDIO', 'AVANZADO'] },
      { tipo: 'bucle', kicker: 'CÓMO ESTÁ ARMADO', titulo: '3 fases, una <span>meta</span>', items: [
        { n: '01', t: 'Semanas 1–4', d: 'Técnica y volumen · rangos de 10 a 15' },
        { n: '02', t: 'Semanas 5–8', d: 'Más carga · rangos de 6 a 10' },
        { n: '03', t: 'Semanas 9–12', d: 'Intensificación y semana de descarga' } ] },
      { tipo: 'precio', kicker: 'QUÉ INCLUYE', titulo: 'Todo en PDF y en la <span>app</span>', lista: ['PDF por fase y tabla de cargas', 'Guía de calentamiento', 'Cómo progresar cada semana', 'Cupón para asesoría 1 a 1'], precio: { tipo: 'fundador', fundador: 449, normal: 699 } },
      { tipo: 'cta', aclaracion: 'y te aparto el precio fundador' },
    ],
  },
  {
    id: '04-asesoria', palabra: 'ASESORIA',
    slides: [
      { tipo: 'gancho', kicker: 'ASESORÍA 1 A 1', titulo: '¿Quieres que te ayude a entrenar y <span>comer</span> con un plan para ti?', aclaracion: 'Cupos limitados.' },
      { tipo: 'identificacion', texto: 'Uno te da la rutina, otro la dieta, y ninguno habla con el <span>otro</span>.', aclaracion: 'Y tú en medio, adivinando.' },
      { tipo: 'producto', kicker: 'CON CABEZA, CON GUSTO', titulo: ['ASESORÍA', '1 A 1'], sub: 'ENTRENAMIENTO + NUTRICIÓN', texto: 'El entrenador que sí sabe de nutrición. Todo en un solo plan.', chips: ['APP FEAST', 'SEGUIMIENTO', 'LLAMADAS'] },
      { tipo: 'bucle', kicker: 'CÓMO FUNCIONA', titulo: 'Así <span>arrancamos</span>', items: [
        { n: '01', t: 'Evaluación', d: 'Objetivos, historial y horarios' },
        { n: '02', t: 'Llamada de 15 min', d: 'Para ver si es para ti' },
        { n: '03', t: 'Tu plan en 48 h', d: 'Entrenamiento y comida en la app' },
        { n: '04', t: 'Revisión semanal', d: 'Ajustes y mensajes directos conmigo' } ] },
      { tipo: 'precio', kicker: 'INVERSIÓN', titulo: 'Un plan hecho <span>para ti</span>', texto: 'Mensual o por trimestre. Pocos lugares para darle seguimiento real a cada quien.', precio: { tipo: 'asesoria', mensual: 1500, trimestral: 3900 } },
      { tipo: 'cta', aclaracion: 'y te mando el formulario' },
    ],
  },
];
