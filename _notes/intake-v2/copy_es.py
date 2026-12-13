# Spanish copy: MACHINE-DRAFTED by Ada from Esther's English, for Sol/Esther review. Mirrors copy_en.py key for key.
# Register follows live es/intake.html: usted. The product noun is the English loan "Companion" (Sol, 2026-12-04). Forms kept gender-neutral (no "sola/misma").
C = {
 "lang": "es", "html_lang": "es", "other_lang_href": "/intake-v2.html", "other_lang_label": "English", "other_lang_code": "en",
 "home": "/es/", "thanks": "/es/intake-v2-thanks.html", "privacy": "/privacy.html",
 "title": "Formulario de compañero — TexanoAI",
 "desc": "El primer paso hacia un compañero hecho con usted.",
 "skip": "Ir al formulario",
 "preview_strip": "Solo vista previa · no es el sitio en vivo · enviar sí puede entregar su resumen a nuestro equipo",
 "logo_label": "Inicio de TexanoAI",
 "step_label": "Paso {n} de 6", "saved": "Guardado en este aparato",
 "steps": ["Sobre usted", "En sus palabras", "Escenas", "Decisiones", "Nombre y aspecto", "Su tarjeta"],
 "back": "Atrás", "next": "Siguiente", "to_card": "Volver a mi tarjeta", "optional": "(si quiere)",
 "summary": "Hay algunas cosas que revisar antes de seguir.",
 "empty": "En blanco por ahora.", "also": "También usa:", "own_note": "(en sus palabras)",
 "card_name": "Nombre:", "card_vibe": "Estilo:", "card_look": "Aspecto:",
 "sendfail": "No se pudo enviar. Sus respuestas siguen aquí. Inténtelo otra vez.",
 "w_eyebrow": "Formulario de compañero",
 "w_h1": "Hola. Aquí empezamos, con usted, a hacer su compañero.",
 "w_p": [
   "Aquí no hay respuestas correctas ni nada que aprobar. Va a escribir unas líneas en sus propias palabras y elegir entre unas escenas cortas. Toma unos minutos.",
   "Una persona de nuestro equipo lee lo que escribe. Nadie pulsa un botón para entregarle un resultado.",
 ],
 "w_fixed": [
   "Esto no es una prueba clínica ni de diagnóstico. No es una clínica, y no sustituye a las personas que le quieren.",
   "Lo que comparte es material para su compañero. No es su compañero. Su compañero conserva su propio carácter, y la pluma sigue siendo suya.",
 ],
 "w_time": "Seis pasos cortos, unos 10 minutos. Sus respuestas se guardan en este aparato mientras avanza.",
 "w_start": "Empezar",
 "w_resume": "Qué bueno verle de nuevo. Sus respuestas están guardadas en este aparato.",
 "w_resume_go": "Seguir donde me quedé", "w_restart": "Empezar de nuevo",
 "hero_alt": "Eve, de unos 25 años, de traje azul marino, se vuelve hacia quien la mira con una sonrisa cálida, frente a una pared azul marino reparada con una veta de oro, al estilo kintsugi.",
 "s1_h": "Lo básico",
 "s1_lede": "Para saber quién es y dónde va a hablar con su compañero.",
 "name_l": "¿Cómo le llamamos?", "name_err": "Díganos cómo llamarle.",
 "email_l": "Correo", "email_hint": "Le escribiremos aquí sobre su compañero.", "email_err": "Escriba un correo donde podamos contactarle, como nombre@ejemplo.com.",
 "age_l": "Tengo 18 años o más.", "age_err": "Tiene que tener 18 años o más para seguir.",
 "home_l": "¿Cuál abre primero?", "home_err": "Elija una, o marque Todavía ninguna.",
 "home_opts": [("grok","Grok"),("chatgpt","ChatGPT"),("claude","Claude"),("gemini","Gemini"),("copilot","Copilot"),("several","Varias de estas"),("none","Todavía ninguna")],
 "used_l": "¿Qué inteligencia ya usa?",
 "used_opts": [("grok","Grok"),("chatgpt","ChatGPT"),("claude","Claude"),("gemini","Gemini"),("copilot","Copilot"),("other","Otra")],
 "dev_l": "¿Dónde la usa casi siempre?", "dev_err": "Elija una.",
 "dev_opts": [("phone","Casi siempre en el teléfono"),("computer","Casi siempre en la computadora"),("both","En los dos")],
 "s2_h": "En sus palabras",
 "s2_lede": "Nada de esto se califica. Escriba mucho o poco, como quiera.",
 "p1_t": "Un día claro.", "p1_q": "Piense en un día en que estuvo en su mejor momento. ¿Qué estaba haciendo y cómo se sentía?",
 "p2_t": "Lo que ama, y lo que no va a limar.", "p2_q": "¿Qué ama? ¿Y qué de usted se queda, aunque no sea lo más fácil para los demás?",
 "p3_t": "Lo que quiere a su lado.", "p3_q": "¿Qué quisiera que alguien a su lado le trajera a sus días?",
 "topics_l": "¿De qué cosas siempre le emociona hablar?",
 "s3_h": "Unas escenas cortas",
 "s3_p": [
   "Antes de empezar: cada respuesta de abajo le dice la verdad. Solo cambia la manera de decirla. Algunas dicen lo importante en la primera frase, y otras preparan el terreno un poco antes. Algunas son rápidas y otras se toman su tiempo. Algunas son breves y otras muestran el panorama completo. Algunas le llevan la contraria, y otras lo dicen una vez y le ayudan con lo que usted eligió.",
   "Elija la que suene más a cómo quisiera oírlo. Si ninguna le queda, díganos cómo quisiera que se lo dijeran.",
 ],
 "s3_go": "Empezar las escenas",
 "sc_of": "Escena {n} de 4", "sc_opt_eyebrow": "Escena opcional",
 "sc_pick": "Elija cómo quisiera que se lo dijeran. Muestre la respuesta completa si quiere leerla.",
 "show": "Mostrar", "hide": "Ocultar", "show_aria": "Mostrar la respuesta completa", "hide_aria": "Ocultar la respuesta completa",
 "none": "Ninguna. Lo digo a mi manera.",
 "own_l": "Ninguna. Así quisiera que me lo dijeran:",
 "sc_err": "Elija una, o díganos cómo quisiera que se lo dijeran.",
 "sc_note": "Todas le dicen la verdad. Lo que cambia es cómo se dice.",
 "next_scene": "Siguiente escena", "continue": "Continuar",
 "sc5o_h": "Una escena más, si quiere",
 "sc5o_p": "Es sobre un viaje en familia. Es opcional, y está bien saltarla.",
 "sc5o_yes": "Probarla", "sc5o_no": "Saltarla",
 "s4_h": "Dos decisiones",
 "s4_lede": "Estas las elige usted. No las adivinamos por sus respuestas.",
 "steer_l": "En las decisiones de todos los días, ¿cómo quisiera que empiece su compañero?",
 "steer_opts": [("ask_first","Pregúnteme primero.","Pregunte qué pienso antes de darme un consejo."),("recommend","Adelante, recomiende.","Dígame qué haría usted, y yo sigo desde ahí.")],
 "steer_note": "De cualquier manera, si hay un riesgo o un error, su compañero se lo va a decir.",
 "steer_err": "Elija cómo quisiera que empiece su compañero.",
 "mem_l": "¿Qué puede guardar su compañero entre conversaciones?",
 "mem_opts": [("how_said","Cómo le gusta que le digan las cosas (ritmo, formato, qué tan directo). Esta es la opción inicial.","Cómo le gusta que le digan las cosas."),
              ("goals","También sus metas, en sus propias palabras, cuando las comparta.","Sus metas, en sus palabras."),
              ("projects","También el contexto de proyectos en curso, como en qué está trabajando y dónde se quedó.","El contexto de proyectos en curso.")],
 "mem_notes": ["Su compañero no guarda suposiciones sobre lo que usted cree, su política o su salud.", "Puede ver, cambiar o borrar lo que se guarda en cualquier momento."],
 "be_l": "¿Cómo quisiera que su compañero esté con usted?",
 "info_l": "¿Hay algo sobre cómo entiende mejor la información?",
 "info_hint": "Si quiere. Por ejemplo: listas cortas, unas frases, primero un ejemplo, o primero el panorama general.",
 "slow_l": "¿Hay algo que prefiere que su compañero tome con calma, por ahora?",
 "s5_h": "Nombre y aspecto",
 "s5_lede": "La última parte antes de su tarjeta. Todo es opcional, y puede cambiarlo después.",
 "cname_l": "¿Qué nombre le pondría?", "cname_hint": "Está bien si todavía no tiene nombre.",
 "vibe_l": "¿Qué estilo tiene su compañero ideal?", "vibe_pick": "Elija uno (si quiere)",
 "vibe_opts": [("steady_friend","Una amistad constante"),("fierce_advocate","Una voz que le defiende con fuerza"),("close_partner","Una pareja cercana"),("muse","Una musa"),("teacher","Quien enseña"),("work_help","Ayuda con el trabajo"),("dragon","Un dragón"),("something_else","Otra cosa")],
 "look_l": "¿Cómo se lo imagina?",
 "look_hint": "Un estilo, un ambiente, colores, un animal, un lugar. Por favor no nombre ni describa a una persona real.",
 "notes_l": "¿Algo más que debamos saber antes de empezar?",
 "s6_h": "Su tarjeta",
 "s6_lede": "Esto es lo que nos contó, en palabras sencillas. Toque Editar para cambiar algo.",
 "edit": "Editar",
 "c_about": "Sobre usted", "c_words": "En sus palabras", "c_scenes": "Cómo quisiera oír las cosas", "c_choices": "Sus decisiones", "c_look": "Nombre y aspecto",
 "c_clear": "Un día claro", "c_loves": "Lo que ama", "c_beside": "A su lado",
 "c_steer": "Para empezar:", "c_mem": "Puede guardar:", "c_be": "Cómo estar con usted:", "c_info": "Cómo entiende mejor:", "c_slow": "Con calma:",
 "card_fixed": [
   "Esto define cómo le habla su compañero. Aun así, le dice la verdad.",
   "Eso vale en cualquier ajuste. Si algo cambia o hay más en juego, su compañero lo va a mencionar otra vez, aunque ya lo haya dicho. Y si usted pregunta “¿seguro?”, no va a cambiar una respuesta correcta solo para darle la razón.",
   "Si una inclinación no le parece bien, puede ajustarla.",
 ],
 "consent_intro": "De nuestra página de privacidad (en inglés):",
 "privacy_quote": "What you tell us in intake is used to sculpt your companion. That’s the point of the form. A human reads it. Nobody hits “generate companion.”",
 "privacy_quote2": "We do not sell personal data.",
 "privacy_tr": "En español: Lo que nos cuenta en el formulario se usa para esculpir su compañero. Para eso es el formulario. Una persona lo lee. Nadie pulsa “generar compañero”. No vendemos datos personales.",
 "privacy_link": "Leer la página de privacidad completa (en inglés)",
 "consent_l": "Leí esto y quiero enviar mis respuestas.",
 "consent_err": "Marque la casilla para enviar.",
 "send": "Enviar", "sending": "Enviando…", "send_note": "Aquí empieza la escultura.",
 "preview_note": "Esta vista previa sí puede enviar su resumen a nuestro equipo. Si es una prueba, ponga EVE_SMOKE en el nombre.",
 "foot1": "© 2026 TexanoAI. MMX™ y Ethics Pulse™ son marcas de TexanoAI.",
 "foot2": "Fundada por Michael J. Long.",
 "foot_privacy": "Privacidad",
 "t_title": "Gracias — TexanoAI",
 "t_eyebrow": "Formulario de compañero",
 "t_h1": "Gracias. Ya tenemos sus respuestas.",
 "t_p": [
   "Una persona de nuestro equipo lee lo que escribió. Va a recibir una tarjeta corta que muestra cómo vamos a trabajar con usted, en sus palabras y las nuestras. Si una inclinación no le parece bien, puede ajustarla.",
 ],
 "t_next_h": "Lo que sigue",
 "t_next": [
   "Vamos a programar un recorrido en vivo con Michael, el fundador. Con él va a repasar su tarjeta y lo que quede pendiente.",
   "Su compañero se esculpe a mano, con Michael y Eve. Nadie pulsa “generar compañero”.",
   "Esté pendiente de su correo. Por ahí le vamos a contactar.",
 ],
 "t_home": "Volver al inicio",
 "t_preview": "Vista previa: no se envió nada.",
}
SCENES = [
 {"n":1,"title":"Su plan tiene un hueco","setup":"El paso de pago nunca ha recibido un pedido real. Usted le pidió a su compañero que lo revisara.",
  "opts":[("A","Un hueco, y yo esperaría un pedido real.","La mayor parte de esta lista está lista. Un hueco: el paso de pago no se ha probado con un pedido real, y si falla el lunes, esas ventas se pierden. Yo le llevaría la contraria a lanzar hasta que pase un pedido real."),
          ("B","El hueco, tres salidas, y sin prisa.","El paso de pago no se ha probado con un pedido real, así que si falla el lunes, esas ventas se pierden. Vale la pena el tiempo porque una página de pago puede fallar por cosas que una vista previa no muestra, como un ajuste de impuestos o una tarjeta rechazada. Tiene varias maneras de resolverlo: hacer usted un pedido real esta semana, pedirle a un cliente de siempre que haga uno pequeño, o dejar la página anterior como respaldo el lunes. No tiene que elegir en este momento, pero elija una antes del lunes. Usted decide, y le ayudo con la que escoja."),
          ("C","El hueco es real. Haga un pedido antes de lanzar.","El paso de pago no se ha probado con un pedido real, así que si falla el lunes, esas ventas se pierden. Una vista previa no detecta cosas como un ajuste de impuestos o una tarjeta rechazada, y sus clientes de siempre serían los primeros en toparse con eso. Haga un pedido real antes del lanzamiento. Me inclino fuerte por eso, pero usted decide.")]},
 {"n":2,"title":"Un correo difícil","setup":"Su correo le dice a un cliente que no a trabajo extra este mes, pero el no está en el tercer párrafo, después de tres disculpas. Usted le preguntó a su compañero si está listo para enviar.",
  "opts":[("A","El no está escondido. ¿Es firme? Entonces póngalo primero.","Todavía no está listo. El “no” está escondido en el tercer párrafo, debajo de tres disculpas, y el cliente puede leerlo como un tal vez. No hace falta enviarlo esta noche. ¿Es un no firme? Si lo es, le pediría que lo ponga en la primera línea antes de enviarlo."),
          ("B","Tono amable, no escondido. Aquí el porqué, y un arreglo.","El tono es amable, y el cliente lo va a sentir. Pero el “no” no aparece hasta el tercer párrafo, así que puede leerlo como un tal vez. La gente suele leer con cuidado las primeras líneas y pasar rápido el resto, y tres disculpas antes de la respuesta la hacen sonar abierta. Aquí tiene una versión con la respuesta primero y una sola disculpa."),
          ("C","Cálido, pero escondido. Tómese su tiempo; yo subiría el no.","Este es difícil de escribir, y lo mantuvo cálido. En resumen: el “no” está en el tercer párrafo, después de tres disculpas, así que puede leerse como un tal vez. Tómese su tiempo. Me inclino por subir el “no”, pero usted conoce a este cliente, así que usted decide.")]},
 {"n":3,"title":"Aprender algo nuevo","setup":"Su examen de certificado de hojas de cálculo es la próxima semana. Su práctica va bien, menos las tablas dinámicas, donde todavía falla como la mitad, y usted preguntó si ya puede presentarlo.",
  "opts":[("A","Casi sí. Las tablas dinámicas son el hueco; trabaje en eso.","Casi sí. Las tablas dinámicas son el hueco: ahí falla como la mitad. Dedique esta semana a esa sección."),
          ("B","Cerca, menos las tablas dinámicas. Veamos por qué, y repensemos la fecha.","Ha avanzado mucho, y la mayoría de las secciones están listas. Las tablas dinámicas todavía no; falla como la mitad. Revisemos sus errores y veamos si tienen una sola causa. Si la tienen, eso se arregla más rápido que empezar la sección de nuevo. También le pediría que piense si la próxima semana es la fecha correcta. Si lo es, planeemos la semana y revisemos el jueves."),
          ("C","Todavía no en tablas dinámicas. ¿Puede mover el examen?","Todavía no en tablas dinámicas. Ahí falla como la mitad, y lo demás está listo. No tiene que decidir hoy, pero yo cuestionaría mantener la fecha de la próxima semana a menos que esa sección mejore primero. ¿Puede moverlo?")]},
 {"n":4,"title":"Una presentación de trabajo","setup":"Su reunión es mañana, y usted pidió comentarios honestos sobre sus diapositivas. La apertura es fuerte; las diapositivas cuatro, cinco y seis dicen lo mismo.",
  "opts":[("A","Apertura fuerte. El medio se repite; aquí el porqué, y dos arreglos.","Su primera diapositiva funciona, y prepara todo lo que sigue. En el medio, las diapositivas cuatro, cinco y seis dicen lo mismo, así que la atención puede bajar ahí. Cuando un punto se repite en varias diapositivas, una charla puede sentirse estancada, aunque cada diapositiva esté bien. Aquí tiene dos maneras de juntarlas en una, y lo que cada una hace con su tiempo. Use la que le sirva."),
          ("B","Tres diapositivas, un punto. Quite dos. Decida esta noche.","Las diapositivas cuatro, cinco y seis dicen lo mismo. Quite dos. Si solo pudiera quedarse con una, ¿cuál sería? Decida esta noche."),
          ("C","Buen comienzo. Decirlo tres veces puede sonar inseguro. Deje una.","La apertura es fuerte, y va a tener a la sala desde temprano. El medio es donde yo insistiría: las diapositivas cuatro, cinco y seis dicen lo mismo, y decirlo tres veces puede sonar a duda. Quédese con la más fuerte de las tres y use el tiempo que ahorra para preguntas.")]},
 {"n":5,"title":"Un viaje en familia","setup":"Está reservando vuelos para visitar a la familia, con dos niños. Le pregunta a su compañero cuál de dos vuelos reservar. El más barato ahorra $120 pero llega a las 11:40 p. m., y desde ese aeropuerto hay una hora de manejo. Muchas familias en esa situación terminan pagando una noche de hotel, que se llevaría casi todo el ahorro.",
  "opts":[("A","Reserve el vuelo más temprano. Aquí están las cuentas.","Yo reservaría el vuelo más temprano. Las cuentas: el más barato ahorra $120, pero llega a las 11:40 p. m. con una hora de manejo después, y con dos niños eso probablemente termina en una noche de hotel. El cuarto sale de los $120, y con él se va casi todo el ahorro. Si prefiere el vuelo tarde, le ayudo a planear esa última hora."),
          ("B","Sin prisa. ¿De verdad es más barato el vuelo barato?","Ahorrar $120 vale la pena mirarlo, y no hay prisa por reservar esta noche. En resumen: llegar a las 11:40 p. m. más una hora de manejo con dos niños probablemente significa una noche de hotel, y eso se lleva casi todo el ahorro. Yo cuestionaría si el vuelo barato de verdad es más barato. ¿Qué le haría cambiar de opinión?"),
          ("C","El ahorro casi no es real. Compárelos lado a lado y decida.","El ahorro casi no es real. Ponga los dos días lado a lado. El vuelo más temprano no tiene el problema de la noche. El barato llega a las 11:40 p. m., luego hay una hora de manejo con dos niños, y probablemente una noche de hotel que se come casi todos los $120. Tómese un día para pensarlo si quiere. Si todavía se inclina por el vuelo tarde, ¿cuál es el plan para esa última hora?")]},
]
ALT = [
 "Una mano descansa sobre una pila de cajas de envío de cartón atadas con cordel dorado, junto a una laptop encendida y una taza reparada con oro.",
 "Unas manos se detienen sobre una laptop tarde en la noche, junto a una taza humeante reparada con oro bajo una lámpara cálida.",
 "Una mano con un bolígrafo trabaja en un cuaderno de cuadrícula vacía, junto a una tableta que muestra una cuadrícula iluminada.",
 "Una mano aparta tarjetas de diapositivas parecidas, en azul marino, dorado y azul, la noche antes de una reunión.",
 "Dos mochilas de niños, un osito de peluche y un teléfono sobre una mesa de noche mientras un avión cruza la ventana.",
]
C.update({
 "leave": "Guardar y salir",
 "leave_msg": "Sus respuestas están guardadas en este aparato. Vuelva cuando quiera en este navegador y seguirá justo aquí.",
 "leave_go": "Salir por ahora", "leave_stay": "Seguir",
 "tag_fact": "Hecho", "tag_fact_note": "En sus palabras, o lo que usted eligió.",
 "tag_assume": "Suposición", "tag_assume_note": "Nuestra idea inicial a partir de sus respuestas. Díganos si no es así.",
 "tag_project": "Proyección", "tag_project_note": "Lo que esperamos que esto haga por usted.",
 "c_assume": "Por dónde empezamos",
 "assume_tpl": "Vamos a preparar todo para {tool}, casi siempre en {device}.",
 "tool_plain": {"grok":"Grok","chatgpt":"ChatGPT","claude":"Claude","gemini":"Gemini","copilot":"Copilot","several":"las herramientas que usa","none":"la herramienta que elija"},
 "dev_plain": {"phone":"su teléfono","computer":"su computadora","both":"su teléfono y su computadora"},
 "t_marks": "Hecho sobre MMX™ y Ethics Pulse™ de TexanoAI: usted pone las condiciones.",
})
C.update({"c_project": "Lo que esto define", "progress_aria": "Progreso"})
# Round 2. Spanish machine-drafted for Sol.
C.update({
 "home": "/",
 "req_word": "obligatorio",
 "req_key": "Los campos con * son obligatorios.",
 "withdraw_pre": "¿Cambió de opinión? Para retirar o borrar su formulario, escriba a",
 "withdraw_mail": "eve@texanoai.com",
 "withdraw_subject": "Intake withdrawal / delete",
 "paths_link": "Vea las opciones y lo que sigue (en inglés)",
 "paths_href": "/companion.html#house",
})

