#!/usr/bin/env python3
# ============================================================
#  sgf_mcp_client.py
#  Cliente MCP — Sistema de Gerenciamento de Fretes (SGF)
#
#  Agente local que se conecta ao sgf_mcp_server.py via stdio
#  e executa prompts para acionar as duas ferramentas MCP.
#
#  Execução: python sgf_mcp_client.py
# ============================================================

import asyncio
import sys
import os
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# ── Configuração do servidor ─────────────────────────────────
SERVER_PARAMS = StdioServerParameters(
    command=sys.executable,          # mesmo python que está rodando o cliente
    args=["sgf_mcp_server.py"],
    env={**os.environ},              # repassa ANTHROPIC_API_KEY e demais vars
)


# ── Utilitário de exibição ───────────────────────────────────
def separador(titulo: str) -> None:
    print(f"\n{'#'*60}")
    print(f"#  {titulo}")
    print(f"{'#'*60}\n")


# ── Agente principal ─────────────────────────────────────────
async def executar_agente():
    print("\n" + "="*60)
    print("  CLIENTE MCP — SGF Architecture Tools")
    print("  Conectando ao servidor MCP...")
    print("="*60)

    async with stdio_client(SERVER_PARAMS) as (read, write):
        async with ClientSession(read, write) as session:

            # Inicializa a sessão MCP
            await session.initialize()

            # ── Lista ferramentas disponíveis ────────────────
            separador("FERRAMENTAS DISPONÍVEIS NO SERVIDOR")
            ferramentas = await session.list_tools()
            for f in ferramentas.tools:
                print(f"  🔧 {f.name}")
                print(f"     {f.description[:120]}...")
                print()

            # ════════════════════════════════════════════════
            #  PROMPT 1 — Aciona Ferramenta 1
            #  Gera documentação expandida da ADR-03
            #  (Autenticação Django — @login_required)
            # ════════════════════════════════════════════════
            separador("PROMPT 1 — Gerando documentação técnica da ADR-03")
            print("  Prompt: 'Gere a documentação técnica expandida da ADR-03,")
            print("           que trata da autenticação de usuários no SGF.'\n")

            resultado1 = await session.call_tool(
                "gerar_documentacao_adr",
                arguments={"adr_id": "ADR-03"},
            )
            print(resultado1.content[0].text)

            # ════════════════════════════════════════════════
            #  PROMPT 2 — Aciona Ferramenta 1 novamente
            #  Gera documentação expandida da ADR-07
            #  (Cálculo do frete — regra de negócio central)
            # ════════════════════════════════════════════════
            separador("PROMPT 2 — Gerando documentação técnica da ADR-07")
            print("  Prompt: 'Gere a documentação técnica expandida da ADR-07,")
            print("           que define onde o cálculo do valor do frete deve")
            print("           ser implementado no SGF.'\n")

            resultado2 = await session.call_tool(
                "gerar_documentacao_adr",
                arguments={"adr_id": "ADR-07"},
            )
            print(resultado2.content[0].text)

            # ════════════════════════════════════════════════
            #  PROMPT 3 — Aciona Ferramenta 2
            #  Valida a cobertura semântica das ADRs sobre
            #  todos os RFs essenciais do SGF
            # ════════════════════════════════════════════════
            separador("PROMPT 3 — Validando cobertura das ADRs sobre os RFs essenciais")
            print("  Prompt: 'Analise semanticamente se todos os Requisitos")
            print("           Funcionais Essenciais do SGF estão devidamente")
            print("           cobertos pelas ADRs do documento de arquitetura.")
            print("           Identifique lacunas e sugira melhorias.'\n")

            resultado3 = await session.call_tool(
                "validar_cobertura_adrs",
                arguments={},
            )
            print(resultado3.content[0].text)

            # ════════════════════════════════════════════════
            #  PROMPT 4 (bônus) — ADR inválida
            #  Demonstra tratamento de erro
            # ════════════════════════════════════════════════
            separador("PROMPT 4 — Teste de tratamento de ADR inexistente")
            print("  Prompt: 'Gere documentação para ADR-99 (inexistente).'\n")

            resultado4 = await session.call_tool(
                "gerar_documentacao_adr",
                arguments={"adr_id": "ADR-99"},
            )
            print(resultado4.content[0].text)

    print("\n" + "="*60)
    print("  Agente finalizado com sucesso.")
    print("="*60 + "\n")


# ── Ponto de entrada ─────────────────────────────────────────
if __name__ == "__main__":
    asyncio.run(executar_agente())
