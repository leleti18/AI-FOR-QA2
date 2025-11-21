# AI for QA — PoC

Este repositório é um **projeto de portfólio** que demonstra como usar **IA aplicada em QA** para:

1. **Gerar cenários de teste** automaticamente a partir de requisitos em texto.
2. **Resumir logs de execução** para facilitar a análise de falhas.

A ideia é mostrar competências em:
- QA manual e automatizado
- Raciocínio sistêmico
- Uso de IA em fluxo de QA
- Python e boas práticas de organização de projeto

---

## Arquitetura do projeto

- `docs/generate_test_scenarios.md`  
  Documento explicando como a geração de cenários funciona e exemplos de entrada/saída.

- `data/requirements_example.md`  
  Exemplo de requisito de sistema em linguagem natural (entrada para geração de testes).

- `data/sample_log.txt`  
  Log de execução de testes automatizados usado para o recurso de sumarização.

- `ai_adapter.py`  
  Camada de abstração da IA (por enquanto com implementação fake, sem chamada real de API).

- `generate_test_scenarios.py`  
  Script que lê requisitos e gera sugestões de cenários de teste em formato estruturado (Gherkin-like).

- `summarize_logs.py`  
  Script que lê um arquivo de log e gera um sumário com:
  - Contagem de testes passados/falhados
  - Principais erros
  - Sugestões de próximos passos

- `tests/`  
  Testes automatizados para validar a lógica básica dos scripts (sem dependência real de IA).

---

## Como rodar o projeto

### 1. Criar ambiente e instalar dependências

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Gerar cenários de teste a partir de requisitos

```bash
python generate_test_scenarios.py       --input data/requirements_example.md       --output generated_scenarios.md
```

### 3. Resumir logs de execução

```bash
python summarize_logs.py       --log-file data/sample_log.txt       --output log_summary.md
```

### 4. Rodar os testes

```bash
pytest -q
```

---

## Próximos passos (idéias para evoluir o portfólio)

- Integrar de fato com uma API de IA (OpenAI, Azure OpenAI etc).
- Expor tudo via API (FastAPI/Flask).
- Integrar com pipeline de CI (GitHub Actions / Azure DevOps / GitLab CI).
- Alimentar os scripts com **logs reais** de projetos e screenshots de uso.