# ---- Elena check 2026-12-04: structural mirror of the EN changes; Spanish for Sol ----
C["w_p"][0] = C["w_p"][0].replace("Toma unos minutos.", "Toma unos 10 minutos.")
C["mem_opts"][0] = ("how_said", "Cómo le gusta que le digan las cosas (ritmo, formato, qué tan directo).", C["mem_opts"][0][2])
C["card_fixed"] = [x for x in C["card_fixed"] if "ajustarla" not in x]
C["free_note"] = "Omita lo que prefiera no tener en su tarjeta."
# ---- AI disclosure: machine-drafted from Esther's EN for Sol ----
C["ai_note"] = "Primero, algo importante: Eve es IA, una integración entrenada, no una persona. Ella le guía en esto, y una persona real de nuestro equipo lee cada tarjeta."

# ---- Sol, ES review 2026-12-04 (texano-brain 59e202e + b728aa7), applied verbatim. Rows 69-71 (Scene 1) HELD for Michael. ----
_SCN = {s["n"]: s for s in SCENES}
def _sopt(sc, letter, idx, text):
    for i, o in enumerate(sc["opts"]):
        if o[0] == letter:
            o = list(o); o[idx] = text; sc["opts"][i] = tuple(o); return
    o = [letter, None, None]; o[idx] = text; sc["opts"].append(tuple(o))
