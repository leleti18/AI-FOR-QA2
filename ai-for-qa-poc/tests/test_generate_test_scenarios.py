from generate_test_scenarios import format_scenarios_as_markdown


def test_format_scenarios_as_markdown_basic():
    scenarios = [
        {
            "title": "Login válido",
            "objective": "Garantir login com credenciais corretas.",
            "preconditions": ["Usuário ativo"],
            "steps": ["Abrir página", "Digitar credenciais", "Clicar em entrar"],
            "expected_result": "Usuário acessa o painel.",
        }
    ]

    markdown = format_scenarios_as_markdown(scenarios)

    assert "# Cenários de Teste Gerados" in markdown
    assert "Login válido" in markdown
    assert "Usuário ativo" in markdown
    assert "Digitar credenciais" in markdown
    assert "Usuário acessa o painel." in markdown
