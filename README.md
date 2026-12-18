# Mentor de Cibersegurança com DIO Agent

Este projeto especializa o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em um mentor defensivo de cibersegurança capaz de conduzir análises de vulnerabilidades de forma estruturada e didática. Nenhum modelo de linguagem é treinado ou ajustado: todo o comportamento especializado é definido exclusivamente por arquivos Markdown lidos automaticamente pelo harness na pasta [`agente/`](agente/).

## Especialização e Motivação

Um assistente genérico costuma responder a perguntas de segurança entregando comandos prontos ou assumindo cenários sem evidências. A especialização criada neste repositório muda essa postura para aproximá-la da forma como profissionais de segurança da informação trabalham:

- **Contexto antes da ação:** o agente coleta informações sobre o ambiente, as tecnologias envolvidas e os sinais observados — fazendo uma pergunta por vez — antes de sugerir qualquer verificação ou correção.
- **Avaliação estruturada de risco:** em vez de apontar problemas isolados, o agente explica o conceito da falha, o princípio de segurança afetado (confidencialidade, integridade ou disponibilidade) e classifica o risco considerando impacto, probabilidade e severidade.
- **Foco estritamente defensivo e didático:** a skill proíbe instruções para invasão ou ataques contra sistemas reais, incentiva o uso de ambientes de laboratório e explica o objetivo de cada etapa investigativa antes de apresentar medidas corretivas.

## Arquivos Criados e Alterados

A versão evoluída do agente está organizada em [`agente/`](agente/). A tabela abaixo resume cada arquivo criado ou modificado em relação ao repositório base:

| Arquivo | Status | Papel |
| --- | --- | --- |
| [`agente/skills/vulnerability-analysis/skill.md`](agente/skills/vulnerability-analysis/skill.md) | Criado | Roteiro completo da skill `vulnerability-analysis`, com gatilhos de uso, processo em 6 etapas, análise de risco, formato padrão de resposta e regras defensivas. |
| [`agente/skills/vulnerability-analysis/README.md`](agente/skills/vulnerability-analysis/README.md) | Criado | Resumo legível para pessoas explicando o objetivo e o fluxo em 5 passos da skill. |
| [`agente/agent/knowledge/security-basics.md`](agente/agent/knowledge/security-basics.md) | Criado | Base de conhecimento com definições de vulnerabilidade, ameaça, risco (probabilidade e impacto), tríade CIA (confidencialidade, integridade e disponibilidade) e boas práticas defensivas. |
| [`agente/agent/persona.md`](agente/agent/persona.md) | Alterado | Adicionada a seção `# Especialização em Segurança`, orientando postura de mentor, explicação de conceitos, perguntas prévias de contexto e foco em práticas defensivas. |
| [`agente/AGENTS.md`](agente/AGENTS.md) | Alterado | Adicionada a seção `## Security Skills`, registrando a habilidade `vulnerability-analysis` e os temas que a acionam (vulnerabilidades, riscos, falhas de segurança, boas práticas e análise defensiva). |
| [`agente/agent/app.py`](agente/agent/app.py) | Criado / Corrigido | Script Python de laboratório usado nos testes práticos de AppSec (inicialmente vulnerável a SQL Injection e senhas em texto plano; posteriormente corrigido e revalidado pelo agente). |

### Como os arquivos trabalham juntos

1. **Definição e ativação ([`agente/AGENTS.md`](agente/AGENTS.md)):** ponto de entrada lido automaticamente por qualquer harness compatível com o padrão aberto `AGENTS.md`. Define o papel do mentor, aponta para a persona e indica quando acionar `vulnerability-analysis`.
2. **Postura e tom ([`agente/agent/persona.md`](agente/agent/persona.md)):** reforça que, em dúvidas de segurança, o agente não entrega respostas prontas sem diagnóstico e busca desenvolver pensamento crítico de analista.
3. **Fundamentos conceituais ([`agente/agent/knowledge/security-basics.md`](agente/agent/knowledge/security-basics.md)):** fornece vocabulário consistente para explicar vulnerabilidade, ameaça, risco, tríade CIA e controles básicos (atualizações, autenticação forte, menor privilégio, monitoramento, backups e correção de falhas conhecidas).
4. **Roteiro de execução ([`agente/skills/vulnerability-analysis/skill.md`](agente/skills/vulnerability-analysis/skill.md)):** guia o agente em seis etapas sequenciais — entender o cenário, explicar o conceito, analisar o risco, mostrar como profissionais investigam, recomendar melhorias e verificar o aprendizado.

