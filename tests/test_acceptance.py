"""Each numbered function corresponds to one acceptance condition in issues 01–09."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from references import figure_plan as f
from references import svg_primitives as v
from scripts.svg_audit import inspect_svg, parse_svg, pdf_layers

ROOT = Path(__file__).resolve().parents[1]


def svg(data, width=1080, height=100, **attrs):
    other = " ".join(f'{key}="{value}"' for key, value in attrs.items())
    return parse_svg(f'<svg width="{width}" height="{height}" {other}>{data}</svg>')


def test_01_1_distinct_roles():
    turn = v.agent_mark(20, 20, "assistant", "A")
    crowd = "".join(v.agent_mark(i * 32, 0, "member", f"A{i:02}") for i in range(1, 21))
    router = v.agent_mark(15, 0, "router", "R")
    assert "assistant" in turn and crowd.count('data-role="member"') == 20
    assert "router" in router and "assistant" not in crowd + router
    assert "π" in v.agent_mark(0, 0, "policy", "Policy 1")


def test_01_2_stable_monochrome_identity():
    def geometry(role):
        root = svg(v.agent_mark(0, 0, role, "R"))
        assert root.find("./g/title").text == "R"
        assert [n.text for n in root.findall("./g/text")].count("R") == 1
        return [(el.tag, el.get("d"), el.get("r")) for el in root.iter()]

    assert geometry("assistant") == geometry("assistant")
    assert (
        len({str(geometry(role)) for role in ("assistant", "human", "member", "router", "policy")}) == 5
    )


def test_01_3_cycle():
    blank = v.react_cycle_ring(60, 60)
    label = v.react_cycle_ring(60, 60, center="Route")
    named = v.react_cycle_ring(60, 60, center="Ada", role="assistant")
    assert "data-role" not in blank + label and ">Route<" in label
    assert "assistant" in named and "Ada" in named
    assert v.icon_robot(60, 61.5, scale=1.12) not in blank


def test_02_1_no_fallback_search():
    a, b = [v.tool_pill(0, 0, kind=k, label="Calc") for k in ("calculator", "search")]
    assert a != b and "<circle " not in a and "<circle " in b
    assert "<circle " not in v.tool_pill(0, 0, label="Other")
    with pytest.raises(ValueError):
        v.tool_pill(0, 0, kind="formatter")


def test_02_2_available_is_not_called():
    for name in ("calculator", "search"):
        pill = svg(v.tool_pill(0, 0, kind=name))
        assert list(pill.itertext())[-1].strip() in ("", name.title())
        assert "".join(pill.itertext()).strip() == name.title()
        assert v.tool_pill(0, 0, kind=name) != v.tool_pill(0, 0, kind=name, status="ok")


def test_02_3_verdict_scope():
    call = v.tool_pill(0, 0, kind="search", status="ok")
    assert v.icon_check(81, 12) in call
    assert v.icon_cross(81, 12) in v.tool_pill(0, 0, kind="search", status="fail")
    evidence = f.excerpt("relevant", "D4", 0, 8)
    answer = v.icon_cross(210, 12)
    assert "D4" in evidence and answer not in call and answer not in evidence


def test_02_4_edges():
    read = f.retrieval_edges("agent", "store", result="D4")
    assert read == [
        ("agent", "store", "query"),
        ("store", "D4", "return"),
        ("D4", "agent", "observation"),
    ]
    assert f.retrieval_edges("agent", "store", result="D4", write="M") == read + [
        ("agent", "store", "write M")
    ]
    assert f.retrieval_edges("A", "S", result="Doc", hops=["X", "Y"])[1:4] == [
        ("S", "X", "traverse"),
        ("X", "Y", "traverse"),
        ("Y", "Doc", "return"),
    ]


def test_03_1_shape_independent():
    a, b = [v.module_block(0, 0, 100, 60, "Encoder", shape=s) for s in ("box", "encode")]
    assert "<rect" in a and "<polygon" in b
    assert all('font-size="13"' in item for item in (a,b))
    assert "Encoder" in a and "Encoder" in b
    assert "❄" not in a + b and "6.8" not in a + b


def test_03_2_explicit_training_only():
    assert "EFF6FF" in v.corner_badge(0, 0, 100, "frozen")
    assert "FFF1F2" in v.corner_badge(0, 0, 100, "trainable")
    for state in (None, "unknown", "mixed"):
        assert not v.corner_badge(0, 0, 100, state)
    with pytest.raises(ValueError):
        v.corner_badge(0, 0, 100, "frozn")
    with pytest.raises(ValueError):
        v.trapezoid_module(0, 0, 100, 50, badge="frozn")


def test_03_3_only_adapters_update():
    backbone = v.module_block(0, 0, 110, 60, "W", state="frozen")
    adapters = [v.module_block(0, 60, 100, 60, k, state="trainable") for k in ("A", "B")]
    inference = v.module_block(0, 0, 110, 60, "W")
    assert "FFF1F2" not in backbone + inference and "EFF6FF" not in inference
    assert all("FFF1F2" in block for block in adapters)
    directed = v.lora_bowtie(0, 0, 120, 46, orientation="horizontal", gap=24, directed=True)
    assert 'marker-end="url(#arr-sm)"' in directed


def test_04_1_minimal_is_valid():
    data = '<text x="10" y="15" font-size="14">X</text><path d="M20 10H40"/><text x="50" y="15">Y</text>'
    report = inspect_svg(svg(data), strict=True)
    assert report["passed"] and report["layers"]["drawings"] == 1
    assert inspect_svg(svg(data + '<path d="M0 0"/>' * 60))["readability"] == report["readability"]


def test_04_2_screenshot_and_allowed_photo():
    shot = '<image id="im" width="1080" height="100"/>' + '<path d="M0 0"/>' * 60
    assert not inspect_svg(svg(shot), strict=True)["passed"]
    assert "review-raster" in {i["rule"] for i in inspect_svg(svg(shot))["issues"]}
    data = '<image id="im" width="40" height="40"/><text x="80" y="20">Photo</text>'
    allowed = {"im": {"purpose": "photo", "box": [0, 0, 40, 40]}}
    assert inspect_svg(svg(data), regions=allowed, strict=True)["passed"]
    assert not inspect_svg(svg(shot), regions=allowed, strict=True)["passed"]


def test_04_3_pdf_is_independent(tmp_path):
    import pymupdf

    data = '<text x="10" y="20">X</text>'
    assert inspect_svg(svg(data))["layers"]["composition"] == "vector"
    hybrid = inspect_svg(svg(data + '<image width="10" height="10"/>'))["layers"]
    assert hybrid["live_text"] and hybrid["composition"] == "hybrid"
    with pymupdf.open() as doc:
        page = doc.new_page()
        page.insert_text((50, 50), "test")
        page.draw_line((50, 70), (100, 70))
        doc.save(tmp_path / "proof.pdf")
    pdf = pdf_layers(tmp_path / "proof.pdf")
    assert pdf["searchable_text"] and pdf["vector_drawings"] and not pdf["embedded_images"]


def test_04_4_inference_has_its_own_evidence():
    reference = dict(
        source="paper", source_evidence="caption", software="unknown tool", license="guessed"
    )
    item = inspect_svg(svg("<text>X</text>"), references=[reference])["layers"]["references"][0]
    assert item["source"] == "paper" and item["software"] == item["license"] == "unknown"


def test_05_1_first_figure_vs_overview():
    a = f.plan("motivation", input="Q", observation="Yes", expected="No")
    b = f.plan("mechanism", inputs=["Q"], operations=["E", "D"], outputs=["answer"])
    assert a["ready"] and b["ready"] and a["layout"] != b["layout"]


def test_05_2_concept_relations():
    assert not f.plan("concept", variables=["X", "Y"], relations=["X→Y"])["orthogonal_module_edges"]
    assert f.plan("mechanism")["orthogonal_module_edges"]
    assert inspect_svg(svg('<text>X</text><path d="M10 10Q20 20 40 10L60 40"/>'))["passed"]


def test_05_3_no_invented_results():
    missing = f.plan("quantitative")
    assert not missing["ready"] and missing["missing"] == ["observations", "axes", "units"]
    assert f.plan("mechanism")["layout"] == "data flow"


def test_06_1_temporal_order():
    data = [{"sample": "Q"}] * 2
    assert not f.panels(data)["transitions"]
    for phase in ("iteration", "stages"):
        assert f.panels(data, phase)["transitions"] == [(0, 1)]


def test_06_2_corresponding_boxes():
    markup = f.aligned_methods(
        [
            dict(name="Base", sample="Q", slots=["E", None, "D"]),
            dict(name="Ours", sample="Q", slots=["E", "V", "D"], emphasis=[1]),
        ]
    )
    rects = svg(markup).findall(".//rect")
    assert len(rects) == 5 and len({r.get("width") for r in rects}) == 1
    assert [r.get("x") for r in rects[:2]] == [rects[2].get("x"), rects[-1].get("x")]
    assert rects[3].get("stroke-width") == "2.5"


def test_06_3_match_or_label_views():
    a = dict(sample="Q", crop=[1, 1, 10, 10], zoom=2, view_label="2x")
    b = dict(a, zoom=4, view_label="4x")
    with pytest.raises(ValueError):
        f.panels([a, b])
    assert f.panels([a, b], changed_view=True)["paired"]
    with pytest.raises(ValueError):
        f.panels([a, dict(a, crop=[2, 1, 10, 10])])


def test_06_4_independent_inputs():
    for items in ([dict(sample="Q1"), dict(sample="Q2")], [{}, {}]):
        assert f.panels(items)["layout"] == "independent cases"
        assert not f.panels(items)["paired"]


def test_07_1_evidence_locators():
    for content, loc, kind in [
        ("not open", "Turn 2 · D4 S3", "text"),
        ("  x < 4", "file.py L4", "code"),
    ]:
        node = svg(f.excerpt(content, loc, 0, 3, kind=kind)).find("tspan")
        assert node.get("data-location") == loc
        assert "".join(node.itertext()).endswith(content)
        assert node.find("tspan").get("text-decoration") == "underline"


def test_07_2_token_scope():
    with pytest.raises(ValueError):
        f.excerpt("T0 T1", "Q", 0, 2, kind="tokens")
    assert "T0" in f.excerpt("T0 T1", "Q", 0, 2, kind="tokens", structural=True)
    assert ">not<" in f.excerpt("is not open", "D4", 3, 6)


def test_07_3_modality_evidence():
    audio = {"kind": "audio"}
    assert f.modality_plan([audio]) == {"layout": "parallel", "waveform": False}
    measured = dict(audio, samples=[1, 2], rate=8000, times=[0, 1], clock="c")
    assert (
        f.modality_plan([measured, dict(kind="video", times=[0, 1], clock="c")])["layout"] == "timeline"
    )
    assert f.modality_plan([measured, dict(kind="video")]) == {"layout": "parallel", "waveform": True}


def test_07_4_keep_type_size():
    with pytest.raises(ValueError):
        f.excerpt("A\nB", "L1", 0, 1, kind="code")
    markup = f.excerpt("  if not x:", "L5", 5, 8, kind="code", body_x=100)
    assert 'x="100"' in markup and "font-size" not in markup
    assert inspect_svg(svg(f'<text font-size="14">{markup}</text>'), strict=True)["passed"]


def cells(data):
    return {
        (int(r.get("data-row")), int(r.get("data-col"))): r
        for r in svg(data).findall(".//rect[@data-col]")
    }


def test_08_1_schematic_label():
    for fn in (v.matrix_heatmap, v.diagnostic_sparkline):
        data = fn(0, 0)
        assert 'data-source="schematic"' in data and ">Schematic<" in data
        assert "data-value" not in data
    group = v.grpo_group_rollout(0, 0)
    assert "Schematic" in group and "o1:" not in group
    assert "o1: -2" in v.grpo_group_rollout(0, 0, rewards=(-2.0, 1.0))
    sample = cells(v.matrix_heatmap(0, 0, n=3))
    assert sample[0, 2].get("fill") == sample[2, 0].get("fill")


def test_08_2_symmetry_direction_and_mask():
    sym = [[1, 2, 4], [2, 1, 3], [4, 3, 1]]
    a = cells(v.matrix_heatmap(0, 0, values=sym))
    assert all(el.get("fill") == a[c, r].get("fill") for (r, c), el in a.items())
    matrix = [[1, 0, 4], [2, 3, 0], [0, 1, 2]]
    b = cells(v.matrix_heatmap(0, 0, values=matrix))
    assert all(int(el.get("data-value")) == matrix[r][c] for (r, c), el in b.items())
    assert b[0, 2].get("fill") != b[2, 0].get("fill")
    c = cells(v.matrix_heatmap(0, 0, values=matrix, kind="lower_tri"))
    assert all((el.get("data-mask") == "true") == (col > row) for (row, col), el in c.items())


def test_08_3_no_fallback_measured_traces():
    for fn in (v.matrix_heatmap, v.diagnostic_sparkline):
        with pytest.raises(ValueError, match="Missing"):
            fn(0, 0, source="measured")
    trace = svg(v.diagnostic_sparkline(0, 0, values=[1, 3, 4, 9], mode="inflection"))
    values = [float(pair.split(",")[1]) for pair in trace.find("polyline").get("points").split()]
    assert len(values) == 4 and values == sorted(values, reverse=True)
    assert not trace.findall(".//path")


def test_08_4_scale_policy():
    a, b = [[0, 1], [1, 1]], [[1, 2], [3, 4]]

    def render(matrix):
        return v.matrix_heatmap(0, 0, values=matrix, limits=(0, 4))

    assert cells(render(a))[0, 1].get("fill") == cells(render(b))[0, 0].get("fill")
    with pytest.raises(ValueError):
        v.matrix_heatmap(0, 0, values=b, limits=(0, 3))
    for m, expected in ((a, ["0", "1"]), (b, ["1", "4"])):
        assert [i.text for i in svg(v.matrix_heatmap(0, 0, values=m)).findall(".//text")] == expected


def test_09_1_record_placement():
    root = svg('<text font-size="12">Tag</text>')
    assert inspect_svg(root)["placement"]["estimated"]
    actual = inspect_svg(root, width=25.4, unit="mm", factor=2, origin="linewidth")
    assert actual["placement"] == {
        "width": 25.4,
        "unit": "mm",
        "scale": 2,
        "source": "linewidth",
        "estimated": False,
    }
    assert actual["min_printed_pt"] == 1.6


def test_09_2_actual_size():
    for width, factor, expected in [(486, 1, 5.40), (220, 1, 2.44), (486, 0.5, 2.70)]:
        root = svg(
            f'<g style="font-size:12px" transform="translate(10) scale({factor})">'
            '<g transform="rotate(90)"><text>Encoder</text></g></g>',
            width=540,
            height=50,
            viewBox="0 0 1080 100",
        )
        result = inspect_svg(root, width=width, strict=True)
        assert result["min_printed_pt"] == expected
        assert result["passed"] == (expected >= 5.2)
    assert inspect_svg(svg('<text style="font: 10px serif">X</text>'))["readability"]["manual"]


def test_09_3_strict_cli(tmp_path):
    src = tmp_path / "probe.svg"
    report = tmp_path / "lint.json"
    cmd = [
        sys.executable,
        str(ROOT / "scripts/svg_tool.py"),
        "lint",
        "--input",
        str(src),
        "--output",
        str(report),
        "--textwidth-pt",
        "220",
        "--strict",
    ]
    src.write_text('<svg width="1080" height="90"><text font-size="12">A</text></svg>')
    assert subprocess.run(cmd).returncode == 1
    result = json.loads(report.read_text())
    assert result["structure_passed"] and not result["passed"]
    assert result["readability"]["status"] == "fail"
    src.write_text(
        '<svg width="400" height="90"><text font-size="12">A'
        '<tspan baseline-shift="sub" font-size="8">i</tspan></text></svg>'
    )
    assert subprocess.run(cmd).returncode == 0
    assert json.loads(report.read_text())["readability"]["scripts"][0]["text"] == "i"


def test_09_4_unmeasurable():
    for markup in ('<path d="M0 0H40"/>', '<image width="1080" height="100"/>'):
        result = inspect_svg(svg(markup), strict=True)
        assert result["min_printed_pt"] is None and result["readability"]["status"] == "review"
        assert not result["passed"]
