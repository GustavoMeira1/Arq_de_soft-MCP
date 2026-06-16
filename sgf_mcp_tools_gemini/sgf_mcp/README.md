# SGF MCP Tools
## Ferramentas MCP — Sistema de Gerenciamento de Fretes

Ferramentas MCP desenvolvidas para a disciplina de **Arquitetura de Software (IFBA)**,
baseadas no Documento de Arquitetura do SGF (Sistema de Gerenciamento de Fretes — OPL Logística).

---

## Estrutura dos arquivos

```
sgf_mcp/
├── dados_sgf.py          # ADRs e Requisitos extraídos do documento
├── sgf_mcp_server.py     # Servidor MCP com as 2 ferramentas
├── sgf_mcp_client.py     # Cliente MCP (agente com prompts)
├── requirements.txt
└── README.md
```

---

## Ferramentas disponíveis

### 🔧 Ferramenta 1 — `gerar_documentacao_adr` (usa IA)
Recebe o identificador de uma ADR (ex: `ADR-03`) e usa o modelo Claude
para gerar documentação técnica expandida contendo:
- Explicação em linguagem acessível
- Exemplo de código Django real para o contexto do SGF
- Anti-padrões a evitar (violações da ADR)
- Checklist de implementação
- Impacto nos módulos do SGF

**Relação com o documento:** cobre ADR-01 a ADR-07 do Documento de Arquitetura.

### 🔧 Ferramenta 2 — `validar_cobertura_adrs` (usa IA)
Analisa semanticamente se todos os Requisitos Funcionais Essenciais do SGF
possuem cobertura adequada nas ADRs, gerando um relatório com:
- RFs com cobertura adequada ✅
- RFs com cobertura parcial ⚠️
- Lacunas críticas ❌
- Recomendações de novas ADRs ou expansões

**Relação com o documento:** cruza os 28 RFs do documento de requisitos
com as 7 ADRs do documento de arquitetura.

---

## Como executar

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar a chave de API da Anthropic
```bash
# Linux / macOS
export GEMINI_API_KEY="sua-chave-aqui"

# Windows (PowerShell)
$env:GEMINI_API_KEY="sua-chave-aqui"
```

### 3. Executar o cliente (que inicia o servidor automaticamente)
```bash
python sgf_mcp_client.py
```

O cliente executa 4 prompts automaticamente:
- **Prompt 1:** Gera documentação da ADR-03 (Autenticação)
- **Prompt 2:** Gera documentação da ADR-07 (Cálculo do frete)
- **Prompt 3:** Valida cobertura de todos os RFs essenciais
- **Prompt 4:** Demonstra tratamento de ADR inexistente

### 4. Testar o servidor diretamente (opcional)
```bash
# Inspecionar as ferramentas disponíveis no servidor
mcp dev sgf_mcp_server.py
```

---

## ADRs disponíveis

| ID     | Título                                          |
|--------|-------------------------------------------------|
| ADR-01 | Adoção do Padrão Arquitetural MVT com Django    |
| ADR-02 | Uso do ORM do Django                            |
| ADR-03 | Uso do Sistema de Autenticação Nativo do Django |
| ADR-04 | Uso de Django Forms para Validação              |
| ADR-05 | Uso de Bootstrap para a Interface Web           |
| ADR-06 | Organização do Sistema em Apps Django           |
| ADR-07 | Cálculo do Valor do Frete na Camada Model/View  |