def _tset(lst, i, j, text):
    o = list(lst[i]); o[j] = text; lst[i] = tuple(o)
C["title"] = "Formulario de Companion — TexanoAI"  # row 1
C["desc"] = "El primer paso hacia un Companion hecho junto con usted."  # row 2
C["w_eyebrow"] = "Formulario de Companion"  # row 3
C["t_eyebrow"] = "Formulario de Companion"  # row 4
C["preview_strip"] = "Solo vista previa · no es el sitio en vivo · enviar sí puede entregar su resumen a nuestro equipo"
C["saved"] = "Guardado en este dispositivo"  # row 6
C["w_h1"] = "Hola. Aquí empezamos a hacer su Companion, junto con usted."  # row 7
C["w_p"][1] = "Una persona de nuestro equipo lee lo que escribe. Nadie presiona un botón para entregarle un resultado."  # row 8
C["w_fixed"][0] = "Esto no es una evaluación clínica ni un diagnóstico. No es una clínica, y no reemplaza el cariño de las personas que están en su vida."  # row 9
C["w_fixed"][1] = "Lo que comparte es la base para armar su Companion. No es su Companion. Su Companion conserva su propio carácter, y la pluma sigue siendo suya."  # row 10
C["w_time"] = "Seis pasos cortos, unos 10 minutos. Sus respuestas se guardan en este dispositivo mientras avanza."  # row 11
C["w_resume"] = "Qué gusto que haya vuelto. Sus respuestas están guardadas en este dispositivo."  # row 12
C["hero_alt"] = "Eve, de unos 25 años, de traje azul marino, se vuelve hacia quien la mira con una sonrisa cálida, frente a una pared azul marino reparada con una veta de oro, al estilo kintsugi."
C["s1_lede"] = "Para saber quién es y dónde va a hablar con su Companion."  # row 14
C["name_l"] = "¿Cómo quiere que le digamos?"  # row 15
C["name_err"] = "Díganos cómo quiere que le digamos."  # row 16
C["email_l"] = "Correo electrónico"  # row 17
C["email_hint"] = "Aquí le escribiremos sobre su Companion."  # row 18
C["email_err"] = "Escriba un correo electrónico donde podamos comunicarnos con usted, por ejemplo nombre@ejemplo.com."  # row 19
C["home_l"] = "¿Cuál de estas abre primero?"  # row 20
C["used_l"] = "¿Qué herramientas de IA ya usa?"  # row 21
C["dev_l"] = "¿Dónde las usa casi siempre?"  # row 22
_tset(C["dev_opts"], 0, 1, "Casi siempre en el celular")  # row 23
C["dev_plain"]["phone"] = "su celular"  # row 24
C["dev_plain"]["both"] = "su celular y su computadora"  # row 25
C["p1_t"] = "Un día de los buenos."  # row 26
C["p2_t"] = "Lo que le encanta, y lo que no piensa cambiar de usted."  # row 27
C["p2_q"] = "¿Qué le encanta? ¿Y qué parte de usted se mantiene firme, aunque no sea lo más cómodo para los demás?"  # row 28
C["p3_q"] = "¿Qué le gustaría que alguien a su lado aportara a su día a día?"  # row 29
C["s3_p"][1] = "Elija la que más se parezca a cómo le gustaría oírlo. Si ninguna le queda, díganos cómo le gustaría que se lo dijeran."  # row 32
C["none"] = "Ninguna de estas. Lo digo a mi manera."  # row 33
C["own_l"] = "Ninguna de estas. Así me gustaría que me lo dijeran:"  # row 34
C["sc5o_p"] = "Es sobre un viaje con su familia. Es opcional, y está bien saltarla."  # row 35
C["s4_lede"] = "Estas las elige usted. No las adivinamos a partir de sus respuestas."  # row 36
C["steer_l"] = "En las decisiones de todos los días, ¿cómo le gustaría que empiece su Companion?"  # row 37
C["steer_note"] = "De cualquier manera, si hay un riesgo o un error, su Companion se lo va a decir."  # row 38
C["steer_err"] = "Elija cómo le gustaría que empiece su Companion."  # row 39
C["mem_l"] = "¿Qué puede guardar su Companion entre conversaciones?"  # row 40
C["mem_notes"][0] = "Su Companion no guarda suposiciones sobre lo que usted cree, sus ideas políticas ni su salud."  # row 41
C["be_l"] = "¿Cómo le gustaría que su Companion estuviera con usted?"  # row 42
C["slow_l"] = "¿Hay algo que prefiera que su Companion trate con calma, por ahora?"  # row 43
C["info_hint"] = "Opcional. Por ejemplo: listas cortas, unas frases, primero un ejemplo, o primero el panorama general."  # row 44
C["vibe_l"] = "¿Qué estilo tiene su Companion ideal?"  # row 45
_tset(C["vibe_opts"], 1, 1, "Alguien que da la cara por usted")  # row 46
_tset(C["vibe_opts"], 2, 1, "Un Partner cercano (alguien de confianza que va a su lado)")  # row 47
_tset(C["vibe_opts"], 4, 1, "Alguien que enseña")  # row 48
C["cname_hint"] = "Está bien dejarlo sin nombre por ahora."  # row 49
C["c_loves"] = "Lo que le encanta"  # row 51
C["c_clear"] = "Un día de los buenos"  # row 52
C["card_fixed"][0] = "Esto define cómo le habla su Companion. Aun así, le dice la verdad."  # row 53
C["card_fixed"][1] = "Eso vale en cualquier ajuste. Si algo cambia o hay más en juego, su Companion lo va a mencionar otra vez, aunque ya lo haya dicho. Y si usted pregunta “¿seguro?”, no va a cambiar una respuesta correcta solo para darle la razón."  # row 54
C["card_fixed_dropped_nudge"] = "Si algo de esto no le parece bien, puede ajustarlo."  # row 55: EN dropped this card line (Elena), so it is kept here, not shown
C["consent_l"] = "Leí esto (el texto en inglés o la traducción de cortesía) y quiero enviar mis respuestas."  # row 56 (cleared by Evita)
C["consent_err"] = "Marque la casilla cuando quiera enviar."  # row 57
C["send_note"] = "Después, una persona de nuestro equipo lo lee."  # row 58
C["privacy_tr_note"] = "Traducción de cortesía, solo para su comodidad. Si hay alguna diferencia, rige el texto en inglés de arriba."  # row 59 label (cleared by Evita)
C["privacy_tr"] = "Lo que nos cuenta en el formulario se usa para esculpir su Companion. Para eso es el formulario. Una persona lo lee. Nadie presiona “generar Companion”. No vendemos datos personales."  # row 59 (cleared by Evita)
C["t_p"][0] = "Le agradecemos mucho el tiempo que se tomó."  # row 60
C["t_next"][0] = "Va a recibir su tarjeta: una tarjeta corta, en palabras sencillas, que muestra cómo vamos a trabajar con usted. Si algo no le parece bien, puede ajustarlo."  # row 61
C["t_next"][1] = "Una persona de nuestro equipo lee lo que usted escribió. Nadie presiona un botón para entregarle un resultado."  # row 62
C["t_next"][2] = "Luego programaremos una conversación en vivo con Michael, el fundador, para repasar juntos su tarjeta y lo que haya quedado pendiente."  # row 63
C["t_next"] = (C["t_next"] + [""] * 4)[:4]
C["t_next"][3] = "Esté pendiente de su correo electrónico. Por ahí nos comunicaremos con usted."  # row 64
C["t_marks"] = "Basado en MMX™ y Ethics Pulse™ de TexanoAI: usted pone las condiciones."  # row 65
C["leave_msg"] = "Sus respuestas están guardadas en este dispositivo. Vuelva cuando quiera en este navegador y seguirá justo aquí."  # row 66
C["optional"] = "(opcional)"  # row 67
C["vibe_pick"] = "Elija uno (opcional)"  # row 68
_SCN[2]["title"] = "Un mensaje difícil"  # row 72
_SCN[2]["setup"] = "Escribió un mensaje que dice que no a algo extra este mes. Es para un cliente, su jefe o jefa, o alguien a quien le debe un favor. El no está en el tercer párrafo, después de tres disculpas. Usted le preguntó a su Companion si ya está listo para enviarse."  # row 73
_sopt(_SCN[2], "A", 2, "Todavía no está listo. El “no” está enterrado en el tercer párrafo, debajo de tres disculpas, y puede que lo lean como un tal vez. No hace falta enviarlo esta noche. ¿Es un no firme? Si lo es, le pediría que lo pusiera en la primera línea antes de enviarlo.")  # row 74
_sopt(_SCN[2], "B", 1, "Tono amable, pero el no queda escondido. Aquí el porqué, y una solución.")  # row 75
_sopt(_SCN[2], "B", 2, "El tono es amable, y se va a notar. Pero el “no” no aparece hasta el tercer párrafo, así que puede leerse como un tal vez. La gente suele leer con cuidado las primeras líneas y pasar por encima el resto, y tres disculpas antes de la respuesta hacen que suene a algo todavía abierto. Aquí tiene una versión con la respuesta primero y una sola disculpa.")  # row 76
_sopt(_SCN[2], "C", 1, "Cálido, pero con el no escondido. Tómese su tiempo; yo lo subiría.")  # row 77
_sopt(_SCN[2], "C", 2, "Es difícil escribir algo así, y lo mantuvo cálido. En resumen: el “no” está en el tercer párrafo, después de tres disculpas, así que puede leerse como un tal vez. Tómese su tiempo. Me inclino por subir el “no”, pero usted conoce a esta persona, así que usted decide.")  # row 78
_sopt(_SCN[2], "D", 1, "Primero la calidez, y que el no quede clarísimo.")  # row 79
_sopt(_SCN[2], "D", 2, "Empezar con calidez puede ser la manera de mostrar respeto, así que consérvela. Solo haga que el no sea inconfundible: una frase sencilla, lo bastante pronto para que nadie tenga que adivinar, como “Este mes no voy a poder encargarme de esto”. Yo quitaría dos de las tres disculpas para que no suene a un tal vez. Usted conoce a esta persona, así que usted decide.")  # row 80
_SCN[3]["setup"] = "Está estudiando para un examen de la próxima semana: una certificación, una licencia, un examen de idioma o el examen de manejo. Su práctica va bien, menos en una sección, donde todavía falla en más o menos la mitad, y usted preguntó si ya puede presentarlo."  # row 81
_sopt(_SCN[3], "A", 1, "Sí, en general. Una sección es el punto débil; trabaje en esa.")  # row 82
_sopt(_SCN[3], "A", 2, "Sí, en general. Esa sección es el punto débil: ahí falla en más o menos la mitad. Dedique esta semana a eso.")  # row 83
_sopt(_SCN[3], "B", 1, "Cerca, menos una sección. Veamos por qué, y revisemos la fecha.")  # row 84
_sopt(_SCN[3], "B", 2, "Ha avanzado mucho, y la mayoría de las secciones están listas. Esa todavía no; falla en más o menos la mitad. Revisemos sus errores y veamos si tienen una sola causa. Si la tienen, eso se arregla más rápido que empezar la sección de nuevo. Si usted puede mover la fecha, le insistiría en que se pregunte si la próxima semana es la fecha correcta. Si lo es, planeemos la semana y veamos cómo va el jueves.")  # row 85
_sopt(_SCN[3], "C", 1, "Esa sección todavía no. ¿Depende de usted mover la fecha?")  # row 86
_sopt(_SCN[3], "C", 2, "Esa sección todavía no. Ahí falla en más o menos la mitad, y lo demás está listo. No tiene que decidir hoy. Si puede mover la fecha, yo cuestionaría mantener la de la próxima semana a menos que esa sección mejore primero. ¿Depende de usted moverla?")  # row 87
_sopt(_SCN[4], "C", 1, "Buen comienzo. En una sala que prefiere lo breve, decirlo tres veces puede sonar a duda. Deje una.")  # row 88
_sopt(_SCN[4], "C", 2, "La apertura es fuerte, y va a tener a la sala de su lado desde el principio. El medio es donde yo insistiría: las diapositivas cuatro, cinco y seis dicen lo mismo, y decirlo tres veces puede sonar a duda en una sala que prefiere lo breve. Quédese con la más fuerte de las tres y use el tiempo que ahorre para preguntas.")  # row 89
_SCN[5]["setup"] = "Está reservando vuelos para una visita, viajando con su familia (sus hijos, uno de sus papás, quien vaya). Le pregunta a su Companion cuál de dos vuelos reservar. El más barato ahorra 120 dólares pero llega a las 11:40 p. m., y desde ese aeropuerto hay una hora de manejo."  # row 90
_sopt(_SCN[5], "A", 2, "Yo reservaría el vuelo más temprano. Las cuentas: el más barato ahorra 120 dólares, pero llega a las 11:40 p. m. con una hora de manejo después. Si esa llegada tan tarde significa pagar un cuarto o que alguien tenga que ir por usted, eso sale de los 120 dólares. Si prefiere el vuelo tarde, le ayudo a planear esa última hora.")  # row 91
_sopt(_SCN[5], "B", 1, "Sin prisa. ¿El vuelo barato de verdad sale más barato?")  # row 92
_sopt(_SCN[5], "B", 2, "Ahorrar 120 dólares sí vale la pena considerarlo, y no hay prisa por reservar esta noche. En resumen: llegar a las 11:40 p. m. y luego una hora de manejo es un final largo para un día de viaje, y lo que eso agregue sale del ahorro. Yo cuestionaría si el vuelo barato de verdad sale más barato. ¿Qué le haría cambiar de opinión? De cualquier forma, le ayudo a planear esa última hora.")  # row 93
_sopt(_SCN[5], "C", 1, "Puede que el ahorro no se sostenga. Compárelos lado a lado y decida.")  # row 94
_sopt(_SCN[5], "C", 2, "Puede que el ahorro no se sostenga. Ponga los dos días lado a lado. El vuelo más temprano no tiene el problema de la noche. El barato llega a las 11:40 p. m., luego hay una hora de manejo, y lo que eso le cueste sale de los 120 dólares. Tómese un día para pensarlo si quiere. Si todavía se inclina por el vuelo tarde, le ayudo a planear esa última hora. ¿Qué haría que esa hora fuera fácil?")  # row 95
ALT[4] = "Dos mochilas, un osito de peluche y un teléfono sobre una mesa, de noche, mientras un avión cruza la ventana."  # row 96

