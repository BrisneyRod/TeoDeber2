"""Build clean Spanish PDF deliverables from the reviewed project content."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "pdf"
OUT.mkdir(parents=True, exist_ok=True)
S = getSampleStyleSheet()
S.add(ParagraphStyle(name="DocTitle", parent=S["Title"], fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=colors.HexColor("#102943"), alignment=TA_CENTER, spaceAfter=8))
S.add(ParagraphStyle(name="Subtitle", parent=S["Normal"], fontSize=11, leading=15, alignment=TA_CENTER, textColor=colors.HexColor("#52657a"), spaceAfter=14))
S.add(ParagraphStyle(name="Section", parent=S["Heading2"], fontSize=14, leading=17, textColor=colors.HexColor("#1769aa"), spaceBefore=10, spaceAfter=5, keepWithNext=True))
S.add(ParagraphStyle(name="CaseTitle", parent=S["Heading3"], fontSize=10.5, leading=13, textColor=colors.HexColor("#102943"), spaceBefore=7, spaceAfter=3, keepWithNext=True))
S.add(ParagraphStyle(name="BodyClean", parent=S["BodyText"], fontSize=9, leading=12, spaceAfter=5))
S.add(ParagraphStyle(name="TableText", parent=S["BodyText"], fontSize=7.2, leading=9))
S.add(ParagraphStyle(name="SlideTitle", parent=S["Title"], fontSize=27, leading=32, textColor=colors.HexColor("#102943"), alignment=TA_CENTER, spaceAfter=26))
S.add(ParagraphStyle(name="SlideBody", parent=S["BodyText"], fontSize=18, leading=26, leftIndent=35, rightIndent=25, spaceAfter=13))

def para(text, style="BodyClean"):
    return Paragraph(text, S[style])

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#607086"))
    canvas.drawString(.62*inch, .38*inch, "LOGISTPULSE | Deber 2 de Teoría de la Computación")
    canvas.drawRightString(7.88*inch, .38*inch, f"Página {doc.page}")
    canvas.restoreState()

FICHAS = [
    ("P1 | Alcanzabilidad", "Entrada: grafo y vértices s,t; salida Sí/No. BFS es exacto y termina al encontrar t o vaciar la cola. Tiempo O(V+E), espacio O(V). Prueba polinómica: pertenencia a P."),
    ("P2 | Ruta de menor tiempo", "Entrada: grafo con pesos no negativos y origen/destino; salida ruta y costo mínimo. Dijkstra exacto; tiempo O((V+E) log V), espacio O(V+E). Para clasificación en P se considera la pregunta de decisión costo ≤K."),
    ("P3 | Flujo máximo", "Entrada: red capacitada, fuente y sumidero; salida valor de flujo máximo. Edmonds-Karp exacto; O(VE²) tiempo y O(V+E) espacio. Su versión de decisión flujo ≥K está en P."),
    ("N1 | Isomorfismo de grafos", "Certificado: biyección de vértices. El verificador comprueba que se preserve cada par de adyacencia en O(n²). La búsqueda enumerativa cuesta O(n! n²). Esto demuestra pertenencia a NP; no se afirma NP-completitud."),
    ("N2 | Divisor dentro del límite", "Entrada binaria N,B. Certificado d con 2≤d≤B y N mod d=0. La división y el control del rango son polinómicos en los bits de entrada. Búsqueda enumerativa O(B·M(log N)); es decidible aunque B pueda ser exponencial respecto a su longitud binaria."),
    ("N3 | Logaritmo discreto acotado", "Certificado x con 0≤x≤B y g^x mod p=h. La exponenciación modular rápida verifica en tiempo polinómico en los bits de p y B. Búsqueda O(B log B·M(log p)); pertenece a NP por certificado."),
    ("N4 | Automorfismo no trivial", "Certificado: permutación distinta de identidad que preserve adyacencias. Verificación O(n²); enumeración exacta O(n! n²). Se demuestra pertenencia a NP, sin concluir NP-completitud."),
    ("C1 | 3-SAT", "Certificado: asignación booleana; se revisan cláusulas en O(n+m). NP-dureza: SAT es NP-completo por Cook-Levin y la transformación estándar a 3-CNF es polinómica. Búsqueda exacta peor caso O(2^n m)."),
    ("C2 | TSP de decisión", "Certificado: tour que visita cada centro una vez, vuelve al origen y cuesta ≤L; verificar suma n aristas en O(n). Hamiltonian Cycle se reduce asignando peso 1 a aristas y 2 a no aristas, con límite n. Enumeración O(n! n)."),
    ("C3 | Vertex Cover", "Certificado: conjunto de hasta k vértices que toca cada arista; verificar O(V+E). CLIQUE se reduce al complemento: S es clique de G si y solo si el conjunto V menos S es una cobertura de vértices del grafo complemento. Búsqueda exacta O(2^n(V+E))."),
]

def build_report():
    path = OUT / "informe_logistpulse.pdf"
    doc = SimpleDocTemplate(str(path), pagesize=letter, rightMargin=.62*inch, leftMargin=.62*inch, topMargin=.58*inch, bottomMargin=.58*inch)
    story = [para("LOGISTPULSE", "DocTitle"), para("Deber 2 de Teoría de la Computación | Informe técnico", "Subtitle")]
    story += [para("Propósito y resultado", "Section"), para("Formalizamos pedidos, reservas y órdenes de compra como autómatas finitos. Modelamos la planta como grafo ponderado, analizamos Dijkstra, FEFO y reposición, y estudiamos los diez correos del simulador. Las pruebas de código cubren casos normales, frontera e inválidos; las secuencias JFLAP se detallan en la guía de evidencia.")]
    story += [para("Autómatas", "Section"), para("Los modelos JFLAP usan una función de transición parcial: si un evento no tiene transición definida desde el estado actual, la cadena se rechaza. En cada caso se indican Q, Σ, q0, F y las transiciones definidas.")]
    story += [para("Pedido", "CaseTitle"), para("Q={Borrador, Confirmado, Reservado, Preparación, Empacado, Despachado, Entregado, Cancelado}; Σ={c,r,p,e,d,t,x}; q0=Borrador; F={Entregado,Cancelado}. δ: Borrador-c→Confirmado; Confirmado-r→Reservado; Confirmado-x→Cancelado; Reservado-p→Preparación; Preparación-e→Empacado; Empacado-d→Despachado; Despachado-t→Entregado. Aceptadas: crpedt, cx. Rechazadas: d, crd."),
                 para("Reserva", "CaseTitle"), para("Q={Solicitada, Validada, Reservada, Consumida, Rechazada}; Σ={v,r,c,x}; q0=Solicitada; F={Consumida,Rechazada}. δ: Solicitada-v→Validada; Solicitada-x→Rechazada; Validada-r→Reservada; Validada-x→Rechazada; Reservada-c→Consumida. Aceptadas: vrc, vx. Rechazadas: c, vc."),
                 para("Orden de compra", "CaseTitle"), para("Q={Borrador, Aprobada, Emitida, En tránsito, Recibida, Rechazada}; Σ={a,e,t,r,x}; q0=Borrador; F={Recibida,Rechazada}. δ: Borrador-a→Aprobada; Borrador-x→Rechazada; Aprobada-x→Rechazada; Aprobada-e→Emitida; Emitida-t→En tránsito; En tránsito-r→Recibida. Aceptadas: aetr, ax. Rechazadas: xe, ar.")]
    story += [para("Planta y ruta", "Section"), para("El grafo no dirigido usa pesos no negativos en metros, origen R y destino D. Dijkstra reconstruye R→B→A→P→E→D, costo 11. Con heap y listas de adyacencia: O((|V|+|E|) log |V|) en tiempo y O(|V|+|E|) en espacio. Para aristas sin pesos, BFS encuentra el camino con menos aristas en O(|V|+|E|).")]
    story += [para("Inventario", "Section"), para("FEFO excluye lotes vencidos o vacíos, ordena por fecha y desempata por código. Ordenar L lotes cuesta O(L log L) tiempo y O(L) espacio. La reposición calcula posición=disponible+en_orden-reservado; con 18+10−5=23, mínimo 30 y objetivo 50, sugiere 27. Para P SKU el tiempo es O(P), con O(1) espacio auxiliar u O(P) para guardar la salida. Ambas rutinas recorren entradas finitas y terminan.")]
    story += [para("Tabla de clasificación", "Section")]
    rows = [[para("ID", "TableText"), para("Problema", "TableText"), para("Clase", "TableText"), para("Método y tiempo", "TableText")]]
    summaries = [
        ("P1", "Camino en grafo", "P", "BFS O(V+E)"), ("P2", "Ruta mínima", "P", "Dijkstra O((V+E)log V)"),
        ("P3", "Flujo máximo", "P", "Edmonds-Karp O(VE²)"), ("N1", "Isomorfismo", "NP", "Certificado O(n²)"),
        ("N2", "Factor acotado", "NP", "Verificación polinómica"), ("N3", "Log discreto acotado", "NP", "Verificación modular polinómica"),
        ("N4", "Automorfismo", "NP", "Certificado O(n²)"), ("C1", "3-SAT", "NP-completo", "Exacto O(2^n m)"),
        ("C2", "TSP decisión", "NP-completo", "Exacto O(n! n)"), ("C3", "Vertex Cover", "NP-completo", "Exacto O(2^n(V+E))")]
    for row in summaries:
        rows.append([para(x,"TableText") for x in row])
    tbl = Table(rows, colWidths=[.42*inch, 1.55*inch, 1.0*inch, 3.8*inch], repeatRows=1, hAlign="LEFT")
    tbl.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1769aa")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.HexColor("#d9dfe7")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f3f6fa")]),("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    story += [tbl, Spacer(1, 10), para("Fichas de los diez correos", "Section"), para("Entrada, certificado o método, terminación y complejidad")]
    for title, body in FICHAS:
        story.append(KeepTogether([para(title,"CaseTitle"), para(body)]))
    story += [para("Decidibilidad, computabilidad y parada", "Section"), para("Una instancia logística finita puede decidirse por enumeración exhaustiva: el conjunto de candidatos es finito y la búsqueda termina, aunque tarde factorial o exponencialmente. Decidibilidad responde si un procedimiento termina correctamente para toda entrada válida; computabilidad pregunta si existe un procedimiento efectivo; complejidad mide sus recursos en función del tamaño de la entrada. La pregunta general sobre si un programa arbitrario termina para toda entrada corresponde al problema de la parada, que no admite un decisor general.")]
    story += [para("Ejecución reproducible", "Section"), para("Desde la raíz del repositorio: python -m unittest discover -s tests -v y python scripts/run_demo.py. Las pruebas actuales incluyen las diez fichas y los algoritmos centrales. Los resultados y entradas JFLAP están en evidencias/jflap. Conserva las tres capturas Multiple Run con el paquete que se entrega.")]
    doc.build(story, onFirstPage=footer, onLaterPages=footer)

def build_presentation():
    path = OUT / "presentacion_logistpulse.pdf"
    doc = SimpleDocTemplate(str(path), pagesize=landscape(letter), rightMargin=.6*inch, leftMargin=.6*inch, topMargin=.45*inch, bottomMargin=.48*inch)
    slides = [
        ("LOGISTPULSE", ["Deber 2 de Teoría de la Computación", "Autómatas, rutas, inventario y límites computacionales"]),
        ("La pregunta operativa", ["¿Qué estados y decisiones puede justificar el sistema?", "Formalizamos entradas, transiciones, algoritmos y evidencia."]),
        ("Tres autómatas", ["Pedido: c-r-p-e-d-t; cancelación cx.", "Reserva: v-r-c; rechazo vx.", "Compra: a-e-t-r; cancelación tras aprobación ax."]),
        ("Ruta del AMR", ["Grafo ponderado, no dirigido y sin pesos negativos.", "Dijkstra: R → B → A → P → E → D.", "Costo 11; tiempo O((V+E) log V)."]),
        ("Reglas de inventario", ["FEFO ordena por vencimiento y desempata por código.", "Posición = disponible + en orden − reservado.", "Posición 23, mínimo 30 y objetivo 50: pedir 27."]),
        ("Diez correos", ["P: BFS, Dijkstra y flujo máximo.", "NP: cuatro certificados con verificador polinómico.", "NP-completo: 3-SAT, TSP de decisión y Vertex Cover."]),
        ("Implementación", ["19 pruebas reproducibles en Python.", "Incluye límites, entradas inválidas y certificados.", "La demo obtiene la ruta de costo 11 y reposición 27."]),
        ("Límites", ["Decidible no significa rápido.", "La enumeración finita termina, pero puede ser impracticable.", "La parada no tiene decisor general para programas arbitrarios."]),
        ("Cierre", ["Los autómatas delimitan los flujos permitidos.", "Los algoritmos producen decisiones y planes verificables.", "La complejidad indica qué tamaños son abordables."]),
    ]
    story=[]
    for i,(heading, bullets) in enumerate(slides):
        content=[para(heading,"SlideTitle"), Spacer(1,.28*inch)]
        content.extend(para("• " + item,"SlideBody") for item in bullets)
        slide = Table([[content]], colWidths=[landscape(letter)[0]-1.2*inch], hAlign="CENTER")
        slide.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),0)]))
        story.append(slide)
        if i < len(slides)-1:
            from reportlab.platypus import PageBreak
            story.append(PageBreak())
    doc.build(story, onFirstPage=footer, onLaterPages=footer)

if __name__ == "__main__":
    build_report()
    build_presentation()
    print(f"PDFs escritos en {OUT}")
