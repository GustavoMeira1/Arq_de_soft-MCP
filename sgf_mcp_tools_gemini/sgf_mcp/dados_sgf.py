# ============================================================
#  dados_sgf.py
#  Dados extraídos do Documento de Arquitetura do SGF
# ============================================================

ADRS = {
    "ADR-01": {
        "titulo": "Adoção do Padrão Arquitetural MVT com Django",
        "contexto": (
            "O SGF é um sistema web com múltiplos módulos de gerenciamento "
            "(motoristas, veículos, fretes, pagamentos), cada um com operações CRUD. "
            "É necessário um padrão arquitetural que separe responsabilidades, "
            "facilite a manutenção e seja compatível com o ecossistema web."
        ),
        "decisao": (
            "Adotar o padrão MVT (Model-View-Template) do framework Django como "
            "estilo arquitetural central do sistema. O Django implementa o MVC de "
            "forma que o Controller é representado pelas Views, o Model cuida do "
            "domínio e persistência, e o Template cuida da apresentação."
        ),
        "consequencias_positivas": [
            "Clara separação de responsabilidades entre camadas.",
            "Django oferece funcionalidades prontas (ORM, autenticação, admin, forms).",
        ],
        "consequencias_negativas": [
            "Acoplagem entre views e templates pode dificultar migração futura "
            "para arquitetura frontend desacoplada (SPA).",
        ],
        "requisitos_relacionados": ["RF001", "RF005", "RF009", "RF013", "RF021", "RF025", "RF017"],
    },
    "ADR-02": {
        "titulo": "Uso do ORM do Django para Acesso ao Banco de Dados",
        "contexto": (
            "O sistema possui diversas entidades com relacionamentos "
            "(Frete referencia Motorista, Veículo e TipoVeiculo; "
            "Pagamento referencia Frete e Cartão). É necessário um mecanismo de "
            "persistência que suporte relacionamentos relacionais, validações de "
            "integridade e consultas eficientes."
        ),
        "decisao": (
            "Utilizar o ORM nativo do Django para mapear as entidades do domínio "
            "em tabelas de banco de dados relacional. Cada entidade será representada "
            "como subclasse de django.db.models.Model."
        ),
        "consequencias_positivas": [
            "Abstração do banco de dados, permitindo troca de SGBD com mínima alteração.",
            "Migrations automatizam a evolução do esquema do banco.",
        ],
        "consequencias_negativas": [
            "Pode gerar consultas SQL subótimas em relacionamentos complexos, "
            "exigindo uso de select_related() e prefetch_related().",
        ],
        "requisitos_relacionados": ["RF001", "RF005", "RF009", "RF013", "RF021", "RF025", "RF017", "NF003"],
    },
    "ADR-03": {
        "titulo": "Uso do Sistema de Autenticação Nativo do Django",
        "contexto": (
            "O SGF possui tela de login e controle de acesso por sessão. "
            "O RF017 indica que o sistema exige autenticação para acesso. "
            "É necessário garantir que somente usuários autenticados realizem "
            "operações críticas como cadastro de fretes e pagamentos."
        ),
        "decisao": (
            "Utilizar o sistema de autenticação embutido do Django "
            "(django.contrib.auth), que provê modelos de usuário, hash seguro "
            "de senhas, controle de sessão via cookies e o decorador @login_required."
        ),
        "consequencias_positivas": [
            "Redução de código customizado para autenticação.",
            "Facilidade de integração com controle de permissões do Django.",
        ],
        "consequencias_negativas": [
            "Modelo de usuário padrão pode exigir extensões via AbstractUser "
            "se campos adicionais forem necessários.",
        ],
        "requisitos_relacionados": ["RF017", "NF001"],
    },
    "ADR-04": {
        "titulo": "Uso de Django Forms para Validação de Dados de Entrada",
        "contexto": (
            "O SGF possui 28 requisitos funcionais com regras de validação "
            "explícitas (campos obrigatórios, CPF com 11 dígitos, CNH com 9 dígitos, "
            "RENAVAM com 11 dígitos). O NF001 exige interface amigável com "
            "feedback claro ao usuário."
        ),
        "decisao": (
            "Utilizar a camada de Forms do Django (django.forms) para centralizar "
            "validação dos dados de entrada. Formulários serão subclasses de "
            "ModelForm com validações customizadas em clean_<campo>()."
        ),
        "consequencias_positivas": [
            "Centralização das regras de validação em um único lugar.",
            "Django Forms renderiza automaticamente mensagens de erro nos templates.",
        ],
        "consequencias_negativas": [
            "Geração automática de HTML pode limitar customização visual da interface.",
        ],
        "requisitos_relacionados": ["RF001", "RF005", "RF009", "RF013", "RF017", "RF021", "RF025", "NF001"],
    },
    "ADR-05": {
        "titulo": "Uso de Bootstrap para a Interface Web",
        "contexto": (
            "O NF001 exige interface amigável e o NF002 determina uso de "
            "componentes web comuns. Os protótipos mostram interface tabular "
            "com barra de navegação superior por módulo."
        ),
        "decisao": (
            "Utilizar o framework CSS Bootstrap nos templates Django para "
            "estilizar a interface, provendo grid responsivo, tabelas, modais, "
            "formulários e botões."
        ),
        "consequencias_positivas": [
            "Agilidade no desenvolvimento com componentes visuais prontos.",
            "Responsividade nativa do Bootstrap.",
        ],
        "consequencias_negativas": [
            "Dependência de recurso estático externo; via CDN exige conectividade.",
        ],
        "requisitos_relacionados": ["NF001", "NF002"],
    },
    "ADR-06": {
        "titulo": "Organização do Sistema em Módulos (Apps Django)",
        "contexto": (
            "O SGF possui sete módulos funcionais: Motoristas, Cartões, Veículos, "
            "Tipos de Veículo, Fretes, Pagamentos e Usuários. Cada módulo possui "
            "entidades, regras e telas próprias."
        ),
        "decisao": (
            "Organizar o sistema em apps Django, onde cada módulo corresponde "
            "a um app com seus próprios models.py, views.py, forms.py, urls.py "
            "e diretório de templates."
        ),
        "consequencias_positivas": [
            "Alta coesão dentro de cada módulo e baixo acoplamento entre eles.",
            "Facilita adição de novos módulos no futuro.",
        ],
        "consequencias_negativas": [
            "Estrutura de diretórios mais complexa exige convenções claras de nomenclatura.",
        ],
        "requisitos_relacionados": ["RF001", "RF005", "RF009", "RF013", "RF017", "RF021", "RF025"],
    },
    "ADR-07": {
        "titulo": "Cálculo do Valor do Frete na Camada de View/Model",
        "contexto": (
            "O RF021 e RF013 indicam que o valor do frete é calculado com base "
            "no tipo do veículo (valor por km, por entrega, por tonelada), distância, "
            "quantidade de entregas e peso da carga. O RF025 estende com taxas "
            "de acréscimo e desconto."
        ),
        "decisao": (
            "Concentrar a lógica de cálculo do valor do frete em métodos da camada "
            "de Model ou em funções auxiliares invocadas pelas views, mantendo "
            "templates livres de lógica de negócio."
        ),
        "consequencias_positivas": [
            "Centralização da regra de cálculo em um único ponto do código.",
            "Facilita escrita de testes unitários para validar os valores.",
        ],
        "consequencias_negativas": [
            "Risco de duplicação se implementado apenas na view sem disciplina da equipe.",
        ],
        "requisitos_relacionados": ["RF013", "RF021", "RF025"],
    },
}

