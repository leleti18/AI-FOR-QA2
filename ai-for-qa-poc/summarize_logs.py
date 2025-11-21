import argparse
from pathlib import Path

from ai_adapter import call_llm_for_log_summary


def main():
    parser = argparse.ArgumentParser(description="Resumir logs de execução de testes.")
    parser.add_argument("--log-file", required=True, help="Arquivo de log de entrada.")
    parser.add_argument("--output", required=True, help="Arquivo de saída em markdown com o resumo.")
    args = parser.parse_args()

    log_path = Path(args.log_file)
    output_path = Path(args.output)

    if not log_path.exists():
        raise FileNotFoundError(f"Arquivo de log não encontrado: {log_path}")

    log_text = log_path.read_text(encoding="utf-8")
    summary = call_llm_for_log_summary(log_text)

    markdown = "# Resumo dos Logs de Teste\n\n" + summary + "\n"
    output_path.write_text(markdown, encoding="utf-8")

    print(f"Resumo gerado em: {output_path}")


if __name__ == "__main__":
    main()