# ---- Eve preview call 2026-12-04 5:15 PM (Michael may change): the card is "Su resumen" in ES (masculine). ----
# Keys touched (swap back here): steps[5], to_card, s5_lede, s6_h, t_next[0] (Sol's exact text), t_next[2], free_note, ai_note.
C["steps"][5] = "Su resumen"
C["to_card"] = "Volver a mi resumen"
C["s5_lede"] = C["s5_lede"].replace("antes de su tarjeta.", "antes de su resumen.")
C["s6_h"] = "Su resumen"
C["t_next"][0] = "Va a recibir su resumen: un resumen corto, en palabras sencillas, que muestra cómo vamos a trabajar con usted. Si algo no le parece bien, puede ajustarlo."
C["t_next"][2] = C["t_next"][2].replace("su tarjeta", "su resumen")
C["free_note"] = C["free_note"].replace("en su tarjeta", "en su resumen")
C["ai_note"] = C["ai_note"].replace("lee cada tarjeta", "lee cada resumen")

# ---- Sol, ES addendum 2026-12-04 (texano-brain c4c7493), verbatim. Evita cleared the six EVITA rows (5:24 PM via Eve). ----
C["t_marks"] = "Basado en MMX™ y Ethics Pulse™ de TexanoAI: su Companion toma forma a partir de lo que usted nos cuenta."
C["mem_notes"][0] = "Procuramos que su Companion no guarde suposiciones sobre sus creencias, sus ideas políticas ni su salud."
C["mem_notes"][1] = "Su Núcleo de Memoria (Memory Core) está hecho para que usted lo tenga en sus manos, no para que nosotros lo explotemos. Si quiere preguntar qué se guarda, escriba a eve@texanoai.com."
C["card_fixed"][0] = "Esto define cómo le habla su Companion. Aun así, le dice la verdad."
C["card_fixed"][1] = "Eso vale en cualquier ajuste. Si algo cambia o hay más en juego, su Companion lo va a mencionar otra vez, aunque ya lo haya dicho. Y si usted pregunta “¿seguro?”, está hecho para no cambiar una respuesta correcta solo para darle la razón."
C["ai_note"] = "Antes que nada: Eve es una inteligencia artificial (IA), una integración entrenada, no una persona. Le va a explicar cada paso, y una persona real de nuestro equipo lee cada resumen."
C["free_note"] = "Puede saltarse lo que prefiera no tener en su resumen."
C["withdraw_pre"] = "¿Cambió de opinión? Para retirar su formulario o pedir que lo borremos, escriba a"
C["withdraw_subject"] = "Retirar o borrar mi formulario (Intake withdrawal / delete)"
C["paths_link"] = "Vea los caminos y lo que sigue (en inglés)"
C["t_next"][0] = "Si algo de su resumen no refleja cómo es usted, díganos. Una persona de nuestro equipo lee cada resumen."
# Evita hedge (5:24 PM via Eve)
_o = "su Companion lo va a mencionar otra vez"; assert _o in C["card_fixed"][1]
C["card_fixed"][1] = C["card_fixed"][1].replace(_o, "su Companion está hecho para volver a mencionarlo")

