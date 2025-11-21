from ai_adapter import call_llm_for_log_summary


def test_call_llm_for_log_summary_counts():
    log_text = """
    TestCase: A ... PASSED
    TestCase: B ... FAILED
    TestCase: C ... PASSED
    """

    summary = call_llm_for_log_summary(log_text)

    assert "casos de teste" in summary
    assert "passaram" in summary
    assert "falharam" in summary
