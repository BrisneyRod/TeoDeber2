from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "pdf"
OUT.mkdir(parents=True, exist_ok=True)
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleBlue", parent=styles["Title"], textColor=colors.HexColor("#102943"), alignment=TA_CENTER, spaceAfter=18))
styles.add(ParagraphStyle(name="H", parent=styles["Heading2"], textColor=colors.HexColor("#1769aa"), spaceBefore=10, spaceAfter=6))
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=8.2, leading=10))

def footer(canvas, doc):
    canvas.saveState(); canvas.setFont("Helvetica", 8); canvas.setFillColor(colors.HexColor("#607086"))
    canvas.drawString(0.65*inch, 0.4*inch, "LOGISTPULSE - Deber 2 de Teoria de la Computacion")
    canvas.drawRightString(7.85*inch, 0.4*inch, f"Pagina {doc.page}"); canvas.restoreState()

def p(text, style="BodyText"):
    actual = styles[style] if isinstance(style, str) else style
    return Paragraph(text, actual)

def build_report():
    path = OUT / "informe_logistpulse.pdf"
    doc = SimpleDocTemplate(str(path), pagesize=letter, rightMargin=.65*inch, leftMargin=.65*inch, topMargin=.65*inch, bottomMargin=.65*inch)
    story = [p("LOGISTPULSE", "TitleBlue"), p("Deber 2 de Teoria de la Computacion", "H"), p("Informe tecnico de automatas, rutas, inventario y complejidad", "BodyText"), Spacer(1, 10)]
    story += [p("1. Resumen", "H"), p("Se formalizan pedidos, reservas y ordenes de compra como automatas finitos deterministas; la planta se modela como un grafo ponderado; y se implementan Dijkstra, BFS, FEFO, reposicion y verificacion de Vertex Cover. La evidencia se organiza en diez fichas del simulador con distribucion 3 casos P, 4 casos de pertenencia a NP y 3 casos NP-completos."),
              p("2. Autómatas", "H"), p("Pedido: Borrador -> Confirmado -> Reservado -> Preparacion -> Empacado -> Despachado -> Entregado, con cancelacion temprana desde Confirmado. Reserva: Solicitada -> Validada -> Reservada -> Consumida, o Rechazada. Compra: Borrador -> Aprobada -> Emitida -> En transito -> Recibida, o Rechazada. Cada modelo tiene Q, Sigma, q0, F y delta en los archivos JFLAP. Cadenas validas e invalidas: pedido crpe dt y cx; d y crd invalidas. Reserva vrc y vx; c y vc invalidas. Compra aetr y ax; xe y ar invalidas."),
              p("3. Grafo y ruta", "H"), p("La planta usa un grafo no dirigido con pesos no negativos. Dijkstra reconstruye R -> B -> A -> P -> E -> D con costo 11. Su complejidad con heap es O((V+E) log V), y BFS seria O(V+E) si las aristas no tuvieran peso."),
              p("4. Inventario", "H"), p("FEFO filtra lotes vencidos o vacios, ordena por vencimiento y desempata por codigo. La reserva de 15 unidades usa L-01 antes de L-02. La reposicion calcula posicion = disponible + en orden - reservado; con 18, 10, 5, minimo 30 y objetivo 50, posicion=23 y sugerencia=27. FEFO cuesta O(L log L), reposicion O(P)."),
              p("5. Complejidad", "H"), p("P1 BFS, P2 Dijkstra y P3 Edmonds-Karp son polinomicos. N1 isomorfismo, N2 divisor acotado, N3 logaritmo discreto acotado y N4 automorfismo se presentan como problemas en NP mediante certificados verificables, sin afirmar NP-completitud. C1 3-SAT, C2 TSP decision y C3 Vertex Cover son NP-completos con reducciones conocidas."),
              p("6. Decidibilidad y parada", "H"), p("Una instancia finita puede ser decidible aunque su enumeracion sea factorial o exponencial: hay un conjunto finito de candidatos y la busqueda termina. Esto es distinto del problema de la parada para programas arbitrarios, para el que no existe un decisor general."),
              p("7. Reproducibilidad", "H"), p("Ejecutar python -m unittest discover -s tests -v y python scripts/run_demo.py. La suite ampliada cubre los diez casos con ejemplos normales, límites y entradas inválidas."),
              PageBreak(), p("8. Fichas de los diez correos", "H")]
    fichas = [
        ("P1 Alcanzabilidad", "Entrada: grafo y s,t; salida Sí/No. BFS exacto decide alcanzabilidad. Termina al visitar vértices finitos. Tiempo O(V+E), espacio O(V)."),
        ("P2 Ruta de menor tiempo", "Entrada: grafo ponderado no negativo y origen/destino; salida ruta mínima. Dijkstra exacto. Tiempo O((V+E) log V), espacio O(V+E)."),
        ("P3 Flujo máximo", "Entrada: red capacitada, fuente/sumidero; salida valor máximo. Edmonds-Karp exacto, reducible a decisión flujo≥K. Tiempo O(VE²), espacio O(V+E)."),
        ("N1 Isomorfismo", "Certificado: biyección de vértices. Verificador compara adyacencias en O(n²). Búsqueda ingenua exacta O(n! n²); solo NP demostrado aquí."),
        ("N2 Factor acotado", "Certificado d con 2≤d≤B y d|N. División verifica en tiempo polinómico en bits. Búsqueda O(B·M(log N)); NP, sin afirmar NP-completitud."),
        ("N3 Logaritmo discreto acotado", "Certificado x, 0≤x≤B; pow modular verifica en tiempo polinómico en bits. Búsqueda O(B log B M(log p)); decidible por cota finita."),
        ("N4 Automorfismo", "Certificado permutación no identidad que preserva adyacencia; verificar O(n²). Búsqueda O(n! n²); solo pertenencia a NP."),
        ("C1 3-SAT", "Certificado asignación, verificación O(n+m). NP-completo: SAT por Cook-Levin y transformación polinómica a 3-CNF. Búsqueda exacta peor caso O(2ⁿm)."),
        ("C2 TSP decisión", "Certificado tour de costo≤L, verificar O(n). Hamiltonian Cycle se reduce asignando pesos 1/2 y límite n. Enumeración exacta O(n!n)."),
        ("C3 Vertex Cover", "Certificado conjunto≤k que toca cada arista, verificar O(V+E). Clique se reduce vía complemento. Búsqueda O(2ⁿ(V+E)).")]
    for head, body in fichas:
        story.extend([p(head, "H"), p(body)])
    story.extend([p("9. Evidencia de autómatas", "H"), p("Las secuencias y resultados esperados se listan en docs/evidencia-jflap.md. Adjuntar capturas auténticas de JFLAP en la carpeta evidencias/jflap antes de entregar.")])
    doc.build(story, onFirstPage=footer, onLaterPages=footer)