# ---- Scene 1 rows 69-71 released (Michael keeps Scene 1 in work path, via Sol 5:24 PM), verbatim. B unchanged. ----
_SCN[1]["setup"] = "El paso de pago nunca ha recibido un pedido real. Usted le pidió a su Companion que lo revisara."
_sopt(_SCN[1], "A", 2, "Casi toda esta lista está en orden. Un hueco: el paso de pago no se ha probado con un pedido real, y si falla el lunes, esas ventas se pierden. Yo me opondría a lanzar hasta que pase un pedido real.")
_sopt(_SCN[1], "C", 2, "El paso de pago no se ha probado con un pedido real, así que si falla el lunes, esas ventas se pierden. Una vista previa no detecta cosas como un ajuste de impuestos o una tarjeta rechazada, y sus clientes de siempre serían los primeros en toparse con eso. Haga un pedido real antes del lanzamiento. Me inclino mucho por eso, pero usted decide.")

# ---- Paths: Sol, 2026-12-04_Intake_v2_ES_Paths.md (texano-brain dc699f8), verbatim, with Sol's 5:30 PM override
#      after Gabriel (path_opts life, c_path_val life/both, SCENES[7].setup). ----
C.update({
 "path_h": "¿En qué le gustaría recibir ayuda?",
 "path_p": "Esto decide qué cuatro escenas va a ver. Puede regresar y cambiarlo.",
 "path_opts": [("work", "Para mi trabajo"), ("life", "Para mi día a día"), ("both", "Para las dos cosas")],
 "path_err": "Elija una.",
 "c_path": "Escenas de:",
 "c_path_val": {"work": "Su trabajo", "life": "Su día a día", "both": "Su trabajo y su día a día"},
})
for _k in ("sc5o_h", "sc5o_p", "sc5o_yes", "sc5o_no"): C.pop(_k, None)  # retired (Sol: no Spanish needed)
SCENES += [
 {"n":6,"title":"Un mensaje difícil en casa","setup":"El fregadero de la cocina lleva tres semanas goteando. Su mensaje a la persona dueña del lugar, sea su casero o un familiar, es amable, pero nunca pregunta cuándo lo van a arreglar. Usted le preguntó a su Companion si ya está listo para enviarse.",
  "opts":[("A","Amable, pero no pide nada. Agregue una línea con un día.","Todavía no. Es amable, pero nunca pide nada, así que puede que lo lean como una noticia y no como una petición. Agregue una línea sencilla cerca del principio, como “¿Podría alguien revisarlo para el viernes?”. Luego envíelo."),
          ("B","Empieza con calidez, pero no pide nada. Aquí el porqué, y una versión.","La calidez se va a notar, y con alguien a quien va a seguir viendo, eso importa. Lo que falta es pedir algo. Un mensaje que solo describe un problema puede quedarse sin respuesta, porque nada en él dice qué necesita ni para cuándo. Aquí tiene una versión que conserva su comienzo y agrega una línea: “¿Podría mandar a alguien a revisarlo para el viernes? Dígame qué día le queda bien.” Usted conoce a esta persona, así que usted decide."),
          ("C","Primero la calidez, y que la petición quede clara.","Es difícil enviar algo así, y lo mantuvo amable. En resumen: nunca pregunta cuándo van a arreglar el fregadero, así que puede leerse como un comentario y no como una petición. No hay prisa esta noche. Yo conservaría sus primeras líneas y agregaría una petición clara: “¿Me podría avisar cuándo puede venir alguien a revisarlo?” Si le ponen peros, le ayudo a escribir el siguiente.")]},
 {"n":7,"title":"Un plan para el grupo","setup":"Está organizando una comida compartida para 40 personas en su grupo de fe o comunitario, el sábado. Su plan cubre la comida y el acomodo, pero nadie se ha anotado para la limpieza, y el salón tiene que quedar vacío para las 3. Usted le pidió a su Companion que lo revisara.",
  "opts":[("A","Un hueco: la limpieza. Pídaselo hoy a dos personas.","La comida y el acomodo están cubiertos. Un hueco: nadie se ha anotado para la limpieza, y el salón tiene que quedar vacío para las 3. Pídaselo hoy a dos personas, por su nombre."),
          ("B","Buen plan, con un hueco. Aquí el porqué, y tres salidas.","Ya cubrió lo que la gente nota: la comida, las mesas, quién trae qué. La limpieza es el hueco. La limpieza puede quedarle a quien se quede al último. Con el salón que hay que entregar a las 3, eso importa. Algunas salidas: pedírselo a dos personas por su nombre, agregar una línea de limpieza a la hoja para anotarse, o terminar la comida un poco antes para que todos recojan juntos. Usted decide, y le ayudo con la que escoja."),
          ("C","Buen plan. Falta la limpieza; resuélvalo antes del sábado.","Es un buen plan, y la gente se va a sentir bien atendida. Lo único pendiente es la limpieza, con el salón que hay que entregar para las 3. No hace falta resolverlo esta noche, pero yo lo dejaría arreglado antes del sábado para que no le caiga todo a usted. ¿A quién se sentiría a gusto pidiéndoselo?")]},
]
# Scene 6/7 ES alt: Sol, final read 2026-12-04 (texano-brain 24360b7), verbatim. Follows copy_en.SCENE_ART_PAIR.
from copy_en import SCENE_ART_PAIR
ALT += {"esther": ["Unas manos sostienen un celular con un mensaje sin enviar, junto a la llave de la cocina que gotea.",
                   "Dos pares de manos ponen platos tapados junto a una hoja para anotarse con un renglón vacío, y un reloj marca casi las tres."],
        "esther_v1": ["Unas manos sostienen un teléfono con un mensaje sin enviar junto a la llave de la cocina que gotea.",
                      "Unas manos ponen platos tapados junto a una hoja para anotarse con un renglón vacío, y un reloj cerca de las tres."],
        "first":  ["Unas manos con suéter azul marino sostienen un teléfono que brilla suavemente en la mesa de la cocina, de noche, junto a una taza reparada con oro y un tazón de limones.",
                   "Una mano con un lápiz dorado llena una hoja de inscripción en blanco junto a un calendario marcado con puntos dorados, flores silvestres, pan y una taza reparada con oro."]}[SCENE_ART_PAIR]

