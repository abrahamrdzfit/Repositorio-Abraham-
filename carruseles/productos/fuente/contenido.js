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
  {
    id: '05-guia-tecnica', palabra: 'TECNICA',
    slides: [
      { tipo: 'gancho', kicker: 'GUÍA DE TÉCNICA', titulo: 'Antes de subirle peso, hazlo <span>bien</span>.', aclaracion: 'Los 10 ejercicios básicos, paso a paso.' },
      { tipo: 'identificacion', texto: 'Le subes al peso cada semana, pero nadie te ha dicho si lo estás haciendo <span>bien</span>.', aclaracion: 'Más peso con mala técnica no es progreso.' },
      { tipo: 'producto', kicker: 'TÉCNICA PRIMERO', titulo: ['GUÍA DE', 'TÉCNICA'], sub: '10 EJERCICIOS CLAVE', texto: 'Los básicos que van en casi cualquier rutina, explicados para que los hagas con control.', chips: ['PDF', 'VIDEOS'] },
      { tipo: 'bucle', kicker: 'QUÉ TRAE', titulo: 'Los <span>básicos</span>, bien hechos', items: [
        { t: '10 ejercicios clave', d: 'Sentadilla, peso muerto rumano, hip thrust, press…' },
        { t: 'Paso a paso', d: 'Posición, recorrido y respiración' },
        { t: 'Errores comunes', d: 'Y cómo corregirlos' },
        { t: 'Videos cortos', d: 'De cada ejercicio' } ] },
      { tipo: 'precio', kicker: 'PARA QUIÉN', titulo: 'Para ti si quieres <span>entrenar mejor</span>', texto: 'Si empiezas o si llevas tiempo y nunca te corrigieron la técnica.', precio: { tipo: 'fundador', fundador: 129, normal: 199 } },
      { tipo: 'cta', aclaracion: 'y te mando la guía por DM' },
    ],
  },
  {
    id: '06-rutina-casa', palabra: 'CASA',
    slides: [
      { tipo: 'gancho', kicker: 'SIN GYM', titulo: '¿No te da el tiempo de ir al <span>gym</span>?', aclaracion: 'Entrena en casa, pero con estructura.' },
      { tipo: 'identificacion', texto: 'Pones un video de YouTube, haces lo que sale y al otro día ya no sabes qué <span>sigue</span>.', aclaracion: 'En casa también se necesita un plan.' },
      { tipo: 'producto', kicker: 'EN CASA', titulo: ['RUTINA', 'EN CASA'], sub: '4 SEMANAS', texto: 'Cuatro semanas con progresión, con poco equipo y poco espacio.', chips: ['4 SEMANAS', 'POCO EQUIPO', 'PDF'] },
      { tipo: 'bucle', kicker: 'QUÉ TRAE', titulo: 'Todo lo que <span>ocupas</span>', items: [
        { n: '01', t: 'Rutinas por día', d: 'Qué hacer y cuánto descansar' },
        { n: '02', t: 'Progresión', d: 'Cada semana un poco más' },
        { n: '03', t: 'Tabla de registro', d: 'Para ver tu avance semanal' } ] },
      { tipo: 'precio', kicker: 'PARA QUIÉN', titulo: 'Para ti si entrenas <span>en casa</span>', texto: 'Con lo que tengas a la mano. Si luego quieres más, hay programa con mancuernas.', precio: { tipo: 'fundador', fundador: 159, normal: 249 } },
      { tipo: 'cta', aclaracion: 'y te mando la info por DM' },
    ],
  },
  {
    id: '07-torso-brazos', palabra: 'TORSO',
    slides: [
      { tipo: 'gancho', kicker: 'HIPERTROFIA', titulo: 'Llevas meses igual y no es por <span>falta de ganas</span>.', aclaracion: 'Es por falta de estructura.' },
      { tipo: 'identificacion', texto: 'Haces pecho el lunes, brazo el viernes, y el peso que mueves no se <span>mueve</span>.', aclaracion: 'Sin progresión de cargas, el cuerpo no tiene por qué cambiar.' },
      { tipo: 'producto', kicker: 'PROGRAMA', titulo: ['TORSO', 'Y BRAZOS'], sub: '10 SEMANAS', texto: 'Pecho, espalda, hombro y brazo con progresión de cargas semana a semana.', chips: ['PDF', 'APP FEAST', '10 SEMANAS'] },
      { tipo: 'bucle', kicker: 'CÓMO ESTÁ ARMADO', titulo: 'Nada al <span>aventón</span>', items: [
        { n: '01', t: 'Series, reps y RIR', d: 'Claros en cada día' },
        { n: '02', t: 'Progresión de cargas', d: 'Sabes cuándo y cuánto subir' },
        { n: '03', t: 'Tabla semanal', d: 'Para anotar y comparar' } ] },
      { tipo: 'precio', kicker: 'QUÉ INCLUYE', titulo: 'Todo en PDF y en la <span>app</span>', lista: ['10 semanas de entrenamiento', 'Cómo progresar semana a semana', 'Plan cargado en la app Feast', 'Cupón para asesoría 1 a 1'], precio: { tipo: 'fundador', fundador: 449, normal: 699 } },
      { tipo: 'cta', aclaracion: 'y te aparto el precio fundador' },
    ],
  },
  {
    id: '08-full-body', palabra: 'FULLBODY',
    slides: [
      { tipo: 'gancho', kicker: 'POCO TIEMPO', titulo: 'Solo tienes 3 días. Con eso <span>alcanza</span>.', aclaracion: 'Si están bien armados.' },
      { tipo: 'identificacion', texto: 'Te armas una rutina de 5 días, faltas dos y sientes que ya <span>fallaste</span>.', aclaracion: 'Mejor un plan que sí puedas cumplir.' },
      { tipo: 'producto', kicker: 'PROGRAMA', titulo: ['FULL BODY'], sub: '3 DÍAS · 8 SEMANAS', texto: 'Cuerpo completo en cada sesión, con progresión durante 8 semanas.', chips: ['3 DÍAS', 'PDF', 'APP FEAST'] },
      { tipo: 'bucle', kicker: 'TU SEMANA', titulo: '3 sesiones, <span>cuerpo completo</span>', items: [
        { n: 'L', t: 'Sesión A', d: 'Cuerpo completo' },
        { n: 'M', t: 'Sesión B', d: 'Cuerpo completo, otros ejercicios' },
        { n: 'V', t: 'Sesión C', d: 'Cuerpo completo y registro de cargas' } ] },
      { tipo: 'precio', kicker: 'PARA QUIÉN', titulo: 'Para ti si tienes <span>poco tiempo</span>', texto: 'Trabajo, escuela, familia. Tres días a la semana y ya.', precio: { tipo: 'fundador', fundador: 359, normal: 549 } },
      { tipo: 'cta', aclaracion: 'y te aparto el precio fundador' },
    ],
  },
  {
    id: '09-gym-desde-cero', palabra: 'CERO',
    slides: [
      { tipo: 'gancho', kicker: 'PRINCIPIANTES', titulo: 'Llegas al gym y no sabes ni por dónde <span>empezar</span>.', aclaracion: 'Normal. Para eso es esto.' },
      { tipo: 'identificacion', texto: 'Das una vuelta, usas la máquina que está libre y te vas sin saber si sirvió de <span>algo</span>.', aclaracion: 'A todos nos pasó al principio.' },
      { tipo: 'producto', kicker: 'PROGRAMA', titulo: ['GYM DESDE', 'CERO'], sub: '8 SEMANAS', texto: 'Qué hacer cada día, máquina por máquina, con la técnica explicada.', chips: ['PDF', 'VIDEOS', '8 SEMANAS'] },
      { tipo: 'bucle', kicker: 'QUÉ TRAE', titulo: 'Para que llegues con <span>confianza</span>', items: [
        { n: '01', t: 'Plan por día', d: 'Sabes qué te toca antes de llegar' },
        { n: '02', t: 'Técnica en video', d: 'Cómo usar cada máquina' },
        { n: '03', t: '8 semanas', d: 'Para agarrar el hábito y la forma' } ] },
      { tipo: 'precio', kicker: 'PARA QUIÉN', titulo: 'Para ti si vas <span>empezando</span>', texto: 'Si nunca has entrenado o si regresas después de mucho tiempo.', precio: { tipo: 'fundador', fundador: 329, normal: 499 } },
      { tipo: 'cta', aclaracion: 'y te mando la info por DM' },
    ],
  },
  {
    id: '10-casa-mancuernas', palabra: 'MANCUERNAS',
    slides: [
      { tipo: 'gancho', kicker: 'EN CASA', titulo: 'Un par de mancuernas y una silla. Es <span>todo</span>.', aclaracion: 'Para entrenar 8 semanas con progresión.' },
      { tipo: 'identificacion', texto: 'Compraste mancuernas, las usaste dos semanas y ahora detienen la <span>puerta</span>.', aclaracion: 'No era el equipo. Faltaba el plan.' },
      { tipo: 'producto', kicker: 'PROGRAMA', titulo: ['CASA CON', 'MANCUERNAS'], sub: '8 SEMANAS', texto: 'Pensado para el equipo que ya tienes: mancuernas y una banca o silla.', chips: ['PDF', 'APP FEAST', '8 SEMANAS'] },
      { tipo: 'bucle', kicker: 'QUÉ TRAE', titulo: 'En casa, con <span>estructura</span>', items: [
        { n: '01', t: '8 semanas', d: 'Con progresión de cargas y reps' },
        { n: '02', t: 'Tu equipo', d: 'Mancuernas y banca o silla' },
        { n: '03', t: 'Registro semanal', d: 'Para ver tu avance' } ] },
      { tipo: 'precio', kicker: 'PARA QUIÉN', titulo: 'Para ti si entrenas <span>en casa</span>', texto: 'Y quieres algo más serio que videos sueltos.', precio: { tipo: 'fundador', fundador: 329, normal: 499 } },
      { tipo: 'cta', aclaracion: 'y te mando la info por DM' },
    ],
  },
  {
    id: '11-pack-gluteo-pro', palabra: 'GLUTEOPRO',
    slides: [
      { tipo: 'gancho', kicker: 'PAQUETE', titulo: 'El programa, los videos y la app. <span>Todo junto</span>.', aclaracion: 'Pack Glúteo Pro.' },
      { tipo: 'identificacion', texto: 'Tienes el PDF, pero a la hora de hacer el ejercicio te quedan <span>dudas</span>.', aclaracion: 'Por eso el pack trae los videos.' },
      { tipo: 'producto', kicker: 'LA MEJOR COMPRA', titulo: ['PACK', 'GLÚTEO PRO'], sub: 'PROGRAMA + VIDEOS + APP', texto: 'Glúteo 12 semanas con todo lo que necesitas para hacerlo bien.', chips: ['PDF', 'VIDEOS', 'APP FEAST'] },
      { tipo: 'bucle', kicker: 'QUÉ INCLUYE', titulo: 'Todo en un <span>solo pago</span>', items: [
        { n: '01', t: 'Glúteo 12 semanas', d: '3 fases, 3 niveles' },
        { n: '02', t: 'Videos de técnica', d: 'De cada ejercicio del programa' },
        { n: '03', t: 'Plan en la app', d: 'Registra tus cargas desde el celular' },
        { n: '04', t: 'Cupón', d: 'Para asesoría 1 a 1' } ] },
      { tipo: 'precio', kicker: 'PRECIO', titulo: 'El paquete <span>completo</span>', texto: 'Si ya ibas a entrar a Glúteo 12 semanas, este es el que te conviene.', precio: { tipo: 'fundador', fundador: 849, normal: 1199 } },
      { tipo: 'cta', aclaracion: 'y te aparto el precio fundador' },
    ],
  },
  {
    id: '12-pack-hipertrofia-pro', palabra: 'TORSOPRO',
    slides: [
      { tipo: 'gancho', kicker: 'PAQUETE', titulo: 'El programa, los videos y la app. <span>Todo junto</span>.', aclaracion: 'Pack Hipertrofia Pro.' },
      { tipo: 'identificacion', texto: 'Sabes qué ejercicio toca, pero no si lo estás haciendo <span>bien</span>.', aclaracion: 'Por eso el pack trae los videos.' },
      { tipo: 'producto', kicker: 'LA MEJOR COMPRA', titulo: ['PACK', 'HIPERTROFIA PRO'], sub: 'PROGRAMA + VIDEOS + APP', texto: 'Torso y Brazos 10 semanas con todo lo que necesitas para hacerlo bien.', chips: ['PDF', 'VIDEOS', 'APP FEAST'] },
      { tipo: 'bucle', kicker: 'QUÉ INCLUYE', titulo: 'Todo en un <span>solo pago</span>', items: [
        { n: '01', t: 'Torso y Brazos', d: '10 semanas con progresión' },
        { n: '02', t: 'Videos de técnica', d: 'De cada ejercicio del programa' },
        { n: '03', t: 'Plan en la app', d: 'Registra tus cargas desde el celular' },
        { n: '04', t: 'Cupón', d: 'Para asesoría 1 a 1' } ] },
      { tipo: 'precio', kicker: 'PRECIO', titulo: 'El paquete <span>completo</span>', texto: 'Si ya ibas a entrar a Torso y Brazos, este es el que te conviene.', precio: { tipo: 'fundador', fundador: 849, normal: 1199 } },
      { tipo: 'cta', aclaracion: 'y te aparto el precio fundador' },
    ],
  },
  {
    id: '13-team-ar', palabra: 'TEAM',
    slides: [
      { tipo: 'gancho', kicker: 'MEMBRESÍA', titulo: 'Entrenar solo <span>cuesta más</span>.', aclaracion: 'Entrena con el Team AR.' },
      { tipo: 'identificacion', texto: 'Empiezas motivado, pero a la tercera semana nadie nota si <span>faltas</span>.', aclaracion: 'En equipo es más fácil no aflojar.' },
      { tipo: 'producto', kicker: 'ENTRENA EN EQUIPO', titulo: ['TEAM AR'], sub: 'MEMBRESÍA MENSUAL', texto: 'Rutinas en la app, un grupo privado y dudas resueltas por mí.', chips: ['APP FEAST', 'GRUPO', 'MENSUAL'] },
      { tipo: 'bucle', kicker: 'QUÉ INCLUYE', titulo: 'Cada <span>mes</span>', items: [
        { n: '01', t: 'Rutinas en la app', d: 'Para registrar tus cargas' },
        { n: '02', t: 'Grupo privado', d: 'Con el Team AR' },
        { n: '03', t: 'Dudas resueltas', d: 'Directo conmigo' } ] },
      { tipo: 'precio', kicker: 'PRECIO FUNDADOR', titulo: 'Entra con <span>precio fundador</span>', texto: 'Para los primeros del Team. Cancelas cuando quieras.', precio: { tipo: 'mensual', fundador: 249, normal: 349 } },
      { tipo: 'cta', aclaracion: 'y te mando la info por DM' },
    ],
  },
];