def build_presentation():
    path = OUT / "presentacion_logistpulse.pdf"
    doc = SimpleDocTemplate(str(path), pagesize=landscape(letter), rightMargin=.55*inch, leftMargin=.55*inch, topMargin=.5*inch, bottomMargin=.5*inch)
    slide = ParagraphStyle("Slide", parent=styles["BodyText"], fontSize=18, leading=25, textColor=colors.HexColor("#192536"))
    title = ParagraphStyle("SlideTitle", parent=styles["Title"], fontSize=28, leading=34, textColor=colors.HexColor("#102943"), alignment=TA_CENTER, spaceAfter=18)
    slides = [
        ("LOGISTPULSE", ["Deber 2 - Teoria de la Computacion", "Automatas, rutas, inventario y limites computacionales"]),
        ("1. Pregunta operativa", ["¿Que estados y decisiones puede justificar el sistema?", "Separamos modelo formal, algoritmo, evidencia y limites."]),
        ("2. Tres automatas", ["Pedido: c-r-p-e-d-t; cancelacion temprana cx.", "Reserva: v-r-c; compra: a-e-t-r.", "Una transición ausente rechaza: no se saltan etapas."]),
        ("3. Ruta del AMR", ["Grafo no dirigido, pesos no negativos.", "Dijkstra: R -> B -> A -> P -> E -> D.", "Costo 11; O((V+E) log V)."]),
        ("4. Inventario", ["FEFO: vencimiento ascendente y codigo como desempate.", "Posicion = disponible + en orden - reservado.", "Ejemplo: 23 <= 30 => sugerencia 27."]),
        ("5. Diez correos", ["P: BFS, Dijkstra, flujo máximo.", "NP: cuatro certificados con verificación polinómica.", "NP-completo: 3-SAT, TSP decision, Vertex Cover."]),
        ("6. Implementación", ["9 pruebas reproducibles.", "Incluye normal, límite, inalcanzable, vencido, inválido.", "Verificador Vertex Cover: certificado verdadero y falso."]),
        ("7. Límite conceptual", ["Decidible no significa rápido.", "Una enumeración finita puede terminar y ser impracticable.", "La parada pregunta por programas arbitrarios y no tiene decisor general."]),
        ("Cierre", ["Los modelos explican qué puede ocurrir.", "Los algoritmos explican cómo decidirlo.", "La complejidad explica cuándo deja de ser útil."])
    ]
    story=[]
    for i,(head, bullets) in enumerate(slides):
        story += [p(head, title)] + [p("- " + b, slide) for b in bullets]
        if i < len(slides)-1: story.append(PageBreak())
    doc.build(story, onFirstPage=footer, onLaterPages=footer)

if __name__ == "__main__":
    build_report(); build_presentation(); print("PDFs escritos en", OUT)