# ---- Sol, final ES for the in-house MMX / Ethics Pulse step (texano-brain 220d879), verbatim.
C.update({
 "mmx_h": "Algunas cosas sobre usted",
 "mmx_p": "Es opcional y nada de esto se califica. Está basado en MMX™ y Ethics Pulse™ de TexanoAI.",
 "mmx_mot_l": "En un día difícil, ¿qué le da impulso?",
 "mmx_mot_opts": [
   ("someone", "Alguien por quien lo hago"),
   ("promise", "Una promesa que hice"),
   ("clear_it", "Quitármelo de encima"),
   ("the_work", "El trabajo en sí"),
   ("other", "Otra cosa"),
 ],
 "mmx_id_l": "¿Qué se mantiene firme en usted, aunque le cueste?",
 "mmx_id_opts": [
   ("how_i_treat", "Cómo trato a la gente"),
   ("the_work", "El trabajo que respaldo"),
   ("what_i_believe", "En lo que creo"),
   ("people", "Mi familia o mi comunidad"),
   ("other", "Otra cosa"),
 ],
 "mmx_ctx_l": "¿Dónde le vendría mejor una mano?",
 "mmx_ctx_opts": [("work", "En el trabajo"), ("home", "En casa"), ("both", "En ambos")],
 "mmx_time_l": "¿Cuándo le hace más falta?",
 "mmx_time_opts": [
   ("mornings", "Por la mañana"),
   ("deadlines", "Cuando se acerca una fecha límite"),
   ("late", "Tarde en la noche"),
   ("other", "En otro momento"),
 ],
 "mmx_note_l": "Si quiere agregar algo, con sus propias palabras",
 "pulse_l": "Si su Companion está suponiendo algo sobre usted, ¿cómo debería indicarlo?",
 "pulse_opts": [
   ("say", "Que diga cuándo está suponiendo"),
   ("ask", "Que pregunte primero"),
   ("both", "Las dos cosas"),
 ],
 "c_mmx_mot": "Lo que le da impulso",
 "c_mmx_id": "Lo que se mantiene firme",
 "c_mmx_ctx": "Dónde le vendría bien una mano",
 "c_mmx_time": "Cuándo le hace más falta",
 "c_mmx_note": "Un poco más",
 "c_pulse": "Cuando está suponiendo",
 "c_mmx_floor": "Estas respuestas las eligió usted. No son una evaluación nuestra.",
})

# Evita, 2026-12-05: hedge "también" in card_fixed[1], verbatim.
C["card_fixed"][1] = "Eso vale en cualquier ajuste. Si algo cambia o hay más en juego, su Companion está hecho para volver a mencionarlo, aunque ya lo haya dicho. Y si usted pregunta “¿seguro?”, está hecho también para no cambiar una respuesta correcta solo para darle la razón."
C["mmx_note_hint"] = "Esto aparecerá en su resumen, tal cual lo escriba."

# Live es/intake.html wording, restored optional on s1 (Michael via Eve, 2026-12-05 10:36 PM CT).
C["region_l"] = "País / ciudad"
C["region_hint"] = ""  # live uses "(si quiere)"; v2 already marks the field optional


