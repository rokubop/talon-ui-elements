"""A text's value: a str, or a list of parts, each drawn after the last in
its own style. A part is a str, in the text's own style, or a
(str, {style}) tuple."""

PART_STYLE_KEYS = ("color", "font_weight")


def _is_styled(item) -> bool:
    return isinstance(item, tuple) and len(item) == 2 and isinstance(item[1], (dict, type(None)))


def _part(item):
    if not _is_styled(item):
        if isinstance(item, (list, tuple, dict)):
            raise TypeError(
                f"ui_elements: a text part is a str or a (str, {{style}}) tuple, not {item!r}")
        return (str(item), None)
    text, style = item
    if not style:
        return (str(text), None)
    unknown = [key for key in style if key not in PART_STYLE_KEYS]
    if unknown:
        raise ValueError(
            f"ui_elements: a text part takes {', '.join(PART_STYLE_KEYS)}, "
            f"not {', '.join(unknown)}")
    style = dict(style)
    if style.get("color") is not None:
        if not isinstance(style["color"], str):
            raise TypeError(f"ui_elements: a text part's color is a str, not {style['color']!r}")
        from .utils import hex_color
        style["color"] = hex_color(style["color"], property_name="color")
    return (str(text), style)


def normalize(value):
    """`value` as a text holds it: a str, or a list of (str, style or None).
    A list is parts, so is one (str, {style}) tuple. Anything else becomes a str."""
    if _is_styled(value):
        return [_part(value)]
    if not isinstance(value, list):
        return str(value)
    return [_part(item) for item in value]


def plain(value) -> str:
    """The characters of a text's value, its parts joined"""
    if isinstance(value, list):
        return "".join(text for text, _style in value)
    return value
