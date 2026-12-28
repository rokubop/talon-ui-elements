import hashlib
import inspect
import traceback
from talon import ui
from talon.skia.canvas import Canvas as SkiaCanvas
from talon.skia.paint import Paint
from talon.skia import RoundRect
from talon import skia
from talon.screen import Screen
from talon.types import Rect
from typing import Union, Callable, TypeVar
from .constants import NAMED_COLORS_TO_HEX
from .fonts import apply_text_rendering, resolve_font, text_width_cache, TEXT_WIDTH_CACHE_MAX
from .border_radius import BorderRadius, draw_manual_rounded_rect_path

debug = True

def log_trace():
    if debug:
        traceback.print_exc()

def log(*args):
    if debug:
        print("LOG:", *args)

def get_scale() -> float:
    try:
        # Lazy import to avoid circular dependencies since this is imported by many modules
        from .core.state_manager import state_manager
        from .core.store import store
        processing_tree = state_manager.get_processing_tree()
        if processing_tree and hasattr(processing_tree, 'scale'):
            return processing_tree.scale
        return store.scale
    except Exception as e:
        return 1.0

def scale_value(value: Union[int, float]) -> Union[int, float]:
    if value is None:
        return None
    try:
        scale = get_scale()
        scaled = value * scale
        return int(round(scaled)) if isinstance(value, int) else scaled
    except:
        return value

def text_paint(properties, font_weight=None) -> Paint:
    """A paint for `properties`' font, `font_weight` over its own"""
    paint = Paint()
    paint.textsize = properties.font_size
    apply_text_rendering(paint)
    font = resolve_font(
        properties.font_family,
        font_weight or properties.font_weight,
        getattr(properties, "font_style", None),
    )
    if font.typeface:
        paint.typeface = font.typeface
    if font.synthetic_bold:
        paint.font.embolden = True
    if font.synthetic_italic:
        paint.font.skew_x = -0.25
    return paint

def _draw_with_paint(c: SkiaCanvas, text, color, properties, x, y, paint):
    if properties.stroke_color:
        paint.style = paint.Style.STROKE
        paint.color = properties.stroke_color
        paint.stroke_width = properties.stroke_width or 1
        c.draw_text(str(text), x, y, paint)

    paint.style = paint.Style.FILL
    paint.color = color
    c.draw_text(str(text), x, y, paint)

def draw_text_simple(c: SkiaCanvas, text, color, properties, x, y):
    _draw_with_paint(c, text, color, properties, x, y, text_paint(properties))

def _part_paints(properties, parts) -> dict:
    """A paint for each weight the parts use, None the text's own"""
    paints = {}
    for _text, style in parts:
        weight = (style or {}).get("font_weight")
        if weight not in paints:
            paints[weight] = text_paint(properties, weight)
    return paints

def _advance(paint, properties, weight, text: str) -> float:
    """How far `text` moves the pen, its leading and trailing spaces too.
    Cached with plain texts' widths. `paint` may be a function making it,
    called only to measure"""
    if not text:
        return 0
    key = ((properties.font_size, properties.font_family, weight or properties.font_weight,
            getattr(properties, "font_style", None)), text)
    width = text_width_cache.get(key)
    if width is None:
        if callable(paint):
            paint = paint()
        width = paint.measure_text(text + "|")[0] - paint.measure_text("|")[0]
        if len(text_width_cache) >= TEXT_WIDTH_CACHE_MAX:
            text_width_cache.clear()
        text_width_cache[key] = width
    return width

def measure_text_parts(parts, properties) -> float:
    """The width of a text's parts, each in its own weight"""
    total = 0
    for text, style in parts:
        weight = (style or {}).get("font_weight")
        total += _advance(lambda: text_paint(properties, weight), properties, weight, text)
    return total

