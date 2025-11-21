# Geração de Cenários de Teste com IA

Este módulo recebe um texto de **requisitos** e gera sugestões de cenários de teste em um formato parecido com Gherkin.

## Fluxo

1. Leitura do arquivo de requisitos (`requirements_example.md`).
2. Normalização do texto (remoção de ruído, espaços em branco).
3. Envio do texto para a camada de IA (`ai_adapter.py`).
4. Retorno com uma lista de cenários de teste estruturados:
   - Título
   - Objetivo
   - Pré-condições
   - Passos
   - Resultado esperado

No momento, a IA está simulada com respostas pré-definidas para fins de portfólio.  
Em um ambiente real, basta implementar a função `call_llm_for_test_scenarios` em `ai_adapter.py` chamando o provedor de IA desejado.