## Melhorias Implementadas

Além de reproduzir a arquitetura base proposta no desafio (skill, base de conhecimento, ajuste na persona e registro no `AGENTS.md`), foram incorporadas três melhorias concretas:

1. **Padronização da análise de risco e do formato de saída:** em [`agente/skills/vulnerability-analysis/skill.md`](agente/skills/vulnerability-analysis/skill.md), toda análise de vulnerabilidade segue uma estrutura comparável com **Vulnerabilidade identificada**, **Impacto**, **Probabilidade** e **Severidade** classificada em quatro níveis (`Baixa`, `Média`, `Alta` e `Crítica`), além de um modelo fixo de resposta (`Resumo`, `Conceito`, `Impacto`, `Investigação`, `Correção` e `Aprendizado`).
2. **Endurecimento completo da autenticação em [`agente/agent/app.py`](agente/agent/app.py):** além de substituir a concatenação de SQL por consultas parametrizadas (`?`) para eliminar SQL Injection (`CWE-89`), a versão corrigida elimina senhas em texto plano (`CWE-256`) com `hashlib.scrypt` e `salt` aleatório (`secrets.token_bytes`), aplica comparação em tempo constante (`hmac.compare_digest`), consulta apenas a coluna `password_hash` em vez de `SELECT *` e garante o fechamento da conexão SQLite via `contextlib.closing`.
3. **Validação em harness alternativo compatível com `AGENTS.md`:** enquanto a referência das aulas utiliza o Hermes, este projeto foi executado e validado no **Antigravity CLI 1.6.0** com o modelo **Gemini Neon (Medium)**, comprovando na prática a portabilidade do padrão `AGENTS.md`.

## Ambiente e Como Executar

O DIO Agent funciona em qualquer harness compatível com o padrão `AGENTS.md`, incluindo Google Antigravity, Hermes, Claude Code, Codex e OpenCode (links de instalação na documentação em [`agente/README.md`](agente/README.md)).

### Harness utilizado nos testes

```text
      ▄▀▀▄          Antigravity CLI 1.6.0
     ▀▀▀▀▀▀         Gemini Neon (Medium)
    ▀▀▀▀▀▀▀▀        ~/works/dio-agent
   ▄▀▀    ▀▀▄
  ▄▀▀      ▀▀▄
```

### Passo a passo para rodar localmente

1. Clone ou baixe este repositório e acesse a subpasta [`agente/`](agente/):

```bash
cd agente
```

2. Inicie o harness escolhido a partir dessa pasta:

```bash
# Com Google Antigravity CLI (utilizado neste projeto)
agy

# Ou com Hermes
hermes
```

3. Inicie a conversa descrevendo um cenário de laboratório ou pedindo uma revisão de código em segurança defensiva.

> [!IMPORTANT]
> Abra o terminal e execute o harness **dentro da pasta [`agente/`](agente/)**, onde está localizado o arquivo [`AGENTS.md`](agente/AGENTS.md). Se o comando for executado na raiz do repositório ou em outro diretório, o harness não encontrará a persona, a base de conhecimento nem a skill `vulnerability-analysis`.

## Evidências dos Testes em Laboratório

Todos os testes abaixo foram conduzidos exclusivamente sobre código próprio de laboratório e um cenário fictício de servidor de testes.

### 1. Análise de código vulnerável (`app.py`) e reescrita segura

No primeiro teste, foi criado um arquivo [`agente/agent/app.py`](agente/agent/app.py) contendo uma função de login que montava a consulta SQL por meio de `f-string`, concatenando diretamente `username` e `password` na query e comparando senhas em texto plano.

Prompt enviado ao agente:

```text
Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura.
```

O agente identificou **SQL Injection (`CWE-89`)**, a falha complementar de **senhas em texto plano (`CWE-256`)** e melhorias de robustez (`SELECT *` e fechamento de conexão fora de gerenciador de contexto), explicou conceitualmente o mecanismo de exploração, mapeou as técnicas do MITRE ATT&CK **`T1190` (Exploit Public-Facing Application)** e **`T1552.001` (Unsecured Credentials: Credentials In Files)** e propôs a reescrita segura:

![Análise inicial de vulnerabilidades no app.py pelo agente](images/1.png)

![Mapeamento MITRE ATT&CK e explicação das correções propostas](images/2.png)

Código seguro resultante, salvo em [`agente/agent/app.py`](agente/agent/app.py):

