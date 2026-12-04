import pytest
import desktop.pdfexport as mod

CASES = [
    ("pde_font_embed", (1,)),
    ("pde_page_boundary", (1,)),
    ("pde_charset_scan", (1,)),
    ("pde_paper_size", (1,)),
    ("pde_snapshot", (1,)),
    ("pde_fallback_font", (1,)),
    ("load_pdfexport", (1,)),
    ("build_pdfexport", (1,)),
    ("render_pdfexport", (1,)),
    ("validate_pdfexport", (1,)),
    ("metrics_pdfexport", (1,)),
    ("audit_pdfexport", (1,)),
    ("fallback_pdfexport", (1,)),
    ("determinism_pdfexport", (1,)),
    ("replay_pdfexport", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
