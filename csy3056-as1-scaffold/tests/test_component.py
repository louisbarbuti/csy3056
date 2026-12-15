from src.component import process_value
import pytest

# testing 6 scenarios for process_value function

# tests normal text is returned correctly
def test_returns_input():
    assert process_value("test") == "test"

# tests unnecessary spaces are removed

def test_remove_spaces():
    assert process_value(" test ") == "test"

# tests an empty string is not accepted

def test_reject_empty():
    with pytest.raises(ValueError, match ="Value cannot be empty"):
        process_value("")

# test that space only inputs are rejected 

def test_rejects_spaces_only():
    with pytest.raises(ValueError, match ="Value cannot be empty"):
        process_value("   ")

# tests numbers are rejected as input

def test_rejects_numbers():
    with pytest.raises(ValueError, match ="Value must be text"):
        process_value(121205)

# tests that "None" is rejected as an input

def test_rejects_none():
    with pytest.raises(ValueError, match ="Value must be text"):
        process_value(None)