```python
import contextlib
import hashlib
import hmac
import secrets
import sqlite3


def hash_password(password: str) -> str:
    """Gera um hash seguro com salt aleatório usando scrypt (formato: salt:hash)."""
    salt = secrets.token_bytes(16)
    derived_key = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return f"{salt.hex()}:{derived_key.hex()}"


def verify_password(password: str, stored_value: str) -> bool:
    """Verifica a senha usando comparação em tempo constante."""
    try:
        salt_hex, key_hex = stored_value.split(":", 1)
        salt = bytes.fromhex(salt_hex)
        expected_key = bytes.fromhex(key_hex)
    except ValueError:
        return False

    derived_key = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return hmac.compare_digest(derived_key, expected_key)


def login(username: str, password: str) -> str:
    with contextlib.closing(sqlite3.connect("database.db")) as conn:
        cursor = conn.cursor()

        # Consulta parametrizada: '?' garante que username seja tratado apenas como dado
        cursor.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,),
        )
        result = cursor.fetchone()

    if result and verify_password(password, result[0]):
        return "Access granted."
    return "Access denied."
```

### 2. Nova varredura e validação da mitigação

Após atualizar [`agente/agent/app.py`](agente/agent/app.py) com o código corrigido, foi solicitada uma nova verificação:

```text
O arquivo app.py foi atualizado. Faca uma nova varredura e me confirme se a vulnerabilidade de sql injection foi mitigada.
```

O agente confirmou a mitigação da falha `CWE-89`, validou a proteção das senhas e o gerenciamento de recursos, e ainda apontou dois pontos opcionais de endurecimento para cenários de produção: tratamento de valores `None` vindos do banco em `verify_password` e prevenção de enumeração de usuários por diferença no tempo de resposta.

![Nova varredura confirmando a mitigação de SQL Injection no app.py](images/3.png)

### 3. Análise defensiva guiada com a skill `vulnerability-analysis`

Para verificar se o agente seguia a skill, a base de conhecimento e a persona após a especialização, foi apresentado um cenário aberto de infraestrutura sem detalhes técnicos suficientes:

```text
Quero analisar uma vulnerabilidade

Tenho um servidor Ubuntu exposto na Internet.
Não sei por onde começar.
```

Como registrado na captura abaixo, o agente leu automaticamente [`skill.md`](agente/skills/vulnerability-analysis/skill.md), [`README.md`](agente/skills/vulnerability-analysis/README.md) e [`security-basics.md`](agente/agent/knowledge/security-basics.md). Em vez de sugerir comandos de imediato, explicou os conceitos de vulnerabilidade e risco (probabilidade × impacto), listou quais informações precisariam ser levantadas e fez **uma única pergunta de contexto** para começar: se o servidor era de estudo/laboratório ou de produção.

![Agente carregando a skill vulnerability-analysis e perguntando o contexto antes de agir](images/4.png)

Na sequência, o contexto do servidor de laboratório foi fornecido:

```text
É um servidor meu, de laboratório, usado para hospedar um site de testes. Tenho acesso administrativo por SSH. Não recebi alertas nem observei comportamento estranho; quero fazer uma avaliação inicial.
Sou iniciante em segurança.
Com essas informações, me guie como mentor: diga o que já sabemos, o que ainda precisamos descobrir e quais seriam as três primeiras verificações defensivas. Explique o motivo de cada uma em linguagem simples. Não presuma que exista uma vulnerabilidade e não execute nenhuma ação; quero entender o raciocínio primeiro.
```

Seguindo as regras da skill e da persona, o agente separou claramente **o que já é conhecido**, **o que ainda precisa ser descoberto** e **as três primeiras verificações defensivas** — mapear serviços e portas expostas, checar versões do sistema e softwares instalados (relacionando com CVEs) e revisar a configuração do SSH e os logs — conectando cada etapa à tríade CIA (confidencialidade, integridade e disponibilidade) e ao princípio do menor privilégio, sem presumir falhas nem executar comandos.

![Organização do diagnóstico inicial: o que já sabemos e o que falta descobrir](images/5.png)

![As três primeiras verificações defensivas explicadas com foco na tríade CIA](images/6.png)

---

**Aviso** — Este projeto tem finalidade exclusivamente educacional e defensiva. Os testes documentados utilizam apenas código próprio e cenários fictícios de laboratório. Não aplique análises ou testes de segurança em sistemas, aplicações ou redes sem autorização expressa.

---
