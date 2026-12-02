import pytest
from backend.app import create_app

@pytest.fixture
def test_app():
    app = create_app()
    app.config["TESTING"] = True
    return app

def test_format_confidence_filter_edge_cases(test_app):
    """Test format_confidence filter with normal, near-100%, and boundary values."""
    with test_app.test_request_context():
        filter_func = test_app.jinja_env.filters["format_confidence"]
        
        # 1. Normal values
        assert filter_func(92.5) == "92.50%"
        assert filter_func("85.123") == "85.12%"
        assert filter_func(0.0) == "0.00%"
        assert filter_func(45.678) == "45.68%"
        
        # 2. Near 100% and boundary values
        assert filter_func(99.89) == "99.89%"
        assert filter_func(99.90) == "99.90%"
        assert filter_func(99.91) == ">99.9%"
        assert filter_func(99.999) == ">99.9%"
        assert filter_func(100.0) == ">99.9%"
        assert filter_func(100) == ">99.9%"
        
        # 3. Non-numeric fallback
        assert filter_func("N/A") == "N/A%"
