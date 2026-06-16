#!/usr/bin/env python3
# ============================================================
#  sgf_mcp_server.py
#  Servidor MCP — Sistema de Gerenciamento de Fretes (SGF)
#
#  FERRAMENTA 1 (com IA):
#    gerar_documentacao_adr(adr_id)
#    → Usa Gemini para gerar documentação técnica expandida
#      de uma ADR específica do documento de arquitetura.
#
#  FERRAMENTA 2 (com IA):
#    validar_cobertura_adrs()
#    → Usa Gemini para analisar semanticamente se todos os
#      Requisitos Funcionais Essenciais do SGF possuem
#      cobertura adequada nas ADRs do documento.
#
#  Execução: python sgf_mcp_server.py
# ============================================================

import os
import google.generativeai as genai

from mcp.server.fastmcp import FastMCP
from dados_sgf import ADRS, REQUISITOS_FUNCIONAIS, REQUISITOS_NAO_FUNCIONAIS

# ── Instância do servidor MCP ────────────────────────────────
mcp = FastMCP("SGF Architecture Tools")

# ── Configuração do Gemini ───────────────────────────────────
# A chave de API deve estar na variável de ambiente GEMINI_API_KEY
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
modelo_ia = genai.GenerativeModel("gemini-3.1-flash-lite")


def chamar_ia(prompt: str) -> str:
    """Chama o Gemini e retorna o texto da resposta."""
    resposta = modelo_ia.generate_content(prompt)
    return resposta.text


# ============================================================
#  FERRAMENTA 1 — Gerador de Documentação Técnica de ADR
# ============================================================
@mcp.tool()
def gerar_documentacao_adr(adr_id: str) -> str:
    """
    Gera documentação técnica expandida de uma ADR do documento
    de arquitetura do SGF utilizando Inteligência Artificial (Gemini).

    Para cada ADR fornecida, a IA produz:
    - Explicação em linguagem acessível da decisão
    - Exemplos de código Django que seguem a decisão
    - Anti-padrões a evitar (violações comuns)
    - Checklist de implementação
    - Impacto nos módulos do SGF

    Relação com o documento: cobre todas as ADRs (ADR-01 a ADR-07)
    descritas no Documento de Arquitetura do SGF.

    Args:
        adr_id: Identificador da ADR (ex: 'ADR-01', 'ADR-03', 'ADR-07')

    Returns:
        Documentação técnica expandida gerada pela IA em texto formatado.
    """
    adr_id = adr_id.strip().upper()

    if adr_id not in ADRS:
        ids_validos = ", ".join(ADRS.keys())
        return (
            f"❌ ADR '{adr_id}' não encontrada no documento.\n"
            f"IDs válidos: {ids_validos}"
        )

    adr = ADRS[adr_id]

    prompt = f"""Você é um especialista em arquitetura de software Django.
Analise a seguinte ADR (Architecture Decision Record) do Sistema de Gerenciamento de Fretes (SGF),
um sistema web Django para gerenciar motoristas, veículos, fretes e pagamentos da empresa OPL Logística.

=== {adr_id}: {adr['titulo']} ===

CONTEXTO:
{adr['contexto']}

DECISÃO:
{adr['decisao']}

CONSEQUÊNCIAS POSITIVAS:
{chr(10).join(f'- {c}' for c in adr['consequencias_positivas'])}

CONSEQUÊNCIAS NEGATIVAS:
{chr(10).join(f'- {c}' for c in adr['consequencias_negativas'])}

REQUISITOS RELACIONADOS: {', '.join(adr['requisitos_relacionados'])}

Com base nessas informações, gere uma documentação técnica expandida contendo obrigatoriamente:

1. **Resumo em linguagem acessível** (2-3 frases simples explicando a decisão para um desenvolvedor júnior)

2. **Exemplo de código Django** (código Python/HTML real e funcional que demonstra como implementar
   corretamente esta decisão no contexto do SGF — use nomes de modelos reais como Motorista, Frete,
   Pagamento, TipoVeiculo)

3. **Anti-padrões a evitar** (2-3 exemplos de código ERRADO que violam esta ADR, com explicação do problema)

4. **Checklist de implementação** (lista de 4-5 itens para verificar antes de commitar código relacionado a esta ADR)

5. **Impacto nos módulos do SGF** (quais dos 7 módulos — Motoristas, Cartões, Veículos, TipoVeículo,
   Fretes, Pagamentos, Usuários — são mais afetados por esta decisão e por quê)

Seja específico para o contexto do SGF. Use formatação clara com títulos e blocos de código."""

    conteudo = chamar_ia(prompt)

    cabecalho = (
        f"{'='*60}\n"
        f"  DOCUMENTAÇÃO TÉCNICA EXPANDIDA\n"
        f"  {adr_id}: {adr['titulo']}\n"
        f"{'='*60}\n\n"
    )

    return cabecalho + conteudo


