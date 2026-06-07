from unittest.mock import patch
from app.calculator import calculator


def test_quit_immediately(capsys):
    with patch("builtins.input", side_effect=["q"]):
        calculator()

    captured = capsys.readouterr()
    assert "Goodbye!" in captured.out


def test_invalid_operation(capsys):
    with patch("builtins.input", side_effect=["x", "q"]):
        calculator()

    captured = capsys.readouterr()
    assert "Invalid operation" in captured.out


def test_addition(capsys):
    with patch(
        "builtins.input",
        side_effect=["+", "5", "3", "q"]
    ):
        calculator()

    captured = capsys.readouterr()
    assert "Result: 8.0" in captured.out


def test_invalid_number(capsys):
    with patch(
        "builtins.input",
        side_effect=["+", "hello", "5", "q"]
    ):
        calculator()

    captured = capsys.readouterr()
    assert "Error:" in captured.out


def test_divide_by_zero(capsys):
    with patch(
        "builtins.input",
        side_effect=["/", "10", "0", "q"]
    ):
        calculator()

    captured = capsys.readouterr()
    assert "Cannot divide by zero" in captured.out


def test_subtraction(capsys):
    with patch(
        "builtins.input",
        side_effect=["-", "10", "5", "q"]
    ):
        calculator()

    captured = capsys.readouterr()
    assert "Result: 5.0" in captured.out


def test_multiplication(capsys):
    with patch(
        "builtins.input",
        side_effect=["*", "4", "5", "q"]
    ):
        calculator()

    captured = capsys.readouterr()
    assert "Result: 20.0" in captured.out


def test_quit_after_first_number(capsys):
    with patch(
        "builtins.input",
        side_effect=["+", "q"]
    ):
        calculator()

    captured = capsys.readouterr()
    assert "Goodbye!" in captured.out


def test_quit_after_second_number(capsys):
    with patch(
        "builtins.input",
        side_effect=["+", "5", "q"]
    ):
        calculator()

    captured = capsys.readouterr()
    assert "Goodbye!" in captured.out