REQUISITOS_FUNCIONAIS = {
    "RF001": {"descricao": "Cadastrar Motorista", "prioridade": "Essencial"},
    "RF002": {"descricao": "Editar Motorista", "prioridade": "Essencial"},
    "RF003": {"descricao": "Remover Motorista", "prioridade": "Essencial"},
    "RF004": {"descricao": "Pesquisar Motorista", "prioridade": "Essencial"},
    "RF005": {"descricao": "Cadastrar Cartão", "prioridade": "Essencial"},
    "RF006": {"descricao": "Editar Cartão", "prioridade": "Desejável"},
    "RF007": {"descricao": "Remover Cartão", "prioridade": "Essencial"},
    "RF008": {"descricao": "Pesquisar Cartão", "prioridade": "Essencial"},
    "RF009": {"descricao": "Cadastrar Veículo", "prioridade": "Essencial"},
    "RF010": {"descricao": "Editar Veículo", "prioridade": "Importante"},
    "RF011": {"descricao": "Remover Veículo", "prioridade": "Importante"},
    "RF012": {"descricao": "Pesquisar Veículo", "prioridade": "Essencial"},
    "RF013": {"descricao": "Cadastrar Tipo de Veículo", "prioridade": "Essencial"},
    "RF014": {"descricao": "Editar Tipo de Veículo", "prioridade": "Essencial"},
    "RF015": {"descricao": "Remover Tipo de Veículo", "prioridade": "Essencial"},
    "RF016": {"descricao": "Pesquisar Tipo de Veículo", "prioridade": "Essencial"},
    "RF017": {"descricao": "Cadastrar Usuário", "prioridade": "Essencial"},
    "RF018": {"descricao": "Editar Usuário", "prioridade": "Importante"},
    "RF019": {"descricao": "Remover Usuário", "prioridade": "Essencial"},
    "RF020": {"descricao": "Pesquisar Usuário", "prioridade": "Importante"},
    "RF021": {"descricao": "Cadastrar Frete", "prioridade": "Essencial"},
    "RF022": {"descricao": "Editar Frete", "prioridade": "Importante"},
    "RF023": {"descricao": "Remover Frete", "prioridade": "Essencial"},
    "RF024": {"descricao": "Pesquisar Frete", "prioridade": "Essencial"},
    "RF025": {"descricao": "Cadastrar Pagamento", "prioridade": "Essencial"},
    "RF026": {"descricao": "Editar Pagamento", "prioridade": "Importante"},
    "RF027": {"descricao": "Remover Pagamento", "prioridade": "Essencial"},
    "RF028": {"descricao": "Pesquisar Pagamento", "prioridade": "Importante"},
}

REQUISITOS_NAO_FUNCIONAIS = {
    "NF001": {"descricao": "Interface Amigável", "prioridade": "Essencial"},
    "NF002": {"descricao": "Componentes WEB", "prioridade": "Essencial"},
    "NF003": {"descricao": "Banco de Dados Relacional", "prioridade": "Essencial"},
    "NF005": {"descricao": "Agilidade na Execução das Operações", "prioridade": "Importante"},
}