def draw_text_parts(c: SkiaCanvas, parts, color, properties, x, y):
    """A text's parts on one line from `x`, each after the last, a part's
    color and weight over the text's. Every outline goes down before any
    fill, as in one text, so a part's outline never covers the last's"""
    opacity = getattr(properties, "opacity", None)
    paints = _part_paints(properties, parts)
    placed = []
    last = len(parts) - 1
    for i, (text, style) in enumerate(parts):
        style = style or {}
        weight = style.get("font_weight")
        part_color = style.get("color") or color
        if style.get("color") and opacity is not None:
            part_color = properties._apply_opacity_to_color(
                part_color, format(int(round(opacity * 255)), '02X'))
        if text:
            placed.append((text, part_color, x, paints[weight]))
        if i < last:
            x += _advance(paints[weight], properties, weight, text)
    if properties.stroke_color:
        for text, _color, part_x, paint in placed:
            paint.style = paint.Style.STROKE
            paint.color = properties.stroke_color
            paint.stroke_width = properties.stroke_width or 1
            c.draw_text(text, part_x, y, paint)
    for text, part_color, part_x, paint in placed:
        paint.style = paint.Style.FILL
        paint.color = part_color
        c.draw_text(text, part_x, y, paint)

def get_screen(index: int = None) -> Screen:
    return ui.main_screen() if index is None else ui.screens()[index]

def _stable_value_repr(value) -> str:
    """Return a stable string for a value — avoids default object repr
    (which includes memory addresses and changes every render)."""
    if value is None or isinstance(value, (str, int, float, bool)):
        return str(value)
    if isinstance(value, (tuple, list)):
        return "[" + ",".join(_stable_value_repr(v) for v in value) + "]"
    if isinstance(value, dict):
        return "{" + ",".join(
            f"{k}:{_stable_value_repr(v)}" for k, v in sorted(value.items())
        ) + "}"
    # Fallback: type name only, so custom node/element objects don't
    # produce a new hash every render.
    return f"<{type(value).__name__}>"

def generate_hash(obj: Union[Callable, dict]) -> str:
    hasher = hashlib.sha256()

    if callable(obj):
        func_name = f"{obj.__module__}.{obj.__qualname__}"
        hasher.update(func_name.encode())
    elif isinstance(obj, str):
        return obj
    elif isinstance(obj, dict):
        for key, value in obj.items():
            if isinstance(value, str):
                hasher.update(f"{key}:{value}".encode())
            elif callable(value):
                # Handle function objects
                func_name = f"{value.__module__}.{value.__qualname__}"
                hasher.update(f"{key}:{func_name}".encode())
            else:
                hasher.update(f"{key}:{_stable_value_repr(value)}".encode())
    else:
        raise TypeError("Object must be a callable or a dictionary.")

    return hasher.hexdigest()

E = TypeVar("E")

def safe_callback(callback: Callable[[E], None], event: E) -> None:
    """If the callback has no parameters, call it without any arguments"""
    sig = inspect.signature(callback)
    if len(sig.parameters) == 0:
        callback()
    else:
        callback(event)

def get_center(rect: Rect) -> tuple[int, int]:
    return rect.x + rect.width // 2, rect.y + rect.height // 2

def _expand_shorthand_hex(color: str) -> str:
    """Expand 3-char hex to 6-char, 4-char to 8-char. Strips '#'."""
    color = color.lstrip("#")
    if len(color) == 3:
        color = color[0] * 2 + color[1] * 2 + color[2] * 2
    elif len(color) == 4:
        color = color[0] * 2 + color[1] * 2 + color[2] * 2 + color[3] * 2
    return color

def get_active_color_from_highlight_color(highlight_color: str) -> str:
    """If highlightcolor is "FFFFFF66", return "FFFFFF88"."""
    highlight_color = _expand_shorthand_hex(highlight_color)
    if len(highlight_color) < 8:
        # No alpha to raise. Slicing the last two chars off "4A9AF5" would
        # eat half the blue channel and repaint the element a new color.
        return highlight_color
    base_color = highlight_color[:-2]  # "FFFFFF"
    alpha = highlight_color[-2:]       # "66"

    new_alpha = max(0, min(255, int(alpha, 16) + 20))
    new_alpha_hex = f"{new_alpha:02X}"

    return base_color + new_alpha_hex

