/* Todo lo que se dice en voz alta. Lo usa el juego y también tools/voces.py, que graba cada frase.
   Si cambias o agregas una frase, vuelve a correr tools/voces.py; mientras no haya grabación, sólo sale el texto. */
(() => {
  const TM = globalThis.TM = globalThis.TM || {};
  TM.TIPOS = [
    { t: 'turista', n: ['Lucía', 'Kenji', 'Amara', 'Olga'], prisa: .9,
      sube: ['¡Hola! Es mi primera vez aquí, qué emoción.', '¿Me llevas? Quiero verlo todo.', '¡Qué taxi tan lindo! Vamos, vamos.'],
      va: ['¡Mira eso! Foto, foto, foto.', 'Nunca vi un atardecer así de rosado.', '¿Siempre llueve tan bonito?', 'Mi mamá no me va a creer esto.'],
      fin: ['¡El mejor taxi del mundo! Gracias.', 'Bueno, ya llegamos. Adiós.'], ay: ['¡Ay! ¡Cuidado!', '¡Mi cámara!'] },
    { t: 'con prisa', n: ['Bruno', 'Renata', 'Iván', 'Carla'], prisa: 1.35,
      sube: ['¡Rápido, llego tarde a una reunión!', 'Si llegas a tiempo, hay buena propina.', 'Arranca ya, por favor.'],
      va: ['¿No hay otra ruta más corta?', 'Acelera, yo miro para otro lado.', 'Mi jefe me va a matar.', 'Vamos bien, vamos bien.'],
      fin: ['¡Justo a tiempo! Te debo una.', 'Llegué tarde, pero llegué.'], ay: ['¿Tienes licencia?', '¡Oye, mi café!'] },
    { t: 'tranquila', n: ['Doña Rosa', 'Don Aldo', 'Mercedes', 'Giulia'], prisa: .7, calma: 1,
      sube: ['Con calmita, que soy de las antiguas.', 'Buenas, despacito nomás.', 'Gracias por parar, qué amable.'],
      va: ['Así se maneja, con respeto.', 'Mi nieto también es taxista.', 'Cuidado con esa esquina, hijito.', 'Antes todo esto era campo.'],
      fin: ['Dios te bendiga, manejas muy bien.', 'Uf, al fin en tierra firme.'], ay: ['¡Ay, mi corazón!', '¡Más despacio, por favor!'] },
    { t: 'aventurero', n: ['Nico', 'Zoe', 'Mateo', 'Aiko'], prisa: 1, loco: 1,
      sube: ['¡Dale, hazlo derrapar!', 'Quiero sentir el viento.', '¿Este carro vuela? Vamos a ver.'],
      va: ['¡Otra vez, otra vez!', '¿Eso fue un derrape? ¡Más!', 'Esto es mejor que la montaña rusa.', '¡Písale a fondo!'],
      fin: ['¡Qué locura! Repetimos mañana.', 'Pensé que ibas a ir más rápido.'], ay: ['¡Jajá, qué golpe!', '¡Oye, mi cabeza!'] },
    { t: 'músico', n: ['Teo', 'Paloma', 'Enzo', 'Maya'], prisa: .95,
      sube: ['¿Te molesta si canto?', 'Voy a tocar esta noche, ¿vienes?', 'Cuidado con mi guitarra.'],
      va: ['Esta canción nació en un taxi.', 'Buen ritmo el de tu motor.', 'Sube un poco la radio.', 'Shh, estoy componiendo.'],
      fin: ['Te voy a dedicar un tema. Gracias.', 'Un poco desafinado el viaje, pero bien.'], ay: ['¡Mi guitarra, no!', '¡Ay! ¡Cuidado!'] } ];
  // lo que cualquiera comenta al pasar por cada ciudad
  TM.LUGAR_DICE = { miami: 'Me encanta la playa a esta hora.', paris: '¡Mira, la Torre Eiffel! Qué hermosa.', roma: 'El Coliseo es todavía más grande de lo que pensaba.', andes: 'Machu Picchu. No tengo palabras.', tokio: 'Tokio brilla como si fuera de día. ¡Qué maravilla!' };
  // Lola, la central de taxis: una frase por paso de la lección y por consejo
  TM.LOLA = {
    hola: 'Hola, soy Lola, de la central de taxis. Vamos a dar una vuelta y te enseño todo.',
    acelera: 'Mantén la tecla y llega hasta el círculo.', dobla: 'Pasa por dentro de los tres círculos.', frena: 'Detente dentro del círculo. Si sigues apretando, el carro va en reversa.',
    derrapa: 'Toma velocidad y dobla con la tecla apretada. Cada derrape llena tu nitro y da plata.', nitro: 'Ahora el nitro. Es la barra celeste bajo la velocidad. Apriétalo en una recta.',
    camara: 'Mira alrededor. Cambia de cámara con la tecla, o arrastra para mirar.', turno: 'Abre tu turno. Se enciende el letrero del techo y la gente te empieza a llamar.',
    recoge: 'Ahí está Lucía. Sigue las flechas amarillas y detente a su lado.', lleva: 'Llévala a su destino. Llegar rápido da propina, pero los golpes se la quitan.',
    garaje: 'Ahora ven a tu casa. Es la casita celeste del mapa. Párate en su círculo y entra.', mapa: 'Último paso. Abre el mapa: ahí están París, Roma, los Andes y las carreras.',
    licencia: '¡Felicitaciones! Ya tienes tu licencia de taxista. La ciudad es tuya.', bien: '¡Muy bien!', bien2: '¡Eso es!', bien3: '¡Perfecto!',
    c_taxi: 'Abre tu turno y la gente te llamará.', c_policia: 'Cuidado, te busca la policía. Aléjate hasta que se apaguen las estrellas.', c_conf: 'Tu pasajero se está asustando. Maneja con más cuidado.',
    c_lluvia: 'Con lluvia la pista resbala. Frena antes de la curva.', c_campo: 'Fuera de la pista pierdes agarre.', c_nitro: 'Te quedaste sin nitro. Derrapa para llenarlo otra vez.',
    c_carrera: 'Ese círculo rosado es una carrera. Párate encima, apuesta y corre.', c_mejora: 'Ya te alcanza para mejorar tu carro. Pasa por tu garaje.', c_nivel: 'Subiste de nivel. Hay carreras nuevas con premios más grandes.',
    c_amigos: 'Hay alguien más en la ciudad. Salúdalo.', c_radio: 'Cada ciudad tiene su propia emisora. Prueba a cambiarla.', c_lejos: 'Por aquí nadie pide taxi. Sigue las flechas hasta la ciudad.', c_postal: 'Por aquí hay una postal escondida. Búscala: paga bien.', c_derrape: 'Ese círculo morado es un desafío de derrape. Tienes un minuto para lucirte.', c_tokio: 'Llegaste a Tokio. De noche es todavía más linda.',
    c_atorado: '¿Atorado? Vuelve a la calle.',
    c_gas: 'Te queda poca gasolina. Te llevo a la gasolinera más cercana.', c_seco: 'Te quedaste sin gasolina. Llama a la grúa, o sigue despacito.', c_taller: 'En los talleres también puedes pintar y mejorar tu carro.', c_camara: 'Prueba la cámara de adentro. Cambia de vista con la tecla.',
    // GPS
    g_der: 'Dobla a la derecha.', g_izq: 'Dobla a la izquierda.', g_der2: 'En doscientos metros, dobla a la derecha.', g_izq2: 'En doscientos metros, dobla a la izquierda.', g_lder: 'Mantente a la derecha.', g_lizq: 'Mantente a la izquierda.', g_recto: 'Sigue derecho.', g_vuelta: 'Da la vuelta cuando puedas.',
    g_ron1: 'En la rotonda, toma la primera salida.', g_ron2: 'En la rotonda, toma la segunda salida.', g_ron3: 'En la rotonda, toma la tercera salida.', g_ron4: 'En la rotonda, toma la cuarta salida.', g_ron5: 'En la rotonda, toma la quinta salida.', g_ron6: 'En la rotonda, toma la sexta salida.', g_ron7: 'En la rotonda, toma la séptima salida.',
    g_llega: 'Llegaste a tu destino.', g_recalc: 'Recalculando la ruta.', g_lento: 'Tráfico lento más adelante.', g_curva: 'Cuidado, curva cerrada.',
    tres: 'Tres', dos: 'Dos', uno: 'Uno', ya: '¡Ya!' };
  // voz de cada personaje: mezcla de voces del modelo, velocidad y tono
  TM.ELENCO = { Lola: [{ ef_dora: 1 }, 1.06, 1],
    'Lucía': [{ ef_dora: .6, af_heart: .4 }, 1.04, 1.05], Kenji: [{ em_alex: .55, am_puck: .45 }, 1, 1.02], Amara: [{ pf_dora: .6, ef_dora: .4 }, 1, .97], Olga: [{ ef_dora: .5, af_bella: .5 }, .96, .94],
    Bruno: [{ em_alex: 1 }, 1.14, 1], Renata: [{ ff_siwis: .55, ef_dora: .45 }, 1.12, 1], 'Iván': [{ im_nicola: .7, em_alex: .3 }, 1.12, .97], Carla: [{ if_sara: 1 }, 1.12, 1.03],
    'Doña Rosa': [{ ef_dora: .7, if_sara: .3 }, .9, .88], 'Don Aldo': [{ em_santa: 1 }, .9, .92], Mercedes: [{ pf_dora: 1 }, .9, .92], Giulia: [{ if_sara: 1 }, .9, .92],
    Nico: [{ am_puck: .45, em_alex: .55 }, 1.08, 1.08], Zoe: [{ af_heart: .45, ef_dora: .55 }, 1.08, 1.1], Mateo: [{ em_alex: .6, im_nicola: .4 }, 1.08, 1.03], Aiko: [{ af_bella: .45, ef_dora: .55 }, 1.06, 1.12],
    Teo: [{ pm_alex: .6, em_alex: .4 }, .98, 1], Paloma: [{ ff_siwis: .8, ef_dora: .2 }, 1, 1], Enzo: [{ im_nicola: 1 }, 1, .95], Maya: [{ af_heart: .35, pf_dora: .65 }, 1, 1.02] };
})();