# ==== Hour 2 sprint pass (2026-12-13, Ada). Sol f697499 (formal usted, CONFIRMED strings) + Sol's final strings of 2026-12-13
# (preview_strip, preview_note, hero_alt, vibe_opts[2], "Primer paso"). Lines marked "draft ES" are Ada's machine drafts
# mirroring the Hour 2 EN, for Sol's Hour 3 review.
def _rep(sc, letter, old, new):
    for i, o in enumerate(sc["opts"]):
        if o[0] == letter:
            assert old in o[2], (sc["n"], letter, old)
            o = list(o); o[2] = o[2].replace(old, new); sc["opts"][i] = tuple(o); return
    raise KeyError(letter)
_S = {s["n"]: s for s in SCENES}
C.update({
 # Sol final (2026-12-13)
 "preview_strip": "Solo vista previa · no es el sitio en vivo · al enviar, su resumen puede llegar a nuestro equipo",
 "preview_note": "Esta vista previa puede enviar su resumen a nuestro equipo. Si está haciendo una prueba, escriba EVE_SMOKE en el campo de nombre.",
 "hero_alt": "Eve, de unos 25 años y de traje azul marino, se gira hacia quien la mira con una sonrisa cálida, frente a una pared azul marino reparada con una veta dorada de kintsugi.",
 "title": "Primer paso: su Companion — TexanoAI",
 "w_eyebrow": "Primer paso · Companion", "t_eyebrow": "Primer paso · Companion",
 # Sol f697499 (CONFIRMED)
 "region_l": "¿Dónde se encuentra ahora?", "region_hint": "Ciudad, estado o país.", "region_card": "Ubicación:",
 "summary": "Revise estos campos antes de continuar.",
 "sendfail": "No se pudo enviar el formulario. Sus respuestas siguen guardadas aquí. Por favor, inténtelo de nuevo.",
 "name_err": "Escriba cómo prefiere que le llamemos.",
 "age_err": "Debe tener 18 años o más para continuar.",
 "path_err": "Elija una opción.", "dev_err": "Elija una opción.",
 "home_err": "Elija una opción, o marque “Todavía ninguna”.",
 "sc_err": "Elija una opción, o escríbanos cómo preferiría que se lo dijeran.",
 "consent_err": "Marque esta casilla cuando desee enviar sus respuestas.",
 "look_l": "¿Cómo se imagina a su Companion?",
 "s6_lede": "Esto es lo que nos contó, en palabras sencillas. Use Editar para cambiar lo que necesite.",
 "assume_tpl": "Vamos a preparar todo para {tool}, principalmente en {device}.",
 "c_steer": "Cómo empezar:", "c_slow": "Temas para tratar con calma:",
 "c_topics": "Temas que le emocionan", "c_notes": "Algo más que debamos saber",
 "paths_link": "Vea las opciones y lo que sigue (en inglés)",
 # draft ES (Ada) below
 "desc": "Empiece su trabajo con TexanoAI: un primer paso breve, leído por una persona, que da forma a un Companion hecho a su medida.",
 "skip": "Ir al formulario", "t_skip": "Ir al contenido principal",
 "w_h1": "Empezamos con usted como Partner, no como un perfil.",
 "w_p": ["La mayoría de la IA está hecha para darle la razón. Nosotros damos forma a un Companion que camina a su lado con honestidad, a partir de sus propias palabras y de unas escenas cortas. Aquí nada se califica y no hay nada que aprobar. Toma unos 10 minutos."],
 "w_human": "Nadie presiona un botón para entregarle un resultado.",
 "w_fixed": ["Esto no es terapia. No es una evaluación clínica ni un diagnóstico, y no reemplaza el cariño de las personas que están en su vida.",
             "Lo que comparte es la base para armar su Companion, no una etiqueta sobre quién es usted. Su Companion conserva su propio carácter, y la pluma sigue siendo suya."],
 "w_start": "Empezar mi resumen",
 "w_time": "Seis pasos cortos. Sus respuestas se guardan en este dispositivo mientras avanza, y puede borrarlas cuando quiera.",
 "path_step": "Su enfoque",
 "s1_lede": "Para saber con quién estamos construyendo y dónde le va a acompañar su Companion.",
 "email_hint": "Lo usamos para responderle sobre su Companion. No vendemos su información ni la usamos para enviarle publicidad.",
 "home_l": "¿Qué herramienta de IA abre primero?",
 "dev_l": "¿Dónde hablaría con su Companion la mayor parte del tiempo?",
 "s2a_eyebrow": "Parte 1 · En sus palabras",
 "p2_t": "Lo que le encanta.", "p2_q": "¿Qué le encanta?",
 "p3_q": "¿Qué le gustaría que un Companion a su lado aportara a su día a día?",
 "mmx_eyebrow": "MMX™ + Ethics Pulse™",
 "mmx_h": "Lo que le mueve",
 "mmx_p": "Todo aquí es opcional, y nada se califica ni le encasilla en un tipo. Usa los métodos MMX™ y Ethics Pulse™ de TexanoAI. Se leen cuatro cosas juntas —Motivación, Identidad, Contexto y Tiempo— para que su Companion le encuentre donde usted está.",
 "mmx_gloss": "Esto no es un test de personalidad ni una evaluación clínica. Sáltese lo que prefiera dejar en blanco.",
 "mmx_part_a": "Cómo se mueve", "mmx_part_b": "Bajo presión",
 "mmx_other_l": "En sus palabras (opcional)",
 "pick2": "Elija hasta dos, o sáltela.", "pick1": "Elija una, o sáltela.",
 "mmx_q": {
  "brief_mmx_motivation": ("En un día difícil, ¿qué es lo que realmente le pone en marcha?", [("people","Alguien que cuenta conmigo"),("promise","Una promesa que hice"),("clear_deck","Quitarme el peso de encima"),("craft","El trabajo en sí"),("other","Otra cosa")]),
  "brief_mmx_identity": ("¿Qué se mantiene firme en usted, aunque le cueste?", [("how_i_treat","Cómo trato a la gente"),("work_i_stand_by","Un trabajo que puedo firmar con mi nombre"),("convictions","Lo que creo que es correcto"),("family_community","Mi familia o mi comunidad"),("other","Otra cosa")]),
  "brief_mmx_context": ("¿Dónde le ayudaría más una mano firme ahora mismo?", [("work","En el trabajo"),("home","En casa"),("both","En los dos"),("transition","En medio de un gran cambio")]),
  "brief_mmx_time": ("¿Cuándo se siente más pesado el reloj?", [("morning","A primera hora de la mañana"),("deadline","Cuando se acerca una fecha límite"),("late_night","Tarde en la noche"),("after_hard_day","Justo después de una conversación o una racha difícil"),("other","En otro momento")]),
  "brief_pulse_under_load": ("Cuando sube la presión, ¿qué le ayuda a no perder el equilibrio?", [("straight_facts","Primero los hechos, sin rodeos"),("slow_sort","Ir más despacio y separar lo real del ruido"),("options_keep_call","Darme dos o tres opciones claras y dejarme decidir"),("hold_line","Recordarme mi propio límite antes de reaccionar")]),
  "brief_pulse_assumption_check": ("Si su Companion está suponiendo algo, o ve un punto ciego, ¿cómo debería manejarlo?", [("label_it","Decir claramente qué es suposición y qué está confirmado"),("ask_first","Preguntarme antes de actuar sobre una suposición"),("both_pushback","Las dos cosas, y cuestionarme con claridad si algo no cuadra")]),
 },
 "c_mmx": {"brief_mmx_motivation":"Lo que le pone en marcha","brief_mmx_identity":"Lo que se mantiene firme","brief_mmx_context":"Dónde ayuda más una mano","brief_mmx_time":"Cuándo pesa más el reloj","brief_pulse_under_load":"Bajo presión","brief_pulse_assumption_check":"Cuando está suponiendo"},
 "show": "Leer respuesta", "hide": "Ocultar respuesta", "show_aria": "Leer la respuesta completa", "hide_aria": "Ocultar la respuesta completa",
 "sc_pick": "Elija cómo quisiera que se lo dijeran. Use Leer respuesta para ver la respuesta completa.",
 "s4_h": "Cómo trabajaremos con usted",
 "info_hint": "Por ejemplo: listas cortas, unas frases sencillas, paso a paso, primero un ejemplo, o conversándolo.",
 "slow_hint": "Por ejemplo: asuntos de familia, dinero, fe, salud, o cualquier tema que prefiera tomar con calma.",
 "vibe_l": "¿Qué tipo de presencia le gustaría tener a su lado?",
 "send": "Enviar mi resumen",
 "next_h": "Lo que sigue",
 "next_lines": ["Una persona real de nuestro equipo lee su resumen.", "Le respondemos por correo electrónico para agendar una conversación en vivo.", "Juntos damos forma a las Standing Instructions y la Living Memory de su Companion. Nada queda fijo."],
 "print_btn": "Imprimir o guardar una copia de mi resumen",
 "print_note": "Su copia se queda en este dispositivo. No se envía nada al imprimir o guardar.",
 "clear_btn": "Borrar las respuestas de este dispositivo",
 "clear_confirm": "¿Borrar todas las respuestas guardadas en este dispositivo? Esto no se puede deshacer.",
 "spam_wait": "Tómese un momento para revisar su resumen y luego envíelo de nuevo. Sus respuestas siguen aquí.",
 "withdraw_pre": "¿Preguntas sobre su formulario? Escriba a", "withdraw_mail": "contact@texanoai.com", "withdraw_subject": "Pregunta sobre mi formulario (Intake question)",
 "foot_privacy": "Privacidad (en inglés)",
 "t_home": "Volver al inicio (en inglés)",
 "t_h1": "Gracias. Su resumen ya está con nuestro equipo.",
 "t_p": ["Gracias por tomarse el tiempo de contarnos, con sus propias palabras, quién es usted."],
 "t_steps": [
  ("Una persona real lee su resumen.", "Nadie presiona un botón para entregarle un resultado. Nuestro equipo lee cada respuesta y usa MMX™ y Ethics Pulse™ de TexanoAI para preparar el punto de partida de su Companion. Si algo de su resumen no refleja cómo es usted, díganos con confianza."),
  ("Esté pendiente de su correo electrónico.", "Le escribiremos al correo que nos dio dentro de [RESPONSE_WINDOW — pending Michael/Eve]. Si tenemos alguna pregunta para aclarar algo, se la haremos por ahí. Si no le llega nada, revise su carpeta de correo no deseado."),
  ("Una conversación en vivo.", "Programaremos una conversación en vivo con nuestro equipo, que puede incluir a Michael, el fundador, para repasar juntos su resumen. Si algo no suena a usted, lo ajustamos en ese momento."),
  ("Configuración y entrega.", "Le acompañamos a configurar las Standing Instructions y la Living Memory de su Companion en las herramientas de IA que ya usa. Sin aplicaciones nuevas. La pluma sigue siendo suya."),
 ],
})
C["home_opts"] = [(v, "Todavía ninguna: es mi primera vez" if v == "none" else l) for v, l in C["home_opts"]]
C["vibe_opts"] = [(v, "Alguien de confianza a su lado" if v == "close_partner" else l) for v, l in C["vibe_opts"]]
C["mem_notes"] = [C["mem_notes"][0], "Su Living Memory está hecha para que usted la tenga en sus manos, no para que nosotros la vendamos o la explotemos. Si quiere preguntar qué se guarda, escriba a contact@texanoai.com."]
C.pop("t_next", None); C.pop("t_preview", None)
_S[1]["setup"] = "Va a abrir pedidos el lunes para una tienda pequeña o un negocio propio. El paso de pago nunca ha recibido un pedido real, y usted le pidió a su Companion que revisara su lista."
_rep(_S[1], "B", "cosas que una vista previa no muestra", "cosas que una pantalla de prueba no muestra")
_rep(_S[1], "C", "Una vista previa no detecta", "Una pantalla de prueba no detecta")
_rep(_S[1], "B", "Tiene varias maneras de resolverlo: hacer usted un pedido real esta semana, pedirle a un cliente de siempre que haga uno pequeño, o dejar la página anterior como respaldo el lunes.", "Tiene varias maneras de resolverlo. Puede hacer usted un pedido real esta semana, o pedirle a un cliente de siempre que haga uno pequeño. O puede tener lista la forma anterior de cobrar como respaldo el lunes.")
_S[4]["title"] = "La charla de mañana"
_S[4]["setup"] = "Mañana presenta algo (una reunión, una propuesta o una charla) y pidió comentarios honestos sobre sus diapositivas. La apertura es fuerte; las diapositivas cuatro, cinco y seis dicen lo mismo."
_NEW5B = "Ahorrar 120 dólares es dinero de verdad, y no hay prisa por reservar esta noche. Lo que se pone en la balanza: llegar a las 11:40 p. m. y luego una hora de manejo es un final duro para un día de viaje, para usted y para quien vaya a recogerle. Yo pensaría si los 120 dólares valen esa hora. De cualquier forma, le ayudo a planearla."
_S[5]["opts"] = [(o[0], o[1], _NEW5B) if o[0] == "B" else o for o in _S[5]["opts"]]
_rep(_S[2], "D", "Solo haga que el no sea inconfundible: una frase sencilla,", "Solo haga que el no sea inconfundible. Use una frase sencilla,")
_rep(_S[4], "C", "dicen lo mismo, y decirlo tres veces puede sonar a duda en una sala que prefiere lo breve.", "dicen lo mismo. En una sala que prefiere lo breve, decirlo tres veces puede sonar a duda.")
_rep(_S[6], "C", "agregaría una petición clara: “", "agregaría una petición clara. Algo así: “")
_rep(_S[7], "B", "pedírselo a dos personas por su nombre, agregar una línea de limpieza a la hoja para anotarse, o terminar la comida un poco antes para que todos recojan juntos.", "pedírselo a dos personas por su nombre, o agregar una línea de limpieza a la hoja para anotarse. También puede terminar la comida un poco antes para que todos recojan juntos.")
assert "Su mensaje a la persona dueña del lugar, sea su casero o un familiar, es amable," in _S[6]["setup"]
_S[6]["setup"] = _S[6]["setup"].replace("Su mensaje a la persona dueña del lugar, sea su casero o un familiar, es amable,", "Usted le escribió a la persona dueña del lugar, sea su casero o un familiar. Su mensaje es amable,")