def is_opaque(color: str) -> bool:
    """A color with no alpha digits, or all of them full."""
    digits = color.lstrip("#")
    if len(digits) in (4, 8) and all(c in "0123456789abcdefABCDEF" for c in digits):
        return digits[-(len(digits) // 4):].lower().strip("f") == ""
    return True

def adjust_color_alpha(color: str, adjustment: int) -> str:
    """Adjust the alpha channel of a hex color with alpha.

    Args:
        color: Hex color string with alpha (e.g., "FFFFFF44")
        adjustment: Amount to add to alpha (0-255)

    Returns:
        Color with adjusted alpha (e.g., "FFFFFF44" + 15 -> "FFFFFF53")
    """
    color = _expand_shorthand_hex(color)
    base_color = color[:-2]
    alpha = int(color[-2:], 16)
    new_alpha = max(0, min(255, alpha + adjustment))
    return f"{base_color}{new_alpha:02X}"

def adjust_color_brightness(color: str, adjustment: int = 5) -> str:
    """Adjust the brightness of a hex color by a specified amount.

    Args:
        color: Hex color string (e.g., "222222" or "#222222")
        adjustment: Amount to add/subtract from each RGB component (-255 to 255)
                   Positive values brighten, negative values darken

    Returns:
        Adjusted hex color string
    """
    color = color.lstrip('#')

    if len(color) == 3:
        color = ''.join([c*2 for c in color])

    r = int(color[0:2], 16)
    g = int(color[2:4], 16)
    b = int(color[4:6], 16)

    r = max(0, min(255, r + adjustment))
    g = max(0, min(255, g + adjustment))
    b = max(0, min(255, b + adjustment))

    # Convert back to hex
    return f"{r:02X}{g:02X}{b:02X}"

def hex_color(color: str, property_name: str = None) -> str:
    """Resolve color to hex if it's a named color or validate hex format."""

    if not color or color.lower() == "none":
        return color

    # Strip leading # if present
    if color.startswith('#'):
        color = color[1:]

    if all(c in "0123456789ABCDEFabcdef" for c in color):
        # already hex - validate length
        if len(color) not in [3, 4, 6, 8]:
            prop_msg = f" for property '{property_name}'" if property_name else ""
            raise ValueError(
                f"\nInvalid color{prop_msg}: '{color}'\n"
                f"Hex colors must be 3, 4, 6, or 8 characters (got {len(color)}).\n"
                f"Valid formats: 'FFF', 'FFFF', 'FFFFFF', 'FFFFFF66' (last 2 digits = opacity)\n"
            )
        return color

    # Check for common CSS values that aren't supported
    common_css_values = ['transparent', 'inherit', 'currentcolor', 'initial', 'unset']
    if color.lower() in common_css_values:
        if color.lower() == 'transparent':
            return "00000000"
        prop_msg = f" for property '{property_name}'" if property_name else ""
        raise ValueError(
            f"\nInvalid color{prop_msg}: '{color}'\n"
            f"CSS value '{color}' is not supported.\n"
            f"For transparency, use:\n"
            f"  - 'transparent' for fully transparent\n"
            f"  - 8-character hex with alpha: 'FFFFFF66' (last 2 digits control opacity)\n"
            f"  - opacity property: opacity=0.5\n"
            f"  - Don't set background_color (buttons default to transparent background)\n"
        )

    # Try to resolve as named color
    resolved = NAMED_COLORS_TO_HEX.get(color.lower())
    if resolved:
        return resolved.lstrip('#')

    # Unknown color value
    prop_msg = f" for property '{property_name}'" if property_name else ""
    raise ValueError(
        f"\nInvalid color{prop_msg}: '{color}'\n"
        f"Use hex colors (e.g., 'FF0000', 'FFFFFF66') or named colors:\n"
        f"  {', '.join(list(NAMED_COLORS_TO_HEX.keys())[:10])}...\n"
    )

GRADIENT_DIRECTIONS = {
    "to_right":        (0.0, 0.5, 1.0, 0.5),
    "to_left":         (1.0, 0.5, 0.0, 0.5),
    "to_bottom":       (0.5, 0.0, 0.5, 1.0),
    "to_top":          (0.5, 1.0, 0.5, 0.0),
    "to_bottom_right": (0.0, 0.0, 1.0, 1.0),
    "to_bottom_left":  (1.0, 0.0, 0.0, 1.0),
    "to_top_right":    (0.0, 1.0, 1.0, 0.0),
    "to_top_left":     (1.0, 1.0, 0.0, 0.0),
}

def parse_linear_gradient(value: str):
    """Parse a linear_gradient(...) string into (direction_or_angle, colors).
    Returns a dict with 'type', 'direction' (tuple of fractions), and 'colors' (list of hex strings).
    """
    inner = value[len("linear_gradient("):-1].strip()
    parts = [p.strip() for p in inner.split(",")]
    if not parts:
        raise ValueError(f"\nlinear_gradient requires at least 2 colors.\n  Example: linear_gradient(FF0000, 0000FF)\n")

    colors = []
    direction = GRADIENT_DIRECTIONS["to_bottom"]  # CSS default

    import math
    start = 0
    first = parts[0].strip()

    if first in GRADIENT_DIRECTIONS:
        direction = GRADIENT_DIRECTIONS[first]
        start = 1
    elif first.endswith("deg"):
        try:
            angle_deg = float(first[:-3])
            angle_rad = math.radians(angle_deg)
            # CSS gradient angle: 0deg = to top, 90deg = to right
            dx = math.sin(angle_rad)
            dy = -math.cos(angle_rad)
            direction = (0.5 - dx * 0.5, 0.5 - dy * 0.5, 0.5 + dx * 0.5, 0.5 + dy * 0.5)
            start = 1
        except ValueError:
            pass

    for part in parts[start:]:
        color = hex_color(part.strip(), property_name="background (linear_gradient)")
        colors.append(color)

    if len(colors) < 2:
        raise ValueError(f"\nlinear_gradient requires at least 2 colors.\n  Example: linear_gradient(FF0000, 0000FF)\n")

    return {
        "type": "linear_gradient",
        "direction": direction,
        "colors": colors,
    }

def parse_background(value: str):
    """Parse a background property value. Returns a gradient dict or None if it's a plain color."""
    if value and isinstance(value, str) and value.startswith("linear_gradient(") and value.endswith(")"):
        return parse_linear_gradient(value)
    return None

def render_gradient_shader(gradient: dict, rect: Rect):
    """Create a Skia shader from a parsed gradient dict and a bounding rect."""
    if gradient["type"] == "linear_gradient":
        d = gradient["direction"]
        start = (rect.x + d[0] * rect.width, rect.y + d[1] * rect.height)
        end = (rect.x + d[2] * rect.width, rect.y + d[3] * rect.height)
        return skia.Shader.linear_gradient(start, end, gradient["colors"])
    return None

def get_combined_screens_rect() -> Rect:
    screens = ui.screens()
    x = min(screen.x for screen in screens)
    y = min(screen.y for screen in screens)
    max_right = max(screen.x + screen.width for screen in screens)
    max_bottom = max(screen.y + screen.height for screen in screens)
    width = max_right - x
    height = max_bottom - y
    return Rect(x, y, width, height)

def subtract_rect(outer: Rect, inner: Rect) -> list[Rect]:
    rects = []

    if inner.top > outer.top:
        rects.append(Rect(outer.left, outer.top, outer.width, inner.top - outer.top))

    if inner.bot < outer.bot:
        rects.append(Rect(outer.left, inner.bot, outer.width, outer.bot - inner.bot))

    if inner.left > outer.left:
        rects.append(Rect(outer.left, inner.top, inner.left - outer.left, inner.height))

    if inner.right < outer.right:
        rects.append(Rect(inner.right, inner.top, outer.right - inner.right, inner.height))

    return rects

def find_closest_parent_with_id(node):
    """Find the closest parent node that has an ID."""
    current_node = node
    while current_node:
        if current_node.id:
            return current_node
        current_node = current_node.parent_node
    return None

def draw_rect(canvas: SkiaCanvas, rect: Rect, border_radius: Union[int, float, tuple, BorderRadius, None] = None):
    """
    Uses canvas.draw_rect, canvas.draw_rrect, or canvas.draw_path based on border_radius.
    """
    if not border_radius:
        canvas.draw_rect(rect)
        return

    # Convert to BorderRadius if needed
    if isinstance(border_radius, (int, float)):
        br = BorderRadius(border_radius)
    elif isinstance(border_radius, tuple):
        br = BorderRadius(border_radius)
    elif isinstance(border_radius, BorderRadius):
        br = border_radius
    else:
        # Unknown type, default to no radius
        canvas.draw_rect(rect)
        return

    # Render with appropriate method
    if br.is_uniform():
        # Fast path: use native round rect
        canvas.draw_rrect(RoundRect.from_rect(rect, x=br.top_left, y=br.top_left))
    else:
        # Per-corner radii: manually construct path
        path = draw_manual_rounded_rect_path(rect, br)
        canvas.draw_path(path)