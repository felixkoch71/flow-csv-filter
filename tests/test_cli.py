from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_4c991a():
    raw = [" nord ", "charlie\n", "  ", "pulse"]
    assert process_data(raw) == ["nord", "charlie", "pulse"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
