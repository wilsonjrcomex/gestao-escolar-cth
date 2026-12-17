import streamlit as st
import pandas as pd
import plotly.express as px
import json

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(
    page_title="CTH - Gestão Escolar & Resultado Final 2026",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- LOGO EMBUTIDA EM BASE64 (mantenha o texto original do seu arquivo) ---
LOGO_B64 = "COLE_AQUI_O_SEU_LOGO_B64_ORIGINAL"

# --- LISTAS OFICIAIS DE INCLUSÃO E EXCEÇÕES CADASTRAIS ---
ALUNOS_ATENDIMENTO_ADAPTADO = [
    'DAVI LUCCA ALENCAR GARZON', 'LUARA TAYLA BARBOSA DA SILVA', 'NICOLY MESQUITA CANDIDO JANUARIO',
    'PEDRO IGOR LIMA DOS SANTOS', 'PEDRO LUCAS LIMA DOS SANTOS', 'SAMILA KEULY DA SILVA MARTINS',
    'BIANCA SOUSA MAIA', 'DAVI DA SILVA LIMA', 'DAVI MENDES FURTADO',
    'FRANCISCO MIKAEL VIEIRA DA SILVA', 'ISAAC NICOLAS DA SILVA LOPES', 'JOAO DAVI LIMA RODRIGUES',
    'MARIA EDUARDA LIMA MARTINS', 'ANGEL YURI DOS SANTOS FERREIRA', 'BEATRIZ ROMCY GONÇALVES RIBEIRO',
    'CAIO GABRIEL CAVALCANTE DE OLIVEIRA', 'FELIPE WILLIAM ALVES MATIAS', 'LUDISON RIAN BARBOSA DA SILVA',
    'MARIA EDUARDA VITORIA CANDIDO', 'ARTHUR JHONATAS SOUZA RODRIGUES', 'JOAO PEDRO SILVA TEIXEIRA',
    'JOAO GABRIEL LIMA MAIA', 'MIGUEL ANGELO RODRIGUES SIQUEIRA', 'NICOLAS DOURADO LIMA',
    'DAVI VIEIRA NERY', 'ANTONIO LUCAS BARBOSA DA SILVA', 'BERNARDO SANTOS SILVA',
    'BENICIO SANTOS SILVA', 'TIFFANE SOFIA DA SILVA CRISTINO'
]

ALUNOS_PARECER_DESCRITIVO = [
    'DAVI LUCCA ALENCAR GARZON',
    'LUARA TAYLA BARBOSA DA SILVA',
    'LUDISON RIAN BARBOSA DA SILVA'
]

ALUNOS_APROVADO_RELATORIO_ANUAL = [
    'ANTONIO LUCAS BARBOSA DA SILVA'
]

ALUNOS_MATRICULA_CANCELADA = [
    'NICOLY MESQUITA CANDIDO JANUARIO',
    'JULYA KÉSSYA LIMA NOGUEIRA',
    'MARIA EDUARDA VITORIA CANDIDO'
]

# --- CSS ESTILIZADO E PALETA CTH 20 ANOS ---
st.markdown("""
<style>
    .main-header { display: flex; align-items: center; gap: 20px; margin-bottom: 25px; background: linear-gradient(135deg, #0033CC 0%, #1E3A8A 100%); padding: 20px 25px; border-radius: 12px; color: white; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); }
    .main-title { font-size: 2.2rem; font-weight: 800; margin: 0; color: #FFFFFF; }
    .sub-title { font-size: 1.05rem; color: #E0E7FF; margin-top: 4px; font-weight: 400; }
    .stMetric { background-color: #F8FAFC; padding: 14px; border-radius: 10px; border: 1px solid #E2E8F0; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }
    .badge-adaptado { background-color: #FEF3C7; color: #92400E; padding: 4px 10px; border-radius: 20px; font-weight: 600; font-size: 0.85rem; border: 1px solid #FCD34D; display: inline-block; }
    .badge-descritivo { background-color: #EDE9FE; color: #5B21B6; padding: 4px 10px; border-radius: 20px; font-weight: 600; font-size: 0.85rem; border: 1px solid #C4B5FD; display: inline-block; }
    .badge-relatorio-anual { background-color: #D1FAE5; color: #065F46; padding: 4px 10px; border-radius: 20px; font-weight: 600; font-size: 0.85rem; border: 1px solid #6EE7B7; display: inline-block; }
    .badge-cancelada { background-color: #FEE2E2; color: #991B1B; padding: 4px 10px; border-radius: 20px; font-weight: 600; font-size: 0.85rem; border: 1px solid #FCA5A5; display: inline-block; }
    .badge-convencional { background-color: #E0F2FE; color: #075985; padding: 4px 10px; border-radius: 20px; font-weight: 600; font-size: 0.85rem; border: 1px solid #BAE6FD; display: inline-block; }
</style>
""", unsafe_allow_html=True)

# --- CABEÇALHO PRINCIPAL ---
st.markdown(f"""
<div class="main-header">
    <img src="data:image/png;base64,{LOGO_B64}" width="90" style="filter: drop-shadow(0px 2px 4px rgba(0,0,0,0.3));">
    <div>
        <div class="main-title">Colégio Teixeira Holanda — CTH 20 Anos</div>
        <div class="sub-title">Relatório Final Consolidado 2026 — Pós-Recuperação Final & Conselho de Classe</div>
    </div>
</div>
""", unsafe_allow_html=True)


# --- CARREGAMENTO E TRATAMENTO DE DADOS ---
@st.cache_data
def load_full_data():
    # Mantenha aqui o raw_json completo do seu arquivo original
    raw_json = """[]"""

    # Substitui NaN inválido em JSON puro por null antes do parse
    raw_json_limpo = raw_json.replace(": NaN", ": null")
    data = json.loads(raw_json_limpo)
    df = pd.DataFrame(data)

    if df.empty:
        return df

    # Garante que todas as colunas numéricas sejam float (evita erros de texto/NaN)
    cols_num = [
        "media_1", "rp_1", "final_1",
        "media_2", "rp_2", "final_2",
        "media_3", "rp_3", "final_3",
        "media_4", "rp_4", "final_4",
        "total_pontos", "media_final", "recup_final"
    ]
    for c in cols_num:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")

    # Flags auxiliares
    df["inclusao"] = df["aluno"].isin(ALUNOS_ATENDIMENTO_ADAPTADO)
    df["parecer_descritivo"] = df["aluno"].isin(ALUNOS_PARECER_DESCRITIVO)
    df["matricula_cancelada"] = df["aluno"].isin(ALUNOS_MATRICULA_CANCELADA)
    df["aprovado_relatorio_anual"] = df["aluno"].isin(ALUNOS_APROVADO_RELATORIO_ANUAL)

    return df


df = load_full_data()

if df.empty:
    st.warning("Cole o conteúdo da variável `raw_json` do seu arquivo original para carregar os dados.")
    st.stop()

# --- BARRA LATERAL (FILTROS) ---
with st.sidebar:
    st.markdown(
        f"""
        <div style="text-align:center; margin-bottom:10px;">
            <img src="data:image/png;base64,{LOGO_B64}" width="110"><br>
            <strong style="color:#0033CC; font-size:1.05rem;">PAINEL FINAL 2026</strong><br>
            <span style="color:#64748B; font-size:0.85rem;">Pós-Recuperação Final</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    turmas_disponiveis = ["Todas as Turmas"] + sorted(df["turma"].dropna().unique().tolist())
    turma_sel = st.selectbox("Filtrar por Turma", turmas_disponiveis)

    modalidade_sel = st.radio(
        "Modalidade de Avaliação Pedagógica",
        [
            "Todos os Estudantes",
            "Apenas Avaliação Adaptada (Inclusão)",
            "Apenas Avaliação Convencional"
        ]
    )

    st.markdown("---")
    periodo_sel = st.selectbox(
        "Filtrar por Período",
        [
            "Consolidado (Final)",
            "1ª Etapa",
            "2ª Etapa",
            "3ª Etapa",
            "4ª Etapa"
        ]
    )

# Mapeamento seguro de período para coluna real do JSON
# (media_4 e final_4 estão null no JSON, então o Consolidado/4ª Etapa usam media_final)
MAPA_PERIODO = {
    "Consolidado (Final)": "media_final",
    "1ª Etapa": "final_1",
    "2ª Etapa": "final_2",
    "3ª Etapa": "final_3",
    "4ª Etapa": "media_final",
}
col_periodo = MAPA_PERIODO[periodo_sel]

# --- APLICAÇÃO DOS FILTROS ---
df_filtrado = df.copy()
if turma_sel != "Todas as Turmas":
    df_filtrado = df_filtrado[df_filtrado["turma"] == turma_sel]

if modalidade_sel == "Apenas Avaliação Adaptada (Inclusão)":
    df_filtrado = df_filtrado[df_filtrado["inclusao"]]
elif modalidade_sel == "Apenas Avaliação Convencional":
    df_filtrado = df_filtrado[~df_filtrado["inclusao"]]

df_ativos = df_filtrado[~df_filtrado["matricula_cancelada"]].copy()
df_cancelados = df_filtrado[df_filtrado["matricula_cancelada"]].copy()

# Agrupamento por estudante ativo para KPIs executivos
if not df_ativos.empty:
    resumo_alunos = df_ativos.groupby(["aluno", "turma"], as_index=False).agg(
        media_periodo=(col_periodo, "mean"),
        media_1_aluno=("final_1", "mean"),
        media_final_aluno=("media_final", "mean"),
        tem_reprovacao=("resultado_final", lambda s: s.astype(str).str.contains("REPROVADO", case=False, na=False).any()),
        inclusao=("inclusao", "first")
    )
    total_ativos = len(resumo_alunos)
    qtd_conselho = int(resumo_alunos["tem_reprovacao"].sum())
    qtd_aprovados = total_ativos - qtd_conselho
    pct_aprov = (qtd_aprovados / total_ativos * 100) if total_ativos > 0 else 0.0
    pct_conselho = (qtd_conselho / total_ativos * 100) if total_ativos > 0 else 0.0
else:
    resumo_alunos = pd.DataFrame()
    total_ativos = qtd_aprovados = qtd_conselho = 0
    pct_aprov = pct_conselho = 0.0

qtd_cancelados = df_cancelados["aluno"].nunique()
qtd_rf_realizados = int(df_ativos["recup_final"].notna().sum()) if "recup_final" in df_ativos.columns else 0
qtd_rf_recuperados = int(
    df_ativos[df_ativos["recup_final"].notna() & df_ativos["resultado_final"].astype(str).str.contains("APROVADO", case=False, na=False)].shape[0]
) if "recup_final" in df_ativos.columns else 0

media_periodo_val = df_ativos[col_periodo].mean()
media_1_val = df_ativos["final_1"].mean()

# --- ABAS DO PAINEL ---
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "📊 Resumo Final Executivo",
    "🎯 Diagnóstico por Turma",
    "⚠️ Conselho de Classe (Reprovados)",
    "🌟 Inclusão & Evasão",
    "📚 Disciplinas & Rec. Final",
    "🏆 Destaques do Ano"
])

# ==========================================================
# ABA 1: RESUMO FINAL EXECUTIVO
# ==========================================================
with tab1:
    st.subheader(f"📊 Resumo Final Consolidado — {periodo_sel} (2026)")

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("ESTUDANTES ATIVOS", f"{total_ativos}", f"{qtd_cancelados} canc. (fora da base)")
    c2.metric("APROVADOS (FINAL)", f"{qtd_aprovados}", f"{pct_aprov:.1f}% de aprovação")
    c3.metric("CONSELHO DE CLASSE", f"{qtd_conselho}", f"{pct_conselho:.1f}% c/ nota < 7,0", delta_color="inverse")

    # Card de Média corrigido (sem NaN)
    if pd.notna(media_periodo_val):
        if pd.notna(media_1_val) and col_periodo != "final_1":
            diff = media_periodo_val - media_1_val
            delta_label = f"{diff:+.2f} vs 1ª etapa"
        else:
            delta_label = "Base de referência" if col_periodo == "final_1" else "Média consolidada"
        c4.metric(f"MÉDIA ({periodo_sel.upper()})", f"{media_periodo_val:.2f}", delta_label)
    else:
        c4.metric(f"MÉDIA ({periodo_sel.upper()})", "—", "Sem notas lançadas")

    c5.metric("EXAMES RF REALIZADOS", f"{qtd_rf_realizados}", f"{qtd_rf_recuperados} recuperados")

    # Gráfico de evolução entre períodos
    st.markdown("---")
    evolucao = pd.DataFrame({
        "Período": ["1ª Etapa", "2ª Etapa", "3ª Etapa", "Média Final"],
        "Média": [
            df_ativos["final_1"].mean(),
            df_ativos["final_2"].mean(),
            df_ativos["final_3"].mean(),
            df_ativos["media_final"].mean()
        ]
    }).dropna(subset=["Média"])

    if not evolucao.empty:
        fig_evo = px.line(
            evolucao, x="Período", y="Média", markers=True,
            text=evolucao["Média"].map(lambda v: f"{v:.2f}"),
            title="Evolução da Média Geral por Período",
            color_discrete_sequence=["#0033CC"]
        )
        fig_evo.update_traces(textposition="top center")
        fig_evo.update_layout(yaxis_range=[0, 10.5], height=340)
        st.plotly_chart(fig_evo, use_container_width=True)

    # --- PARECER PEDAGÓGICO DINÂMICO POR PERÍODO ---
    st.markdown("---")
    st.subheader(f"📋 Parecer Pedagógico — {periodo_sel}")

    media_txt = f"{media_periodo_val:.2f}" if pd.notna(media_periodo_val) else "sem notas lançadas"
    pareceres = {
        "Consolidado (Final)": (
            f"No fechamento consolidado de 2026 ({turma_sel} | {modalidade_sel}), a média geral é **{media_txt}**. "
            f"Dos **{total_ativos}** estudantes ativos, **{qtd_aprovados} ({pct_aprov:.1f}%)** foram aprovados e "
            f"**{qtd_conselho} ({pct_conselho:.1f}%)** seguem para deliberação do Conselho de Classe após os **{qtd_rf_realizados}** exames de Recuperação Final."
        ),
        "1ª Etapa": (
            f"Na **1ª Etapa**, a média geral registrada para o recorte selecionado foi **{media_txt}**. "
            "Este período funciona como diagnóstico inicial das turmas e referência de comparação para a evolução ao longo do ano."
        ),
        "2ª Etapa": (
            f"Na **2ª Etapa**, a média geral foi **{media_txt}**. "
            "Período estratégico para acompanhamento de lacunas de aprendizagem e reforço nas disciplinas com maior uso de Recuperação Paralela."
        ),
        "3ª Etapa": (
            f"Na **3ª Etapa**, a média geral foi **{media_txt}**. "
            "Momento decisivo de intervenções pedagógicas direcionadas antes do fechamento anual e dos exames de Recuperação Final."
        ),
        "4ª Etapa": (
            f"Na **4ª Etapa / Fechamento**, como as colunas isoladas `media_4` e `final_4` constam vazias (`null`) na base original, "
            f"o painel exibe automaticamente a **média final consolidada ({media_txt})** para garantir consistência nos indicadores."
        ),
    }
    st.info(pareceres[periodo_sel])

# ==========================================================
# ABA 2: DIAGNÓSTICO POR TURMA
# ==========================================================
with tab2:
    st.subheader(f"🎯 Diagnóstico por Turma — {periodo_sel}")
    if not df_ativos.empty:
        diag = df_ativos.groupby("turma", as_index=False).agg(
            media=(col_periodo, "mean"),
            alunos=("aluno", "nunique")
        ).sort_values("media", ascending=False)
        fig_turma = px.bar(
            diag, x="turma", y="media", text=diag["media"].map(lambda v: f"{v:.2f}"),
            title=f"Média por Turma ({periodo_sel})",
            color="media", color_continuous_scale="Blues"
        )
        fig_turma.update_traces(textposition="outside")
        fig_turma.update_layout(yaxis_range=[0, 10.5])
        st.plotly_chart(fig_turma, use_container_width=True)
        st.dataframe(diag.rename(columns={"turma": "Turma", "media": "Média", "alunos": "Estudantes"}), use_container_width=True, hide_index=True)

# ==========================================================
# ABA 3: CONSELHO DE CLASSE (REPROVADOS)
# ==========================================================
with tab3:
    st.subheader("⚠️ Estudantes Encaminhados ao Conselho de Classe")
    df_rep = df_ativos[df_ativos["resultado_final"].astype(str).str.contains("REPROVADO", case=False, na=False)]
    if df_rep.empty:
        st.success("Nenhum estudante reprovado para o filtro selecionado.")
    else:
        st.dataframe(
            df_rep[["aluno", "turma", "disciplina", "final_1", "final_2", "final_3", "media_final", "recup_final", "resultado_final"]],
            use_container_width=True, hide_index=True
        )

# ==========================================================
# ABA 4: INCLUSÃO & EVASÃO
# ==========================================================
with tab4:
    st.subheader("🌟 Atendimento Adaptado (Inclusão) & Matrículas Canceladas")
    col_inc, col_ev = st.columns(2)
    with col_inc:
        st.markdown("**Estudantes com Atendimento Adaptado**")
        df_inc = df_ativos[df_ativos["inclusao"]][["aluno", "turma"]].drop_duplicates().sort_values(["turma", "aluno"])
        st.dataframe(df_inc, use_container_width=True, hide_index=True)
    with col_ev:
        st.markdown("**Matrículas Canceladas (fora da base ativa)**")
        df_canc = df_cancelados[["aluno", "turma"]].drop_duplicates().sort_values(["turma", "aluno"])
        st.dataframe(df_canc, use_container_width=True, hide_index=True)

# ==========================================================
# ABA 5: DISCIPLINAS & RECUPERAÇÃO FINAL
# ==========================================================
with tab5:
    st.subheader(f"📚 Desempenho por Disciplina — {periodo_sel}")
    if not df_ativos.empty:
        disc = df_ativos.groupby("disciplina", as_index=False).agg(
            media=(col_periodo, "mean"),
            qtd_rf=("recup_final", lambda s: s.notna().sum())
        ).sort_values("media", ascending=True)
        fig_disc = px.bar(
            disc, x="media", y="disciplina", orientation="h",
            text=disc["media"].map(lambda v: f"{v:.2f}"),
            title=f"Média por Disciplina ({periodo_sel})",
            color_discrete_sequence=["#1E3A8A"]
        )
        fig_disc.update_layout(xaxis_range=[0, 10.5], height=480)
        st.plotly_chart(fig_disc, use_container_width=True)
        st.dataframe(disc.rename(columns={"disciplina": "Disciplina", "media": "Média", "qtd_rf": "Exames RF"}), use_container_width=True, hide_index=True)

# ==========================================================
# ABA 6: DESTAQUES DO ANO
# ==========================================================
with tab6:
    st.subheader("🏆 Destaques do Ano (Maiores Médias Finais)")
    if not resumo_alunos.empty:
        top = resumo_alunos.sort_values("media_final_aluno", ascending=False).head(15)
        st.dataframe(
            top[["aluno", "turma", "media_final_aluno"]].rename(columns={
                "aluno": "Estudante", "turma": "Turma", "media_final_aluno": "Média Final"
            }),
            use_container_width=True, hide_index=True
        )
