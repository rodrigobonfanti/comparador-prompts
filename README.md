# ⚡ Comparador de Prompts

Uma ferramenta de AI Engineering para testar e comparar múltiplas versões de prompts lado a lado, com contagem de tokens e histórico de sessão.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red?style=flat-square)
![Gemini](https://img.shields.io/badge/Gemini-2.5%20Flash-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow?style=flat-square)

---

## 🎯 Sobre o projeto

Prompt engineering é uma das habilidades mais valorizadas em AI Engineering — mas testar prompts manualmente, um por vez, é lento e impreciso.

O **Comparador de Prompts** resolve isso permitindo que você envie até 3 versões de prompt para a mesma tarefa simultaneamente e compare os resultados em tempo real, incluindo consumo de tokens de cada variação.

---

## ✨ Funcionalidades

- **Comparação lado a lado** — até 3 prompts testados simultaneamente
- **Contagem de tokens** — visualize o custo de cada prompt
- **Histórico da sessão** — consulte comparações anteriores sem perder o progresso
- **Interface dark** — design profissional focado em produtividade

---

## 🛠️ Tecnologias

- [Python 3.10+](https://python.org)
- [Streamlit](https://streamlit.io) — interface web
- [Google Gemini 2.5 Flash](https://aistudio.google.com) — modelo de linguagem
- [google-genai](https://pypi.org/project/google-genai/) — SDK oficial do Google
- [python-dotenv](https://pypi.org/project/python-dotenv/) — gerenciamento de variáveis de ambiente

---

## 🚀 Como rodar localmente

### 1. Clone o repositório
```bash
git clone https://github.com/rodrigobonfanti/comparador-prompts.git
cd comparador-prompts
```

### 2. Instale as dependências
```bash
pip install streamlit google-genai python-dotenv
```

### 3. Configure sua API key

Crie um arquivo `.env` na raiz do projeto:
```
GEMINI_API_KEY=sua-chave-aqui
```

> Obtenha sua API key gratuita em [aistudio.google.com](https://aistudio.google.com)

### 4. Rode o app
```bash
streamlit run app.py
```

O app abrirá automaticamente no navegador em `http://localhost:8501`

---

## 📖 Como usar

1. **Descreva a tarefa** — cole o texto ou instrução que você quer processar
2. **Escreva os prompts** — crie até 3 variações de instrução
3. **Compare** — clique em "Comparar Prompts" e veja os resultados lado a lado
4. **Analise** — observe as diferenças de output e consumo de tokens
5. **Consulte o histórico** — todas as comparações da sessão ficam salvas abaixo

### Exemplo prático

**Tarefa:**
> O Brasil é o maior país da América do Sul, com 8,5 milhões de km² e 215 milhões de habitantes.

| Prompt | Instrução | Resultado esperado |
|--------|-----------|-------------------|
| 01 | Resuma em 2 frases simples. | Resumo direto e curto |
| 02 | Resuma como notícia de jornal. | Tom jornalístico |
| 03 | Resuma em bullet points com os dados. | Lista estruturada |

---

## 📁 Estrutura do projeto

```
comparador-prompts/
├── app.py              # Aplicação principal
├── test.py             # Script de teste da API
├── .env                # API key (não commitado)
├── .gitignore          # Arquivos ignorados pelo Git
└── README.md           # Este arquivo
```

---

## 🔐 Segurança

O arquivo `.env` contendo sua API key **nunca é enviado ao GitHub** — está listado no `.gitignore`. Ao fazer deploy no Streamlit Cloud, configure a chave em **Settings → Secrets**.

---

## 📌 Próximas melhorias

- [ ] Avaliação de respostas com 👍 👎
- [ ] Export dos resultados em PDF
- [ ] Suporte a múltiplos modelos de IA
- [ ] Métricas avançadas de comparação

---

## 👤 Autor

**Rodrigo Bonfanti**
- GitHub: [@rodrigobonfanti](https://github.com/rodrigobonfanti)
- LinkedIn: [linkedin.com/in/rodrigobonfanti](https://linkedin.com/in/rodrigobonfanti)

---

> Projeto desenvolvido como parte do portfólio de AI Engineering.
