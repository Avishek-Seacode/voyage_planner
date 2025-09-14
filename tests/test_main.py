from src.main import calculate_eta

def test_eta():
    assert calculate_eta(120, 12) == 10
    assert calculate_eta(100, 0) == None
