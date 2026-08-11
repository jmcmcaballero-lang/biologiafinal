import streamlit as st

st.set_page_config(page_title="Guía Completa: Biología I", page_icon="🧬", layout="wide")

st.title("🧬 Examen Exhaustivo y Repaso: Biología I (Versión Completa)")

# Creación de pestañas para organizar la interfaz
tab_examen, tab_repaso = st.tabs(["📝 Examen Interactivo Completo", "📖 Guía de Repaso Detallada"])

with tab_repaso:
    st.header("📚 Guía de Repaso Teórico - Biología I")
    st.markdown("*Contenido íntegro basado en los 6 bloques de la guía de estudio final.*")

    st.subheader("Bloque 1: Introducción a la Biología y Origen de la Vida")
    st.markdown("""
    * **Definición de Ciencia:** Conjunto de conocimientos sistemáticos que explican los fenómenos del universo mediante el método científico.
    * **Características de los Seres Vivos:** Irritabilidad, evolución, metabolismo, homeostasis, reproducción, crecimiento y organización.
    * **Dominios de la Vida:** Archaea, Bacteria y Eukarya.
    * **Teoría del Caldo Primitivo:** Propuesta por Oparin y Haldane sobre la formación de moléculas orgánicas a partir de compuestos inorgánicos simples en la atmósfera primitiva estimulada por fuentes energéticas externas.
    """)

    st.subheader("Bloque 2: Biomoléculas y Estructura Celular")
    st.markdown("""
    * **Carbohidratos:** Compuestos por Carbono, Hidrógeno y Oxígeno (C, H, O); función principal de energía rápida y estructura.
    * **Lípidos:** Poseen regiones hidrofílicas e hidrofóbicas; ejemplos comunes incluyen grasas, aceites y esteroides.
    * **Células Procariontes vs. Eucariontes:** 
      * *Procariontes:* Más pequeñas, sin núcleo definido (nucleoide), sin organelos membranosos.
      * *Eucariontes:* Más grandes, con núcleo verdadero protegido por membrana y organelos especializados.
    * **Virus:** Formados por material genético (ADN o ARN) y una cápside proteica. No son células y requieren infectar una célula hospedera para replicarse.
    * **Teoría Endosimbiótica:** Explica el origen de las células eucariontes y organelos como mitocondrias y cloroplastos a partir de procariontes primitivos engullidos.
    """)

    st.subheader("Bloque 3: Organelos y Transporte Celular")
    st.markdown("""
    * **Funciones Celulares:**
      * *Núcleo:* Almacena el ADN y dirige la actividad celular.
      * *Nucleoide:* Región libre de ADN en procariontes.
      * *Ribosomas:* Síntesis de proteínas.
      * *Retículo Endoplasmático Rugoso (RER):* Síntesis y almacenamiento de proteínas.
      * *Retículo Endoplasmático Liso (REL):* Síntesis de lípidos y detoxificación.
    * **Transporte Activo vs. Pasivo:** El activo requiere gasto de energía (ATP) y mueve sustancias en contra de su gradiente de concentración.
    """)

    st.subheader("Bloque 4: Metabolismo y Nutrición")
    st.markdown("""
    * **Nutrición vs. Alimentación:** La alimentación es la ingesta y la nutrición es el aprovechamiento biológico de los nutrientes.
      * *Autótrofa:* Sintetizan su propio alimento.
      * *Heterótrofa:* Obtienen nutrientes de otros seres vivos.
    * **Conceptos de Metabolismo:**
      * *Metabolismo:* Reacciones químicas globales del organismo.
      * *Anabolismo:* Construcción de moléculas complejas a partir de simples (consume energía).
      * *Catabolismo:* Degradación de moléculas complejas a simples (libera energía).
      * *ATP:* Moneda energética principal.
    * **Enzimas y Coenzimas:** Catalizadores biológicos que aceleran reacciones; las coenzimas son moléculas orgánicas auxiliares.
    """)

    st.subheader("Bloque 5: Fotosíntesis y Respiración Celular")
    st.markdown("""
    * **Fotosíntesis:** 
      * *Fórmula general:* $6CO_2 + 6H_2O + Luz \rightarrow C_6H_{12}O_6 + 6O_2$
      * *Pigmento principal:* Clorofila.
      * *Fase Luminosa:* Tilacoides; produce ATP, NADPH y $O_2$.
      * *Fase Oscura:* Estroma; produce glucosa utilizando $CO_2$, ATP y NADPH.
      * *G3P:* Intermediario clave precursor de la glucosa.
    * **Respiración Celular:**
      * *Glucólisis:* Citoplasma; degrada glucosa a piruvato.
      * *Ciclo de Krebs:* Matriz mitocondrial; libera $CO_2$ y electrones.
      * *Cadena de Transporte de Electrones (C.T.E.):* Membrana interna mitocondrial; máximo rendimiento de ATP.
      * *ATP sintasa:* Enzima que sintetiza ATP mediante flujo protónico.
      * *Ganancia total:* ~36 a 38 ATP por glucosa.
    * **Fermentación:** 
      * *Láctica:* Produce ácido láctico.
      * *Alcohólica:* Produce etanol y $CO_2$.
    """)

    st.subheader("Bloque 6: Genética y Reproducción")
    st.markdown("""
    * **ADN vs. ARN:** 
      * *ADN:* Desoxirribosa, bases A-T-C-G, doble hélice.
      * *ARN:* Ribosa, bases A-U-C-G, cadena sencilla.
    * **Reproducción:** Sexual (dos progenitores, alta variabilidad) vs. Asexual (un progenitor, clones idénticos).
    * **Herencia:** El gen es la unidad hereditaria; una célula somática humana diploide tiene 46 cromosomas.
    * **División Celular:** Mitosis (crecimiento/reparación, células idénticas diploides) vs. Meiosis (producción de gametos haploides con variabilidad).
    """)