# ============================================================
#  FERRAMENTA 2 — Validador Semântico de Cobertura das ADRs
# ============================================================
@mcp.tool()
def validar_cobertura_adrs() -> str:
    """
    Valida semanticamente se todos os Requisitos Funcionais
    Essenciais do SGF possuem cobertura adequada nas ADRs do
    documento de arquitetura, utilizando Inteligência Artificial (Gemini).

    Diferentemente de uma simples busca por palavras-chave, a IA
    analisa o CONTEÚDO e a INTENÇÃO de cada ADR para determinar
    se um requisito está coberto, mesmo que não seja citado
    explicitamente por seu identificador.

    Gera relatório com:
    - RFs Essenciais com cobertura adequada ✅
    - RFs Essenciais com cobertura parcial ⚠️
    - RFs Essenciais sem cobertura (lacunas críticas) ❌
    - Recomendações para cobrir as lacunas

    Relação com o documento: analisa a cobertura entre os 28 RFs
    do documento de requisitos e as 7 ADRs do documento de arquitetura.

    Returns:
        Relatório de cobertura gerado pela IA em texto formatado.
    """
    # Montar descrição compacta de todas as ADRs
    adrs_texto = ""
    for adr_id, adr in ADRS.items():
        adrs_texto += (
            f"\n--- {adr_id}: {adr['titulo']} ---\n"
            f"Decisão: {adr['decisao']}\n"
            f"Requisitos explicitamente relacionados: {', '.join(adr['requisitos_relacionados'])}\n"
        )

    # RFs essenciais
    rfs_essenciais = {
        rf_id: dados
        for rf_id, dados in REQUISITOS_FUNCIONAIS.items()
        if dados["prioridade"] == "Essencial"
    }
    rfs_texto = "\n".join(
        f"- {rf_id}: {dados['descricao']} (Prioridade: {dados['prioridade']})"
        for rf_id, dados in rfs_essenciais.items()
    )

    # RNFs essenciais
    rnfs_essenciais = {
        rnf_id: dados
        for rnf_id, dados in REQUISITOS_NAO_FUNCIONAIS.items()
        if dados["prioridade"] == "Essencial"
    }
    rnfs_texto = "\n".join(
        f"- {rnf_id}: {dados['descricao']}"
        for rnf_id, dados in rnfs_essenciais.items()
    )

    prompt = f"""Você é um especialista em arquitetura de software e qualidade de documentação técnica.

Analise a cobertura arquitetural do Sistema de Gerenciamento de Fretes (SGF), um sistema web
Django para a empresa OPL Logística gerenciar motoristas, veículos, fretes e pagamentos.

=== ADRs DO DOCUMENTO DE ARQUITETURA ===
{adrs_texto}

=== REQUISITOS FUNCIONAIS ESSENCIAIS ===
{rfs_texto}

=== REQUISITOS NÃO FUNCIONAIS ESSENCIAIS ===
{rnfs_texto}

Sua tarefa é analisar SEMANTICAMENTE (não apenas por menção explícita de identificadores)
se cada Requisito Funcional Essencial possui cobertura adequada em pelo menos uma das ADRs.

Um RF está COBERTO se alguma ADR toma uma decisão arquitetural que, por sua natureza,
naturalmente endereça a implementação daquele requisito.

Exemplo: RF001 (Cadastrar Motorista) é coberto pela ADR-01 (MVT) porque o padrão MVT
define como qualquer operação CRUD será implementada, e pela ADR-04 (Forms) porque
validação de dados é necessária no cadastro.

Gere um relatório estruturado com:

## 1. RESUMO EXECUTIVO
(Total de RFs essenciais, quantos cobertos, parcialmente cobertos e sem cobertura)

## 2. RFs COM COBERTURA ADEQUADA ✅
(Liste os RFs com cobertura e cite qual(is) ADR(s) os cobrem e por quê)

## 3. RFs COM COBERTURA PARCIAL ⚠️
(RFs que têm alguma cobertura mas poderiam ser melhor endereçados)

## 4. LACUNAS CRÍTICAS ❌
(RFs essenciais sem nenhuma cobertura arquitetural identificada)

## 5. RECOMENDAÇÕES
(Para cada lacuna ou cobertura parcial, sugira se é necessária uma nova ADR
ou uma expansão de uma ADR existente, com proposta de título e decisão)

Seja preciso e objetivo. Use os identificadores reais (RF001, ADR-01, etc.)."""

    conteudo = chamar_ia(prompt)

    cabecalho = (
        f"{'='*60}\n"
        f"  RELATÓRIO DE COBERTURA SEMÂNTICA\n"
        f"  ADRs x Requisitos Funcionais Essenciais — SGF\n"
        f"{'='*60}\n\n"
    )

    return cabecalho + conteudo


# ── Ponto de entrada ─────────────────────────────────────────
if __name__ == "__main__":
    mcp.run(transport="stdio")
