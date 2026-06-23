# 💊 Bulário IA — Passo a Passo Completo

Tira foto de um remédio → IA identifica → busca no bulário → explica em linguagem simples.

---

## 🗂️ Estrutura do projeto

```
bulario-ia/
├── app.py              ← Interface principal (Streamlit)
├── baixar_bulas.py     ← Popula a base de remédios
├── requirements.txt    ← Dependências
├── src/
│   └── rag.py          ← Lógica do RAG (busca vetorial)
└── data/
    ├── pdfs/           ← Bulários em .txt ou .pdf
    └── chroma_db/      ← Banco vetorial (gerado automaticamente)
```

---

## ✅ Passo 1 — Pré-requisitos

- Python 3.10 ou superior instalado
- Conta Google (para a API gratuita do Gemini)

Verifique sua versão:
```bash
python --version
```

---

## ✅ Passo 2 — Criar ambiente virtual

```bash
# Entrar na pasta do projeto
cd bulario-ia

# Criar ambiente virtual
python -m venv venv

# Ativar (Windows)
venv\Scripts\activate

# Ativar (Mac/Linux)
source venv/bin/activate
```

---

## ✅ Passo 3 — Instalar dependências

```bash
pip install -r requirements.txt
```

> ⏳ Pode demorar 2-3 minutos na primeira vez.

---

## ✅ Passo 4 — Obter chave gratuita do Gemini

1. Acesse: https://aistudio.google.com/app/apikey
2. Clique em **"Create API Key"**
3. Copie a chave gerada (começa com `AIza...`)

> A API do Gemini 1.5 Flash é **100% gratuita** com limite generoso.

---

## ✅ Passo 5 — Configurar a chave

Crie um arquivo `.env` na raiz do projeto:
```
GEMINI_API_KEY=AIzaSua_Chave_Aqui
```

**Ou** defina como variável de ambiente:
```bash
# Windows
set GEMINI_API_KEY=AIzaSua_Chave_Aqui

# Mac/Linux
export GEMINI_API_KEY=AIzaSua_Chave_Aqui
```

> Se não configurar, o app pedirá a chave na interface ao abrir.

---

## ✅ Passo 6 — Popular a base de remédios

```bash
python baixar_bulas.py
```

Isso cria os bulários de: **Nimesulida, Amoxicilina, Dipirona, Paracetamol, Ibuprofeno**

Saída esperada:
```
📥 Salvando bulários de medicamentos comuns...
  ✅ nimesulida.txt
  ✅ amoxicilina.txt
  ✅ dipirona.txt
  ✅ paracetamol.txt
  ✅ ibuprofeno.txt
✅ 5 bulários salvos em data/pdfs
```

> Para adicionar mais remédios: crie um `.txt` em `data/pdfs/` com as informações do medicamento
> e delete a pasta `data/chroma_db/` para o banco ser recriado.

---

## ✅ Passo 7 — Rodar o app

```bash
streamlit run app.py
```

O navegador abrirá automaticamente em `http://localhost:8501`

---

## 🎮 Como usar na demo

1. Abra o app no navegador
2. Cole a API Key (se não configurou no .env)
3. Clique em **"Abrir câmera"** ou faça upload de uma foto
4. Aponte para qualquer embalagem de remédio
5. Digite uma pergunta (ou deixe em branco para análise geral)
6. Clique em **"Analisar medicamento"**

### 💡 Perguntas que funcionam bem na demo:
- *"Pra que serve?"*
- *"Qual a dose para adulto?"*
- *"Pode tomar com estômago vazio?"*
- *"Tem alguma contraindicação importante?"*
- *"Pode tomar com álcool?"*
- *"Posso dar para criança?"*

---

## 🔧 Adicionar novos remédios

1. Crie um arquivo `novoremedio.txt` em `data/pdfs/` com o conteúdo do bulário
2. **Delete** a pasta `data/chroma_db/` (banco precisa ser recriado)
3. Reinicie o app

**Fontes gratuitas de bulários:**
- https://bulario.anvisa.gov.br (busca por nome)
- https://www.bulas.med.br
- Bula impressa na caixa (você mesmo digita os pontos principais)

---

## ❓ Problemas comuns

| Erro | Solução |
|------|---------|
| `ModuleNotFoundError` | Execute `pip install -r requirements.txt` novamente |
| `Invalid API Key` | Verifique se copiou a chave completa |
| Câmera não abre | Use o upload de imagem como alternativa |
| App lento na primeira vez | Normal — está criando o banco vetorial |
| `chroma_db` com erro | Delete a pasta `data/chroma_db/` e reinicie |

---

## 🏗️ Como funciona (para explicar na apresentação)

```
📸 Foto
  │
  ▼
[Gemini Vision] ──── identifica o nome do remédio
  │
  ▼
[ChromaDB RAG] ──── busca informações no bulário
  │
  ▼
[Gemini LLM] ──── combina tudo e responde em linguagem simples
  │
  ▼
💬 Resposta clara para o usuário
```

**Conceitos técnicos envolvidos:**
- **Multimodal:** modelo recebe imagem + texto como entrada
- **RAG (Retrieval-Augmented Generation):** ao invés de depender só do treinamento da LLM, buscamos informações reais do bulário antes de responder
- **Embeddings:** texto convertido em vetores para busca semântica
- **ChromaDB:** banco de dados vetorial local (sem custo)
