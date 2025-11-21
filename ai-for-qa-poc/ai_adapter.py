"""
Camada de abstração da IA.

No portfólio, usamos uma implementação fake que gera respostas
determinísticas para facilitar testes e evitar dependência de API externa.

Em produção, basta implementar a função `call_llm_for_test_scenarios` de verdade.
"""

from typing import List, Dict


def call_llm_for_test_scenarios(requirements_text: str) -> List[Dict]:
    """
    Recebe um texto de requisitos e retorna uma lista de cenários de teste.

    Cada cenário é um dicionário com:
    - title
    - objective
    - preconditions
    - steps
    - expected_result
    """
    # Implementação fake, baseada no tema "login"
    return [
        {
            "title": "Login com credenciais válidas",
            "objective": "Garantir que o usuário consiga acessar o painel com e-mail e senha corretos.",
            "preconditions": ["Usuário existente com conta ativa"],
            "steps": [
                "Acessar a página de login",
                "Informar e-mail válido",
                "Informar senha válida",
                "Clicar em 'Entrar'",
            ],
            "expected_result": "Usuário é redirecionado para o painel principal sem erros.",
        },
        {
            "title": "Login com senha inválida",
            "objective": "Validar mensagem de erro ao informar senha incorreta.",
            "preconditions": ["Usuário existente com conta ativa"],
            "steps": [
                "Acessar a página de login",
                "Informar e-mail válido",
                "Informar senha inválida",
                "Clicar em 'Entrar'",
            ],
            "expected_result": "Mensagem de erro 'Senha inválida' é exibida e o usuário permanece na tela de login.",
        },
    ]


def call_llm_for_log_summary(log_text: str) -> str:
    """
    Recebe um texto de log e retorna um resumo em linguagem natural.

    Aqui também é uma implementação fake, pensando em logs de testes de login.
    """
    total_tests = log_text.count("TestCase:")
    failed_tests = log_text.count("FAILED")
    passed_tests = log_text.count("PASSED")

    summary = [
        f"Foram executados {total_tests} casos de teste.",
        f"{passed_tests} passaram e {failed_tests} falharam.",
        "Principais problemas observados:",
    ]

    if "Senha inválida" in log_text:
        summary.append("- Mensagens de erro inconsistentes para senha inválida.")
    if "TimeoutError" in log_text:
        summary.append("- Comportamento de bloqueio após tentativas inválidas não está consistente.")

    summary.append("Recomenda-se revisar as regras de bloqueio e as mensagens de erro exibidas ao usuário.")

    return "\n".join(summary)
