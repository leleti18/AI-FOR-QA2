import argparse
from pathlib import Path
from typing import List, Dict

from ai_adapter import call_llm_for_test_scenarios


def format_scenarios_as_markdown(scenarios: List[Dict]) -> str:
    lines = ["# Cenários de Teste Gerados\n"]
    for i, sc in enumerate(scenarios, start=1):
        lines.append(f"## Cenário {i}: {sc['title']}\n")
        lines.append(f"**Objetivo:** {sc['objective']}\n")
        if sc.get("preconditions"):
            lines.append("**Pré-condições:**")
            for pre in sc["preconditions"]:
                lines.append(f"- {pre}")
            lines.append("")
        if sc.get("steps"):
            lines.append("**Passos:**")
            for step in sc["steps"]:
                lines.append(f"1. {step}")
            lines.append("")
        lines.append(f"**Resultado esperado:** {sc['expected_result']}\n")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Gerar cenários de teste a partir de requisitos.")
    parser.add_argument("--input", required=True, help="Arquivo de requisitos em texto/markdown.")
    parser.add_argument("--output", required=True, help="Arquivo de saída em markdown com cenários gerados.")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        raise FileNotFoundError(f"Arquivo de requisitos não encontrado: {input_path}")

    requirements_text = input_path.read_text(encoding="utf-8")

    scenarios = call_llm_for_test_scenarios(requirements_text)
    markdown = format_scenarios_as_markdown(scenarios)

    output_path.write_text(markdown, encoding="utf-8")
    print(f"Cenários de teste gerados em: {output_path}")


if __name__ == "__main__":
    main()
