from fastapi import FastAPI, File, UploadFile, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from google import genai
from google.genai import types
from PIL import Image
import io
import os
from dotenv import load_dotenv
from src.rag import carregar_rag, consultar_rag
from src.anvisa_scraper import buscar_info_remedio

load_dotenv()

app = FastAPI()

api_key = os.getenv("GEMINI_API_KEY", "")
client = genai.Client(api_key=api_key)
db = carregar_rag()

def gerar_conteudo(contents):
    modelos = ["gemini-2.5-flash", "gemini-2.5-flash-lite"]
    for modelo in modelos:
        try:
            return client.models.generate_content(model=modelo, contents=contents)
        except Exception as e:
            if any(x in str(e) for x in ["503", "429", "UNAVAILABLE", "EXHAUSTED", "404"]):
                continue
            raise e
    raise Exception("Todos os modelos indisponíveis. Tente em alguns minutos.")

def extrair_texto(resposta) -> str:
    """Extrai o texto da resposta do Gemini independente do formato."""
    try:
        if isinstance(resposta.text, str):
            return resposta.text
    except Exception:
        pass
    try:
        return resposta.candidates[0].content.parts[0].text
    except Exception:
        pass
    try:
        partes = resposta.candidates[0].content.parts
        return "".join(p.text for p in partes if hasattr(p, "text"))
    except Exception:
        return "Não foi possível extrair a resposta."

@app.get("/", response_class=HTMLResponse)
async def index():
    with open("static/index.html", encoding="utf-8") as f:
        return f.read()

@app.post("/analisar")
async def analisar(
    foto: UploadFile = File(...),
    pergunta: str = Form("")
):
    try:
        img_bytes = await foto.read()
        img_pil = Image.open(io.BytesIO(img_bytes))
        buf = io.BytesIO()
        img_pil.save(buf, format="PNG")
        buf.seek(0)

        if not pergunta.strip():
            pergunta = "Para que serve este medicamento? Qual a dose recomendada e as principais contraindicações?"

        # 1) Identificar remédio pela imagem
        resp_ocr = gerar_conteudo([
            types.Part.from_bytes(data=buf.getvalue(), mime_type="image/png"),
            "Você é especialista em identificar medicamentos. "
            "Extraia SOMENTE o nome comercial e/ou princípio ativo do medicamento na imagem. "
            "Responda apenas com o nome, sem explicações adicionais."
        ])
        nome_remedio = extrair_texto(resp_ocr).strip()

        # 2) Buscar no RAG local
        contexto_rag = consultar_rag(db, nome_remedio + " " + pergunta)
        fonte = "local"

        rag_relevante = (
            contexto_rag and
            "não encontrad" not in contexto_rag.lower() and
            "não carregad" not in contexto_rag.lower() and
            any(palavra.lower() in contexto_rag.lower() for palavra in nome_remedio.split())
        )

        if not rag_relevante:
            contexto_anvisa = buscar_info_remedio(nome_remedio)
            if contexto_anvisa:
                contexto_rag = contexto_anvisa
                fonte = "anvisa"
            else:
                contexto_rag = ""
                fonte = "llm"

        fonte_descricao = {
            "local": "Base de dados local (bulários pré-carregados no sistema)",
            "anvisa": "API pública do Bulário Eletrônico da ANVISA (anvisa.gov.br)",
            "llm": "Conhecimento do modelo de linguagem Gemini"
        }[fonte]

        instrucao_contexto = (
            "Não foram encontradas informações nas bases de dados locais nem na ANVISA. "
            "Use seu conhecimento farmacológico completo para responder com precisão e detalhes."
            if fonte == "llm"
            else f"Informações encontradas:\n{contexto_rag}"
        )

        # 3) Gerar resposta final
        prompt = f"""Você é um farmacêutico virtual que explica medicamentos em linguagem simples e acessível.

Medicamento identificado na imagem: {nome_remedio}

FONTE DAS INFORMAÇÕES: {fonte_descricao}

{instrucao_contexto}

Pergunta do usuário: {pergunta}

Responda seguindo EXATAMENTE este formato:

## 💊 {nome_remedio}

**📂 Fonte das informações:** {fonte_descricao}

---

[Responda a pergunta aqui de forma clara, organizada e humanizada. Use bullet points ao listar informações.]

---

> ⚠️ *Estas informações foram obtidas de {fonte_descricao} e têm caráter informativo. Consulte sempre um médico ou farmacêutico antes de usar qualquer medicamento.*
"""

        resposta = gerar_conteudo([prompt])
        texto_resposta = extrair_texto(resposta)

        return JSONResponse({
            "nome": nome_remedio,
            "fonte": fonte,
            "fonte_descricao": fonte_descricao,
            "ferramentas": [
                "buscar_bulario_local" if fonte == "local" else
                "buscar_anvisa" if fonte == "anvisa" else
                "buscar_web"
            ],
            "resposta": texto_resposta
        })

    except Exception as e:
        return JSONResponse({"erro": str(e)}, status_code=500)

app.mount("/static", StaticFiles(directory="static"), name="static")