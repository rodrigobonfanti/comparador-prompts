import streamlit as st
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

if "historico" not in st.session_state:
    st.session_state.historico = []

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

* { font-family: 'DM Sans', sans-serif; }

.stApp {
    background-color: #0a0a0f;
    color: #e8e8f0;
}

h1, h2, h3 {
    font-family: 'Space Mono', monospace !important;
    color: #e8e8f0 !important;
}

.header-container {
    border-bottom: 1px solid #1e1e2e;
    padding-bottom: 1.5rem;
    margin-bottom: 2rem;
}

.header-tag {
    display: inline-block;
    background: #1a1a2e;
    border: 1px solid #7c3aed;
    color: #a78bfa;
    font-family: 'Space Mono', monospace;
    font-size: 11px;
    padding: 4px 10px;
    border-radius: 4px;
    margin-bottom: 12px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.prompt-label {
    font-family: 'Space Mono', monospace;
    font-size: 11px;
    color: #7c3aed;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.prompt-text {
    background: #1a1a2e;
    border-radius: 8px;
    padding: 12px;
    font-size: 13px;
    color: #a78bfa;
    margin-bottom: 1rem;
    font-style: italic;
}

.token-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #1a1a2e;
    border: 1px solid #2d2d4e;
    border-radius: 20px;
    padding: 4px 12px;
    font-family: 'Space Mono', monospace;
    font-size: 11px;
    color: #7c3aed;
    margin-top: 1rem;
}

.divider {
    border: none;
    border-top: 1px solid #1e1e2e;
    margin: 2rem 0;
}

.stTextArea textarea {
    background-color: #0f0f1a !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 8px !important;
    color: #e8e8f0 !important;
    font-family: 'DM Sans', sans-serif !important;
}

.stTextArea textarea:focus {
    border-color: #7c3aed !important;
    box-shadow: 0 0 0 1px #7c3aed !important;
}

.stButton button {
    background: #7c3aed !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.6rem 2rem !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 13px !important;
    letter-spacing: 1px !important;
    transition: background 0.2s !important;
    width: 100% !important;
}

.stButton button:hover {
    background: #6d28d9 !important;
}

.streamlit-expanderHeader {
    background: #0f0f1a !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 8px !important;
    color: #e8e8f0 !important;
}

label {
    color: #9090a8 !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}

::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0a0f; }
::-webkit-scrollbar-thumb { background: #1e1e2e; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

MODEL = "gemini-2.5-flash"

st.markdown(f"""
<div class="header-container">
    <div class="header-tag">⚡ AI Engineering Tool</div>
    <h1 style="font-size: 2rem; margin: 0;">Comparador de Prompts</h1>
    <p style="color: #9090a8; margin-top: 8px; font-size: 15px;">
        Teste múltiplas versões de prompt e descubra qual performa melhor.
    </p>
    <div style="margin-top: 12px;">
        <span style="
            display: inline-flex; align-items: center; gap: 6px;
            background: #1a1a2e; border: 1px solid #2d2d4e;
            border-radius: 20px; padding: 4px 14px;
            font-family: 'Space Mono', monospace; font-size: 11px; color: #a78bfa;
        ">🤖 {MODEL}</span>
        <span style="
            display: inline-flex; align-items: center; gap: 6px;
            background: #0f2a1a; border: 1px solid #166534;
            border-radius: 20px; padding: 4px 14px; margin-left: 8px;
            font-family: 'Space Mono', monospace; font-size: 11px; color: #4ade80;
        ">● online</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("#### Tarefa")
tarefa = st.text_area(
    "Tarefa",
    placeholder="Ex: Resuma o texto abaixo de forma clara e objetiva...",
    height=120,
    label_visibility="collapsed"
)

st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

st.markdown("#### Versões de Prompt")
st.markdown("<p style='color: #9090a8; font-size: 13px; margin-bottom: 1rem;'>Escreva até 3 variações de instrução para comparar os resultados.</p>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("<div class='prompt-label'>Prompt 01</div>", unsafe_allow_html=True)
    prompt1 = st.text_area("p1", key="p1", height=120, label_visibility="collapsed", placeholder="Ex: Resuma em 2 frases simples.")
with col2:
    st.markdown("<div class='prompt-label'>Prompt 02</div>", unsafe_allow_html=True)
    prompt2 = st.text_area("p2", key="p2", height=120, label_visibility="collapsed", placeholder="Ex: Resuma como notícia de jornal.")
with col3:
    st.markdown("<div class='prompt-label'>Prompt 03</div>", unsafe_allow_html=True)
    prompt3 = st.text_area("p3", key="p3", height=120, label_visibility="collapsed", placeholder="Ex: Resuma em bullet points.")

st.markdown("<br>", unsafe_allow_html=True)

if st.button("▶ Comparar Prompts"):
    if not tarefa:
        st.error("⚠️ Digite a tarefa antes de comparar.")
    else:
        prompts = [p for p in [prompt1, prompt2, prompt3] if p.strip()]
        if not prompts:
            st.error("⚠️ Digite pelo menos um prompt.")
        else:
            st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
            st.markdown("#### Resultados")

            cols = st.columns(len(prompts))
            resultados = []

            for i, (col, prompt) in enumerate(zip(cols, prompts)):
                with col:
                    st.markdown(f"<div class='prompt-label'>Prompt 0{i+1}</div>", unsafe_allow_html=True)
                    st.markdown(f"<div class='prompt-text'>{prompt}</div>", unsafe_allow_html=True)
                    with st.spinner("Gerando..."):
                        try:
                            resposta = client.models.generate_content(
                                model=MODEL,
                                contents=tarefa + "\n\n" + prompt
                            )
                            tokens = resposta.usage_metadata.total_token_count
                            st.write(resposta.text)
                            st.markdown(f"<div class='token-badge'>🔢 {tokens} tokens</div>", unsafe_allow_html=True)
                            resultados.append({
                                "prompt": prompt,
                                "resposta": resposta.text,
                                "tokens": tokens
                            })
                        except Exception:
                            st.error("Servidor sobrecarregado. Tente novamente em alguns segundos.")

            if resultados:
                st.session_state.historico.append({
                    "tarefa": tarefa,
                    "resultados": resultados
                })
                st.success("✅ Comparação salva no histórico.")

if st.session_state.historico:
    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    st.markdown("#### 📋 Histórico da Sessão")
    st.markdown(f"<p style='color: #9090a8; font-size: 13px;'>{len(st.session_state.historico)} comparação(ões) realizadas</p>", unsafe_allow_html=True)

    for i, item in enumerate(reversed(st.session_state.historico)):
        with st.expander(f"#{len(st.session_state.historico) - i} — {item['tarefa'][:60]}..."):
            for j, r in enumerate(item["resultados"]):
                st.markdown(f"<div class='prompt-label'>Prompt 0{j+1}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='prompt-text'>{r['prompt']}</div>", unsafe_allow_html=True)
                st.write(r["resposta"])
                st.markdown(f"<div class='token-badge'>🔢 {r['tokens']} tokens</div>", unsafe_allow_html=True)
                if j < len(item["resultados"]) - 1:
                    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
