import importlib

def test_import_and_has_mcp():
    mod = importlib.import_module("calibre_mcp_server")
    assert hasattr(mod, "mcp")
