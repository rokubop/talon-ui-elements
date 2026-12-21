import re
from pathlib import Path
from ..src.box_model import SELF_ALIGN_FRACTION
from ..src.core.animations import EASING_FUNCTIONS
from ..src.elements import element_collection
from ..src.fonts import _WEIGHT_ORDER
from ..src.nodes.node_svg import linecap, linejoin
from ..src.properties import ANCHORS, VALID_ELEMENT_PROP_TYPES
from ..src.utils import GRADIENT_DIRECTIONS
from ..src import value_types as vt
from .test_helpers import test_module, it


@test_module
class TypesTests:
    def test_types_match_code(self, done):
        """Each set's descriptions name the values of the table that does the work"""
        it("element names", expect=set(element_collection), actual=set(vt.ELEMENT))
        it("anchors", expect=set(ANCHORS), actual=set(vt.ANCHOR))
        it("anchors place by justify_self and align_self", expect=True,
           actual=all(j in vt.JUSTIFY_SELF and a in vt.ALIGN_SELF for j, a in ANCHORS.values()))
        it("self alignments", expect=set(SELF_ALIGN_FRACTION), actual=set(vt.JUSTIFY_SELF))
        it("transition easings", expect=set(EASING_FUNCTIONS), actual=set(vt.EASING))
        it("font weights", expect=set(_WEIGHT_ORDER), actual=set(vt.FONT_WEIGHT))
        it("linecaps", expect=set(linecap), actual=set(vt.STROKE_LINECAP))
        it("linejoins", expect=set(linejoin), actual=set(vt.STROKE_LINEJOIN))
        it("gradient directions", expect=set(GRADIENT_DIRECTIONS), actual=set(vt.GRADIENT_DIRECTION))

        types = vt.types()
        known = set(p for props in VALID_ELEMENT_PROP_TYPES.values() for p in props)
        it("every prop a set names is a real prop", expect=set(),
           actual={p for s in types.values() for p in s.get("props", [])} - known)
        it("every set described", expect=[],
           actual=[name for name, s in types.items() if not s["desc"]])
        source = (Path(__file__).parent.parent / "ui_elements.py").read_text(encoding="utf-8")
        it("every Type: link resolves", expect=[],
           actual=[f"{ns}.{name}" for ns, name in re.findall(r"Type: (\w+)\.(\w+)", source)
                   if ns != "ui_elements" or name not in types])
        done()

    def test_props_match_docs(self, done):
        """docs/properties.md's tables are property_docs', and props() takes the validator's word on what an element takes"""
        from ..src import property_docs as pd
        docs = (Path(__file__).parent.parent / "docs" / "properties.md").read_text(encoding="utf-8")
        it("docs tables made from GROUPS", expect=pd.markdown(),
           actual="## " + docs.partition("\n## ")[2])
        div = pd.props("div")
        it("div takes what the validator lets it", expect=set(VALID_ELEMENT_PROP_TYPES["div"]),
           actual=set(div))
        it("gap is Layout's", expect="Layout", actual=div["gap"]["group"])
        it("a set's prop names it", expect="ui_elements.flex_direction",
           actual=div["flex_direction"].get("set"))
        it("a color is said", expect=True, actual=div["background_color"].get("color"))
        it("an element's own group wins", expect="Screen-Specific",
           actual=pd.props("screen")["screen"]["group"])
        it("svg shapes by their element names", expect="SVG Shape-Specific",
           actual=pd.props("rect")["x"]["group"])
        it("an unknown element", expect={}, actual=pd.props("nope"))
        it("key on every element", expect=True,
           actual=all("key" in pd.props(e) for e in ("div", "text", "screen", "window")))
        it("not what an element positions itself by", expect=False,
           actual="anchor" in pd.props("window"))
        it("window takes drag_title_bar_only", expect=True,
           actual="drag_title_bar_only" in VALID_ELEMENT_PROP_TYPES["window"])
        # Undocumented on purpose: taken but read by nothing (cursor, text's
        # text, switch's SVG ones), set by ui_elements itself (element_type),
        # or only tinting the highlight (checkbox's fill and stroke)
        unread = {"cursor", "element_type", ("text", "text"), ("switch", "fill"),
                  ("switch", "stroke"), ("switch", "stroke_linecap"),
                  ("switch", "stroke_linejoin"), ("switch", "view_box"),
                  ("checkbox", "fill"), ("checkbox", "stroke")}
        names = {"svg_" + s: s for s in ("path", "rect", "circle", "line", "polyline", "polygon")}
        it("every property documented", expect=[], actual=sorted(
            f"{e}.{p}" for e in VALID_ELEMENT_PROP_TYPES
            for p, entry in pd.props(names.get(e, e)).items()
            if not entry["group"] and p not in unread and (e, p) not in unread))
        done()
