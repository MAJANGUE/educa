from datetime import date
from flask import Flask, abort, render_template, request

app = Flask(__name__)

ARTICLES = [
    {"slug": "replicacao-do-dna", "category": "Biologia Molecular", "title": "Como ocorre a replicação do DNA?", "summary": "Uma explicação clara sobre helicase, DNA-polimerase e a cópia semiconservativa do material genético.", "author": "Mergior Goriate", "date": "10 Setembro 2026", "read": "7 min", "tone": "dna", "featured": True},
    {"slug": "bacterias-endofiticas", "category": "Microbiologia", "title": "Bactérias endofíticas: aliadas invisíveis das plantas medicinais", "summary": "Microrganismos que vivem no interior das plantas podem revelar novos compostos antibacterianos.", "author": "Mergior Goriate", "date": "8 Setembro 2026", "read": "6 min", "tone": "micro"},
    {"slug": "sono-depois-de-comer", "category": "Corpo Humano", "title": "Por que sentimos sono depois de comer?", "summary": "Digestão, hormonas e ritmo circadiano ajudam a explicar a sonolência após as refeições.", "author": "Equipa Educadicas", "date": "6 Setembro 2026", "read": "4 min", "tone": "brain"},
    {"slug": "plantas-medicinais-nampula", "category": "Plantas Medicinais", "title": "O conhecimento tradicional das plantas medicinais de Nampula", "summary": "O encontro entre saber comunitário, conservação da biodiversidade e investigação científica.", "author": "Mergior Goriate", "date": "4 Setembro 2026", "read": "8 min", "tone": "leaf"},
    {"slug": "valor-de-p", "category": "Bioestatística", "title": "Como interpretar o valor de p sem cometer erros", "summary": "O que este indicador estatístico diz — e o que ele não pode provar — numa investigação.", "author": "Equipa Educadicas", "date": "2 Setembro 2026", "read": "5 min", "tone": "stats"},
    {"slug": "seguranca-alimentar", "category": "Saúde Pública", "title": "Mulheres e segurança alimentar nas comunidades rurais", "summary": "Produção, gestão doméstica e educação nutricional como pilares da resiliência familiar.", "author": "Mergior Goriate", "date": "30 Agosto 2026", "read": "9 min", "tone": "food"},
]

CATEGORIES = ["Biologia", "Microbiologia", "Saúde", "Ambiente", "Bioestatística", "Educação"]


@app.context_processor
def globals_for_templates():
    return {"categories": CATEGORIES, "year": date.today().year}


@app.get("/")
def home():
    return render_template("index.html", articles=ARTICLES)


@app.get("/artigos")
def articles():
    query = request.args.get("q", "").strip().lower()
    results = ARTICLES
    if query:
        results = [a for a in ARTICLES if query in f"{a['title']} {a['summary']} {a['category']}".lower()]
    return render_template("articles.html", articles=results, query=query)


@app.get("/artigo/<slug>")
def article(slug):
    item = next((a for a in ARTICLES if a["slug"] == slug), None)
    if not item:
        abort(404)
    return render_template("article.html", article=item)


@app.get("/sobre")
def about():
    return render_template("page.html", title="Sobre o Educadicas", eyebrow="Quem somos", body=[
        "O Educadicas é uma plataforma moçambicana de divulgação científica criada para tornar a Biologia e outras áreas da ciência mais claras, úteis e próximas da realidade dos estudantes.",
        "Fundado por Mergior Goriate, estudante de Ensino de Biologia, o projecto valoriza o rigor das fontes, a linguagem acessível e os exemplos ligados à saúde, ao ambiente, à agricultura e às comunidades de Moçambique."
    ])


@app.get("/politica-editorial")
def editorial():
    return render_template("page.html", title="Política Editorial", eyebrow="Transparência", body=[
        "Os conteúdos são preparados com base em literatura científica e fontes institucionais credíveis. Diferenciamos evidência, hipótese e opinião, e indicamos referências sempre que necessário.",
        "Erros identificados são corrigidos com transparência. Conteúdos sobre saúde têm finalidade educativa e não substituem a avaliação de um profissional qualificado."
    ])


@app.get("/acessibilidade")
def accessibility():
    return render_template("page.html", title="Declaração de Acessibilidade", eyebrow="Acesso para todos", body=[
        "Trabalhamos para que o Educadicas seja utilizável por pessoas com diferentes capacidades, dispositivos e velocidades de ligação.",
        "O site oferece navegação por teclado, contraste elevado, estrutura semântica, texto ampliável e preferência por movimento reduzido. Sugestões de melhoria são bem-vindas."
    ])


if __name__ == "__main__":
    app.run(debug=True)