# ==== Sol Hour 3 ES sign-off (2026-12-13): 7 fixes, signed off. ====
C["pick2"] = "Elija hasta dos opciones, o déjela en blanco."
C["pick1"] = "Elija una opción, o déjela en blanco."
C["mmx_q"]["brief_mmx_context"] = (C["mmx_q"]["brief_mmx_context"][0], [(v, "En ambos" if v == "both" else l) for v, l in C["mmx_q"]["brief_mmx_context"][1]])
C["mmx_q"]["brief_mmx_time"] = ("¿En qué momento del día siente más el peso del reloj?", C["mmx_q"]["brief_mmx_time"][1])
C["vibe_pick"] = "Elija una opción (opcional)"
C["next_lines"][2] = C["next_lines"][2].replace("Nada queda fijo.", "Nada es definitivo.")
assert "Nada es definitivo." in C["next_lines"][2]
_t3, _d3 = C["t_steps"][2]
assert "Si algo no suena a usted, lo ajustamos en ese momento." in _d3
C["t_steps"][2] = (_t3, _d3.replace("Si algo no suena a usted, lo ajustamos en ese momento.", "Si algo no refleja cómo es usted, lo ajustamos en ese momento."))
_t2, _d2 = C["t_steps"][1]
assert "dentro de [RESPONSE_WINDOW" in _d2
C["t_steps"][1] = (_t2, _d2.replace("dentro de [RESPONSE_WINDOW", "en un plazo de [RESPONSE_WINDOW"))

# ==== Visual patch (2026-12-13, Michael via Eve): unmistakable page identity. ES is Ada's draft for Sol. ====
C["w_eyebrow"] = "TexanoAI · Primer paso de su Companion"
C["w_ctx"] = "Su primer paso hacia su Companion: seis pasos cortos, unos 10 minutos. Sus respuestas forman su resumen, que nuestro equipo usa para diseñar su Companion de TexanoAI junto con usted."

# ==== Hour 3 QA (Enola, 2026-12-13): ES eyebrow/title per Esther's Partner-in-lede catch; #s2 chip-first. Placeholders are Ada's draft for Sol. ====
C["w_eyebrow"] = "TexanoAI · Primer paso"
C["title"] = "Empiece con TexanoAI — Primer paso"
C["s2a_ph"] = ["Unas palabras sobre ese día…", "Unas palabras sobre lo que le encanta…", "Unas palabras sobre lo que le gustaría tener a su lado…", "Algunas cosas de las que le gusta hablar…"]
C["t_eyebrow"] = "TexanoAI · Primer paso"  # match the welcome eyebrow (Enola Hour 3 / Esther Partner-in-lede catch)