with tab_examen:
    st.write("Responde todas las preguntas detalladas de tu guía oficial para poner a prueba tus conocimientos.")

    preguntas_exhaustivas = [
        # Bloque 1
        {"p": "¿Cómo se define el conjunto de conocimientos sistemáticos que explican los fenómenos del universo mediante el método científico?", "ops": ["Ciencia", "Tecnología", "Filosofía"], "res": "Ciencia"},
        {"p": "¿Cuál de las siguientes opciones describe una característica fundamental de los seres vivos?", "ops": ["Irritabilidad", "Estructura inerte", "Ausencia de metabolismo"], "res": "Irritabilidad"},
        {"p": "¿Cuáles son los tres grandes dominios en los que se clasifican todos los seres vivos?", "ops": ["Archaea, Bacteria y Eukarya", "Animal, Planta y Fungi", "Monera, Protista y Virus"], "res": "Archaea, Bacteria y Eukarya"},
        {"p": "Según la teoría de Oparin y Haldane, ¿cómo se formaron las primeras moléculas orgánicas?", "ops": ["A partir de compuestos inorgánicos simples en la atmósfera primitiva por acción de energía ambiental", "Por llegada directa de meteoritos complejos con vida avanzada", "Mediante generación espontánea en ambientes oxidados modernos"], "res": "A partir de compuestos inorgánicos simples en la atmósfera primitiva por acción de energía ambiental"},
        
        # Bloque 2
        {"p": "¿Cuál es la composición elemental básica de los carbohidratos y su función principal?", "ops": ["Carbono, Hidrógeno y Oxígeno; proveer energía y soporte estructural", "Nitrógeno, Fósforo y Azufre; formar membranas rígidas", "Solamente Carbono e Hidrógeno; reserva exclusiva de agua"], "res": "Carbono, Hidrógeno y Oxígeno; proveer energía y soporte estructural"},
        {"p": "¿Qué describen las regiones hidrofílicas e hidrofóbicas en los lípidos?", "ops": ["Su afinidad dual o repulsión respecto al agua (como en los fosfolípidos)", "Su capacidad total de disolverse instantáneamente en ácidos fuertes", "Su resistencia absoluta al calor extremo"], "res": "Su afinidad dual o repulsión respecto al agua (como en los fosfolípidos)"},
        {"p": "¿Cuáles son tres diferencias clave que distinguen a las células procariontes de las eucariontes?", "ops": ["Tamaño, presencia de material genético libre o en núcleo, y ausencia o presencia de organelos membranosos", "Color, temperatura interna y tipo de respiración pulmonar", "Cantidad de paredes celulares de quitina pura exclusivamente"], "res": "Tamaño, presencia de material genético libre o en núcleo, y ausencia o presencia de organelos membranosos"},
        {"p": "¿Qué componentes básicos forman la estructura de un virus y por qué no se consideran células?", "ops": ["Material genético y cápside proteica; carecen de metabolismo independiente y no pueden replicarse sin una célula hospedera", "Pared celular de celulosa y cloroplastos activos; porque realizan fotosíntesis libre", "Membrana plasmática y ribosomas propios autónomos"], "res": "Material genético y cápside proteica; carecen de metabolismo independiente y no pueden replicarse sin una célula hospedera"},
        {"p": "¿En qué consiste la teoría endosimbiótica y qué explica sobre el origen celular?", "ops": ["Explica el origen de organelos eucariontes (mitocondrias y cloroplastos) a partir de procariontes primitivos engullidos", "Explica la división celular por mitosis simple en bacterias", "Explica la formación de la membrana plasmática por lípidos sueltos"], "res": "Explica el origen de organelos eucariontes (mitocondrias y cloroplastos) a partir de procariontes primitivos engullidos"},

        # Bloque 3
        {"p": "¿Cuál es la función principal del núcleo celular?", "ops": ["Almacenar el material genético (ADN) y dirigir las funciones celulares", "Sintetizar lípidos complejos", "Realizar la digestión de toxinas celulares"], "res": "Almacenar el material genético (ADN) y dirigir las funciones celulares"},
        {"p": "¿Qué define al nucleoide en las células procariontes?", "ops": ["La región irregular donde se localiza el ADN libre", "El organelo encargado de la respiración celular", "La membrana que protege el núcleo verdadero"], "res": "La región irregular donde se localiza el ADN libre"},
        {"p": "¿Cuál es la función específica de los ribosomas y del Retículo Endoplasmático Rugoso (RER)?", "ops": ["Síntesis de proteínas", "Almacenamiento de azúcares complejos", "Generación de energía por fotosíntesis"], "res": "Síntesis de proteínas"},
        {"p": "¿Qué función cumple el Retículo Endoplasmático Liso (REL)?", "ops": ["Sintetizar lípidos y participar en la detoxificación celular", "Almacenar información genética hereditaria", "Captar la energía lumínica solar"], "res": "Sintetizar lípidos y participar en la detoxificación celular"},
        {"p": "¿Qué características definen al transporte activo en comparación con el pasivo?", "ops": ["Uso de energía (ATP) y movimiento en contra del gradiente de concentración", "Ausencia de gasto energético y movimiento a favor del gradiente", "Ocurrir únicamente en células muertas o inertes"], "res": "Uso de energía (ATP) y movimiento en contra del gradiente de concentración"},

        # Bloque 4
        {"p": "¿Cuál es la diferencia conceptual entre nutrición autótrofa y heterótrofa?", "ops": ["La autótrofa sintetiza su propio alimento y la heterótrofa lo obtiene consumiendo otros seres vivos", "La autótrofa requiere carne y la heterótrofa agua pura", "No existe diferencia biológica entre ambas"], "res": "La autótrofa sintetiza su propio alimento y la heterótrofa lo obtiene consumiendo otros seres vivos"},
        {"p": "¿Cómo se diferencian el anabolismo y el catabolismo dentro del metabolismo general?", "ops": ["El anabolismo construye moléculas complejas consumiendo energía y el catabolismo degrada moléculas liberando energía", "El anabolismo destruye células y el catabolismo crea ADN", "Ambos procesos consumen exactamente la misma cantidad de energía sin cambios"], "res": "El anabolismo construye moléculas complejas consumiendo energía y el catabolismo degrada moléculas liberando energía"},
        {"p": "¿Por qué el ATP es considerado una molécula fundamental en la célula?", "ops": ["Porque actúa como la principal moneda energética para los trabajos celulares", "Porque es el único ácido nucleico encargado de la herencia", "Porque forma las paredes rígidas de las plantas"], "res": "Porque actúa como la principal moneda energética para los trabajos celulares"},
        {"p": "¿Qué es un catalizador biológico (enzima) y cuál es la función de una coenzima?", "ops": ["Acelera reacciones químicas disminuyendo la energía de activación; la coenzima auxilia a la enzima en su función catalítica", "Destruye nutrientes por calor excesivo; la coenzima detiene el metabolismo", "Inhibe permanentemente las vías metabólicas"], "res": "Acelera reacciones químicas disminuyendo la energía de activación; la coenzima auxilia a la enzima en su función catalítica"},

        # Bloque 5
        {"p": "¿Cuál es el pigmento principal encargado de captar la luz en la fotosíntesis y cuál es su fórmula general de reactivos?", "ops": ["Clorofila; reactivos: 6CO2 + 6H2O + Luz", "Carotenoide; reactivos: C6H12O6 + 6O2", "Hemoglobina; reactivos: ATP + Agua"], "res": "Clorofila; reactivos: 6CO2 + 6H2O + Luz"},
        {"p": "¿Dónde ocurren la Fase Luminosa y la Fase Oscura de la fotosíntesis respectivamente, y qué producen?", "ops": ["Luminosa en tilacoides (produce ATP, NADPH y O2); Oscura en el estroma (produce glucosa)", "Luminosa en el núcleo; Oscura en la membrana mitocondrial", "Ambas ocurren en el citoplasma sin producción de gas"], "res": "Luminosa en tilacoides (produce ATP, NADPH y O2); Oscura en el estroma (produce glucosa)"},
        {"p": "¿Qué es el G3P y cuál es su relación con la glucosa?", "ops": ["Es un intermediario clave de la fotosíntesis que sirve de base para la síntesis de glucosa", "Es un tipo de desecho tóxico celular", "Es la enzima principal del Ciclo de Krebs"], "res": "Es un intermediario clave de la fotosíntesis que sirve de base para la síntesis de glucosa"},
        {"p": "¿Dónde ocurren la Glucólisis, el Ciclo de Krebs y la Cadena de Transporte de Electrones (C.T.E.) en la respiración celular?", "ops": ["Glucólisis en el citoplasma, Ciclo de Krebs en la matriz mitocondrial, y C.T.E. en la membrana interna mitocondrial", "Todos ocurren simultáneamente dentro del núcleo celular", "Glucólisis en el cloroplasto y Krebs en la pared celular"], "res": "Glucólisis en el citoplasma, Ciclo de Krebs en la matriz mitocondrial, y C.T.E. en la membrana interna mitocondrial"},
        {"p": "¿Qué función tiene la enzima ATP sintasa y cuál es la ganancia total aproximada de ATP por glucosa?", "ops": ["Sintetiza ATP aprovechando el flujo de protones; ganancia de 36 a 38 ATP", "Destruye moléculas de glucosa; ganancia nula de energía", "Transporta oxígeno en la sangre; ganancia de 2 ATP"], "res": "Sintetiza ATP aprovechando el flujo de protones; ganancia de 36 a 38 ATP"},
        {"p": "¿Cómo se comparan la fermentación láctica y la alcohólica en cuanto a oxígeno y productos finales?", "ops": ["Ocurren sin oxígeno; la láctica produce ácido láctico y la alcohólica produce etanol y CO2", "Ocurren con exceso de oxígeno; ambas producen glucosa pura", "La láctica requiere luz solar directa y la alcohólica frío absoluto"], "res": "Ocurren sin oxígeno; la láctica produce ácido láctico y la alcohólica produce etanol y CO2"},

        # Bloque 6
        {"p": "¿Cuáles sos las diferencias principales entre el ADN y el ARN en azúcar, bases nitrogenadas y estructura?", "ops": ["ADN: desoxirribosa, A-T-C-G, doble hélice; ARN: ribosa, A-U-C-G, cadena sencilla", "ADN: ribosa, A-U-C-G; ARN: desoxirribosa, A-T-C-G", "No existen diferencias químicas fundamentales entre ambos"], "res": "ADN: desoxirribosa, A-T-C-G, doble hélice; ARN: ribosa, A-U-C-G, cadena sencilla"},
        {"p": "¿Qué diferencias existen entre la reproducción sexual y la asexual?", "ops": ["Sexual: dos progenitores, alta variabilidad genética; Asexual: un progenitor, sin variabilidad (clones)", "Sexual: un progenitor idéntico; Asexual: múltiples progenitores complejos", "La reproducción sexual no genera ningún tipo de descendencia"], "res": "Sexual: dos progenitores, alta variabilidad genética; Asexual: un progenitor, sin variabilidad (clones)"},
        {"p": "¿Qué es un gen y cuántos cromosomas posee una célula somática humana normal (diploide)?", "ops": ["Unidad hereditaria; 46 cromosomas", "Un tipo de organelo energético; 23 cromosomas", "Una enzima digestiva; 92 cromosomas"], "res": "Unidad hereditaria; 46 cromosomas"},
        {"p": "¿Cuál es la diferencia fundamental entre el objetivo de la Mitosis y el de la Meiosis?", "ops": ["La mitosis busca el crecimiento y reparación generando células idénticas diploides; la meiosis produce gametos haploides con variabilidad para la reproducción sexual", "La mitosis produce células sexuales y la meiosis células de la piel", "Ambos procesos generan exactamente el mismo tipo de células somáticas"], "res": "La mitosis busca el crecimiento y reparación generando células idénticas diploides; la meiosis produce gametos haploides con variabilidad para la reproducción sexual"}
    ]

    if 'resp_bio_ex' not in st.session_state:
        st.session_state.resp_bio_ex = {}

    with st.form("examen_biologia_exhaustivo"):
        for i, preg in enumerate(preguntas_exhaustivas):
            st.markdown(f"**{i+1}. {preg['p']}**")
            st.session_state.resp_bio_ex[i] = st.radio(
                label=f"BE_{i}", options=preg['ops'], index=None, key=f"bioex_{i}", label_visibility="collapsed"
            )
            st.write("---")

        enviar_bio_ex = st.form_submit_button("Terminar y Calificar Examen Exhaustivo 🎓")

    if enviar_bio_ex:
        puntaje_ex = 0
        faltantes_ex = 0
        total_ex = len(preguntas_exhaustivas)

        for i, preg in enumerate(preguntas_exhaustivas):
            if st.session_state.resp_bio_ex[i] is None:
                faltantes_ex += 1
            elif st.session_state.resp_bio_ex[i] == preg['res']:
                puntaje_ex += 1

        if faltantes_ex > 0:
            st.warning(f"⚠️ Te faltan {faltantes_ex} preguntas por responder para completar todo el examen.")
        else:
            st.success("¡Examen completado con éxito! Revisa tus resultados detallados a continuación:")
            
            st.subheader("📝 Retroalimentación")
            for i, preg in enumerate(preguntas_exhaustivas):
                if st.session_state.resp_bio_ex[i] != preg['res']:
                    st.error(f"❌ (Pregunta {i+1}) **{preg['p']}**\n\nTu respuesta: {st.session_state.resp_bio_ex[i]} | Correcta: {preg['res']}")

            calificacion_final_ex = (puntaje_ex / total_ex) * 10
            st.header(f"📊 Calificación final: {calificacion_final_ex:.1f} / 10.0")
            st.write(f"Aciertos totales: {puntaje_ex} de {total_ex}")
            
            if calificacion_final_ex >= 8.0:
                st.balloons()