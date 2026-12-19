"""A text's value: a str, or a list of parts, each drawn after the last in
its own style. A part is a str, in the text's own style, or a
(str, {style}) tuple."""

PART_STYLE_KEYS = ("color", "font_weight")


def normalize(value):
    """`value` as a text holds it: a str, or a list of (str, style or None).
    A list is parts. Anything else becomes a str."""
    if not isinstance(value, list):
        return str(value)
    parts = []
    for item in value:
        if isinstance(item, str):
            parts.append((item, None))
        elif isinstance(item, tuple) and len(item) == 2 and isinstance(item[1], (dict, type(None))):
            style = item[1] or None
            if style:
                unknown = [key for key in style if key not in PART_STYLE_KEYS]
                if unknown:
                    raise ValueError(
                        f"ui_elements: a text part takes {', '.join(PART_STYLE_KEYS)}, "
                        f"not {', '.join(unknown)}")
                style = dict(style)
                if style.get("color"):
                    from .utils import hex_color
                    style["color"] = hex_color(style["color"], property_name="color")
            parts.append((str(item[0]), style))
        else:
            raise TypeError(
                f"ui_elements: a text part is a str or a (str, {{style}}) tuple, not {item!r}")
    return parts


def plain(value) -> str:
    """The characters of a text's value, its parts joined"""
    if isinstance(value, list):
        return "".join(text for text, _style in value)
    return value
