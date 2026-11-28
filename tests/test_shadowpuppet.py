import pytest
import graphics.shadowpuppet as mod

CASES = [
    ("shp_layer_transmit", (1,)),
    ("shp_joint_depth", (1,)),
    ("shp_cloth_world", (1,)),
    ("shp_atlas_order", (1,)),
    ("shp_instance_reset", (1,)),
    ("shp_candle_sample", (1,)),
    ("shp_stage_graph", (1,)),
    ("load_shadowpuppet", (1,)),
    ("build_shadowpuppet", (1,)),
    ("shade_shadowpuppet", (1,)),
    ("validate_shadowpuppet", (1,)),
    ("metrics_shadowpuppet", (1,)),
    ("audit_shadowpuppet", (1,)),
    ("fallback_shadowpuppet", (1,)),
    ("determinism_shadowpuppet", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
