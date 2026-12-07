"""Every property's group, type, default and description, as
docs/properties.md shows them: its tables are made from this
(`markdown`), and user.ui_elements_props reads it. Cells are
markdown, as the docs have them."""

# (group, the elements it's for, () for all, [(property, type, default,
# description)]). An element's own group wins over a general one
GROUPS = [
    ('Layout', (), [
        ('align_items', '"center", "flex_start", "flex_end", "stretch"', '"stretch"',
         'How items are aligned in the cross axis'),
        ('align_self', '"center", "flex_start", "flex_end", "stretch"', 'None',
         'Align self in the cross axis. On an absolute or fixed node with no `top`/`bottom`: where it sits vertically in its parent'),
        ('flex', 'int', 'None',
         '`1` to stretch fully.'),
        ('flex_direction', '"row", "column"', '"column"',
         '"row" to align items horizontally, "column" to align items vertically. Note that the default is "column", which is different than HTML/CSS which defaults to "row".'),
        ('gap', 'int', 'None',
         'Gap between children. Always applicable since every element is flex'),
        ('justify_content', '"center", "flex_start", "flex_end", "space_between", "space_evenly"', '"flex_start"',
         'Justify content in the main axis'),
        ('justify_self', '"center", "flex_start", "flex_end"', 'None',
         'On an absolute or fixed node with no `left`/`right`: where it sits horizontally in its parent. Ignored in flex layout, like CSS'),
    ]),
    ('Sizing', (), [
        ('height', 'Union[int, str, float]', '0',
         'int/float value, or you can specify "100%" as a string.'),
        ('max_height', 'int', 'None',
         'Max height'),
        ('max_width', 'int', 'None',
         'Max width'),
        ('min_height', 'int', 'None',
         'Min height'),
        ('min_width', 'int', 'None',
         'Min width'),
        ('width', 'Union[int, str, float]', '0',
         'int/float value, or you can specify "100%" as a string.'),
    ]),
    ('Spacing', (), [
        ('margin', 'int \\| "auto"', '0',
         'Uniform margin width. "auto" absorbs remaining space in flex containers'),
        ('margin_bottom', 'int \\| "auto"', '0',
         'Bottom margin'),
        ('margin_left', 'int \\| "auto"', '0',
         'Left margin'),
        ('margin_right', 'int \\| "auto"', '0',
         'Right margin'),
        ('margin_top', 'int \\| "auto"', '0',
         'Top margin'),
        ('margin_x', 'int \\| "auto"', '0',
         'Left and right margin shorthand'),
        ('margin_y', 'int \\| "auto"', '0',
         'Top and bottom margin shorthand'),
        ('padding', 'int', '0',
         'Uniform padding width'),
        ('padding_bottom', 'int', '0',
         'Bottom padding'),
        ('padding_left', 'int', '0',
         'Left padding'),
        ('padding_right', 'int', '0',
         'Right padding'),
        ('padding_top', 'int', '0',
         'Top padding'),
    ]),
    ('Border', (), [
        ('border_color', 'str', '"#555555"',
         'Border color. Use 6-char hex ("#FFFFFF") or 8-char with opacity ("#FFFFFFFF" for fully visible, "#FFFFFF00" for invisible)'),
        ('border_bottom', 'int', '0',
         'Bottom border width'),
        ('border_left', 'int', '0',
         'Left border width'),
        ('border_radius', 'Union[int, float, tuple]', '0',
         'For rounded corners. Can be a single int for uniform radius, or a tuple of 4 values `(top_left, top_right, bottom_right, bottom_left)` for per-corner radii. Example: `border_radius=20` or `border_radius=(30, 10, 30, 10)`'),
        ('border_right', 'int', '0',
         'Right border width'),
        ('border_top', 'int', '0',
         'Top border width'),
        ('border_width', 'int', 'None',
         'Uniform border width value (shorthand)'),
    ]),
    ('Color & Visual', (), [
        ('background', 'str', 'None',
         'Background with gradient support. Plain color: `background="FF0000"`. Linear gradient: `background="linear_gradient(to_right, FF0000, 0000FF)"`. Directions: `to_right`, `to_left`, `to_bottom` (default), `to_top`, `to_bottom_right`, `to_bottom_left`, `to_top_right`, `to_top_left`, or angle like `45deg`.'),
        ('background_color', 'str', 'None',
         'Background color. Use 6-char hex ("#FFFFFF") or 8-char with opacity ("#FFFFFFFF" for fully visible, "#FFFFFF00" for invisible). Also supports color names like "red", "blue", etc.'),
        ('color', 'str', '"#FFFFFF"',
         'Text color - Cascades to children. Use 6-char hex ("#FFFFFF") or 8-char with opacity ("#FFFFFFFF" for fully visible, "#FFFFFF00" for invisible)'),
        ('drop_shadow', 'tuple[int, int, int, int, str]', 'None',
         'Drop shadow as `(x_offset, y_offset, blur_x, blur_y, color)`'),
        ('opacity', 'float', 'None',
         'For example `0.7`. Affects children as well. To only affect one node, use 8-char hex color with opacity instead (e.g., "#FFFFFF80" for 50% opacity)'),
    ]),
    ('Positioning', (), [
        ('anchor', '"top_left", "top", "top_right", "left", "center", "right", "bottom_left", "bottom", "bottom_right"', 'None',
         'Puts the node\'s matching point on its parent\'s: `"bottom_right"` puts its bottom right corner on the parent\'s. Shorthand for `justify_self` + `align_self`, implies `position="absolute"`, replaces `left`/`right`/`top`/`bottom`. Offset with `translate`. Measured from the parent\'s border edge, like `left`/`right`. Doesn\'t re-anchor after `set_text`, so give right or center anchored text a fixed width. Not on `window` or `cursor`, and not through `style()`'),
        ('bottom', 'Union[int, str, float]', 'None',
         'Used with `"position"` property. Inset from the bottom. e.g. `0`, `50`, `"25%"`, `"100%"`'),
        ('left', 'Union[int, str, float]', 'None',
         'Used with `"position"` property. Inset from the left. e.g. `0`, `50`, `"25%"`, `"100%"`'),
        ('position', '"static", "relative", "absolute", "fixed"', '"static"',
         'Positioning of element.'),
        ('right', 'Union[int, str, float]', 'None',
         'Used with `"position"` property. Inset from the right. e.g. `0`, `50`, `"25%"`, `"100%"`'),
        ('top', 'Union[int, str, float]', 'None',
         'Used with `"position"` property. Inset from the top. e.g. `0`, `50`, `"25%"`, `"100%"`'),
        ('translate', 'tuple', 'None',
         '`(x, y)` shift after layout, positive is right/down. Moves the node and its children, not its siblings. Any position, not on `window` or SVG shapes. Percentages are of the node\'s own size: `("-50%", 0)`'),
        ('z_index', 'int', '0',
         'higher value will render on top of lower values. Cascades to children'),
    ]),
    ('Overflow & Scrolling', (), [
        ('overflow', '"visible", "hidden", "scroll", "auto"', '"visible"',
         'Behavior of content that exceeds bounds'),
        ('overflow_x', '"visible", "hidden", "scroll", "auto"', '"visible"',
         'Behavior of content that exceeds bounds in x direction'),
        ('overflow_y', '"visible", "hidden", "scroll", "auto"', '"visible"',
         'Behavior of content that exceeds bounds in y direction'),
        ('scroll_bar', '"overlay", "visible"', '"overlay"',
         'Scrollbar display mode. `"overlay"` floats over content and auto-hides after idle. `"visible"` always shows and reserves layout space.'),
    ]),
    ('Text & Font', (), [
        ('font_family', 'str', '""',
         'Font family'),
        ('font_size', 'Union[int, float]', '16',
         'Font size'),
        ('font_style', '"normal", "italic"', '"normal"',
         'Font style'),
        ('font_weight', '"light", "normal", "medium", "semibold", "bold", "black" (or 100-900)', '"normal"',
         'Font weight. Resolves to a real installed face when one exists, and is synthesized otherwise'),
        ('for_id', 'str', 'None',
         'Associates a label with an input (for `text` element)'),
        ('selectable', 'bool', 'False',
         'Enable text selection by click-and-drag (for `text` element)'),
        ('selection_color', 'str', '"4488FF88"',
         'Highlight color for selected text (for `text` element)'),
        ('stroke_color', 'str', 'None',
         'Text stroke/outline color (for `text` element)'),
        ('stroke_width', 'Union[int, float]', 'None',
         'Text stroke/outline width (for `text` element)'),
        ('text_align', '"left", "center", "right"', '"left"',
         'Text alignment'),
        ('white_space', '"normal", "nowrap"', '"normal"',
         '`"normal"` wraps text to container width. `"nowrap"` prevents wrapping.'),
    ]),
    ('Interaction', (), [
        ('autofocus', 'bool', 'False',
         'Autofocus for `input_text`, `textarea`, or `button`'),
        ('disabled', 'bool', 'False',
         'Whether element is disabled (for interactive elements)'),
        ('disabled_style', 'dict', 'None',
         'Style overrides when disabled'),
        ('draggable', 'bool', 'False',
         'Whether element can be dragged. Any number per tree; one without an `id` gets one assigned. See [Drag](concepts/drag.md)'),
        ('drag_handle', 'bool', 'False',
         'Treat this area as the drag handle for the nearest draggable above it'),
        ('drag_bounds', 'str \\| tuple', 'None',
         'Keep a drag or resize inside `"root"` (the root\'s area: its screen for `screen`, the window for `active_window`) or `(x, y, width, height)` in screen pixels. See [Drag](concepts/drag.md)'),
        ('on_change', 'callable', 'None',
         'On change callback, for `input_text`, `textarea`, `select`, `checkbox`, `switch`. Accepts 1 event argument.'),
        ('on_click', 'callable', 'None',
         'On click callback, for `button`. Accepts 1 event argument.'),
        ('on_drag_end', 'callable', 'None',
         'Callback when a draggable is dropped, not on Esc. Accepts 1 event argument with `id`, `dx` and `dy`, how far that drag moved it, unscaled.'),
        ('on_resize_end', 'callable', 'None',
         'Callback when a resize drag ends. Accepts 1 event argument with `id`, `width`, `height` and `edge`.'),
        ('resizable', 'bool \\| str \\| list', 'False',
         'Drag an element\'s edges to resize. `True` is all four, or name them: `"right"`, `["right", "bottom"]`. Clamped by `min_width`/`max_width`/`min_height`/`max_height`. Lasts until the UI hides. See [Drag](concepts/drag.md)'),
        ('value', 'str', 'None',
         'Value of `input_text`, `textarea`, or `select`'),
        ('placeholder', 'str', '""',
         'Placeholder hint text for `input_text`, `textarea`, or `select`, shown when empty/unfocused'),
        ('placeholder_color', 'str', '"FFFFFF55"',
         'Color of placeholder text'),
        ('selection_color', 'str', '"4488FF88"',
         'Selection highlight color for `input_text` and `textarea`'),
        ('cursor_color', 'str', 'None',
         'Cursor (caret) color for `input_text` and `textarea`. Falls back to `color`'),
    ]),
    ('Focus & Highlight', (), [
        ('focus_outline_color', 'str', '"#FFFFFF"',
         'Focus outline color - for keyboard accessibility and after you have interacted with an element. Cascades to children. Use 8-char hex for opacity'),
        ('focus_outline_width', 'Union[int, float]', '1.5',
         'Focus outline width - for keyboard accessibility and after you have interacted with an element. Cascades to children'),
        ('highlight_color', 'str', '`{color}33`',
         'Highlight color (on hover/interaction). Cascades to children. Defaults to text color with 20% opacity'),
        ('highlight_style', 'dict', 'None',
         'Style overrides when highlighted, instead of the `highlight_color` overlay. Valid keys: `background_color`, `border_color`, `color`, `fill`, `stroke`. Animates smoothly when `transition` is also set. Auto-generated for interactive nodes with `transition` + color properties'),
        ('hint_offset', 'tuple', 'None',
         "Custom (x, y) offset for voice hint position relative to the element's padding rect. Overrides the default hint placement"),
    ]),
    ('Identification', (), [
        ('class_name', 'str', 'None',
         'CSS-like class name for styling/identification'),
        ('id', 'str', 'None',
         'Unique identifier for the element'),
        ('key', 'str', 'None',
         'Key for element identity in lists (for reconciliation)'),
    ]),
    ('Window-Specific', ('window',), [
        ('close_on_click_outside', 'bool', 'False',
         'Close the window when a mouse press lands outside it'),
        ('flash_on_minimize', 'bool \\| str \\| dict', 'True',
         'Wash the window as it minimizes, so the collapse is noticed. A colour string or `{"color", "duration"}` overrides the default `"FFFFFF59"` over 450ms'),
        ('drag_title_bar_only', 'bool', 'True',
         'Whether window can only be dragged by title bar'),
        ('icon', 'Union[str, SVG element]', 'None',
         'Window icon in the title bar. Pass a built-in icon name string or a custom SVG element. Auto-scales to match title font size'),
        ('minimize_on_click_outside', 'bool', 'False',
         'Minimize the window when a mouse press lands outside it. No-op if already minimized'),
        ('minimized', 'bool', 'False',
         'Whether window is minimized'),
        ('minimized_body', 'callable', 'None',
         'Function that returns alternate body when minimized'),
        ('minimized_style', 'dict', 'None',
         'Style overrides when minimized'),
        ('on_click_outside', 'callable', 'None',
         'Callback when a mouse press lands outside the window. Runs after `minimize_on_click_outside` / `close_on_click_outside`, if either is set'),
        ('on_close', 'callable', 'None',
         'Callback when window is closed'),
        ('on_minimize', 'callable', 'None',
         'Callback when window is minimized'),
        ('on_restore', 'callable', 'None',
         'Callback when window is restored from minimized state'),
        ('show_close', 'bool', 'True',
         'Whether to show close button'),
        ('show_minimize', 'bool', 'True',
         'Whether to show minimize button'),
        ('show_title_bar', 'bool', 'True',
         'Whether to show title bar'),
        ('title', 'str', 'None',
         'Window title text'),
        ('title_bar_style', 'dict', 'None',
         'Style overrides for title bar'),
    ]),
    ('Textarea-Specific', ('textarea',), [
        ('id', 'str', 'Required',
         'Unique identifier for the textarea'),
        ('rows', 'int', '3',
         'Number of visible text rows (determines height)'),
        ('value', 'str', '""',
         'Initial text content'),
        ('placeholder', 'str', '""',
         'Hint text shown when empty and unfocused'),
        ('placeholder_color', 'str', '"FFFFFF55"',
         'Color of placeholder text'),
        ('selection_color', 'str', '"4488FF88"',
         'Selection highlight color'),
        ('cursor_color', 'str', 'None',
         'Cursor (caret) color. Falls back to `color`'),
        ('on_change', 'callable', 'None',
         'Callback when text changes. Receives `ChangeEvent`'),
        ('autofocus', 'bool', 'False',
         'Auto-focus on mount'),
    ]),
    ('Data Table-Specific', ('data_table',), [
        ('id', 'str', 'Required',
         'Unique identifier for the data table'),
        ('columns', 'list', 'Required',
         'List of column defs: `{"key": str, "label": str, "sortable": bool, "width": int, "align": str, "render": callable}`'),
        ('data', 'list', '[]',
         'List of row dicts'),
        ('on_select', 'callable', 'None',
         'Callback when a row is clicked. Receives `DataTableSelectEvent(row, index, id)`'),
        ('on_change', 'callable', 'None',
         'Callback when multi-select selection changes. Receives `DataTableChangeEvent(selected_rows, id)`'),
        ('multi_select', 'bool', 'False',
         'Enable checkbox multi-select mode'),
        ('row_key', 'str', 'None',
         'Unique key field in row dicts for tracking selection (falls back to index)'),
        ('searchable', 'bool', 'True',
         'Show search input above the table'),
        ('search_placeholder', 'str', '"Search..."',
         'Placeholder text for search input'),
        ('sort_key', 'str', 'None',
         'Initial sort column key'),
        ('sort_direction', 'str', '"asc"',
         'Initial sort direction ("asc" or "desc")'),
        ('body_height', 'int \\| str', 'None',
         'Fixed height for the scrollable body'),
        ('header_background_color', 'str', '"222222"',
         'Header row background color'),
        ('header_color', 'str', '"BBBBBB"',
         'Header text color'),
        ('row_background_color', 'str', '"00000000"',
         'Default row background color'),
        ('stripe_background_color', 'str', '"FFFFFF08"',
         'Alternating row stripe color'),
        ('selected_background_color', 'str', '"67A4FF22"',
         'Background color for selected rows (multi-select)'),
        ('row_hint_offset', 'tuple', '(4, 4)',
         'Custom (x, y) offset for voice hint position on data table rows'),
    ]),
    ('Select-Specific', ('select',), [
        ('id', 'str', 'Required',
         'Unique identifier for the select'),
        ('options', 'list', 'Required',
         'List of options. Can be strings `["Red", "Blue"]` or dicts `[{"label": "Red", "value": "r"}]`'),
        ('value', 'str', '""',
         'Currently selected value'),
        ('placeholder', 'str', '"Select..."',
         'Hint text shown when no value is selected'),
        ('placeholder_color', 'str', '"FFFFFF55"',
         'Color of placeholder text'),
        ('on_change', 'callable', 'None',
         'Callback when selection changes. Receives `ChangeEvent`'),
    ]),
    ('Checkbox-Specific', ('checkbox',), [
        ('checked', 'bool', 'False',
         'Whether checkbox is checked'),
        ('on_change', 'callable', 'None',
         'Callback when checked state changes'),
    ]),
    ('Switch-Specific', ('switch',), [
        ('animated', 'bool', 'False',
         'Enable smooth transition animation for thumb and track color'),
        ('checked', 'bool', 'False',
         'Whether switch is on'),
        ('on_change', 'callable', 'None',
         'Callback when switch state changes. Receives `SwitchEvent(checked, id)`'),
        ('size', 'int', '14',
         'Scale factor for switch dimensions'),
    ]),
    ('Link-Specific', ('link',), [
        ('close_on_click', 'bool', 'False',
         'Whether to close UI when link is clicked'),
        ('minimize_on_click', 'bool', 'False',
         'Whether to minimize UI when link is clicked'),
        ('url', 'str', 'None',
         'URL to open when clicked'),
    ]),
    ('Table-Specific', ('table', 'tr', 'th', 'td'), [
        ('colspan', 'int', '1',
         'Number of columns cell should span (for `td`, `th`)'),
    ]),
    ('Icon-Specific', ('icon',), [
        ('name', 'str', 'Required',
         'Icon name (see icons documentation for available icons)'),
        ('size', 'Union[int, float]', '24',
         'Icon size (affects both width and height)'),
        ('fill', 'Union[str, bool]', 'None',
         'Fill color. Use `False` for no fill. Use 8-char hex for opacity'),
        ('stroke', 'Union[str, bool]', 'None',
         'Stroke color. Use `False` for no stroke. Use 8-char hex for opacity'),
        ('stroke_width', 'Union[int, float]', 'None',
         'Stroke width'),
        ('stroke_linecap', '"butt", "round", "square"', 'None',
         'Stroke line cap'),
        ('stroke_linejoin', '"miter", "round", "bevel"', 'None',
         'Stroke line join'),
    ]),
    ('Cursor-Specific', ('cursor',), [
        ('refresh_rate', 'int', '16',
         'Update frequency in milliseconds for `cursor` element (16ms ≈ 60fps)'),
    ]),
    ('Screen-Specific', ('screen',), [
        ('screen', 'int', '0',
         'Specify the screen index, only applicable to `screen` element'),
    ]),
    ('SVG-Specific', ('svg', 'svg_path', 'svg_rect', 'svg_circle', 'svg_line', 'svg_polyline', 'svg_polygon'), [
        ('fill', 'Union[str, bool]', 'None',
         'Fill color. Use `False` for no fill. Use 8-char hex for opacity'),
        ('size', 'Union[int, float]', '24',
         'affects both width and height (for `svg` element)'),
        ('stroke', 'Union[str, bool]', 'None',
         'Stroke color. Use `False` for no stroke. Use 8-char hex for opacity'),
        ('stroke_linecap', '"butt", "round", "square"', '"round"',
         'Stroke line cap'),
        ('stroke_linejoin', '"miter", "round", "bevel"', '"round"',
         'Stroke line join'),
        ('stroke_width', 'Union[int, float]', '2',
         'Stroke width'),
        ('view_box', 'str', '"0 0 24 24"',
         'View box'),
    ]),
]


def markdown() -> str:
    """docs/properties.md from its first table on: a `##` and a table per
    group."""
    parts = []
    for group, _elements, rows in GROUPS:
        lines = [f"## {group} Properties", "",
                 "| Property | Type | Default | Description |", "| -- | -- | -- | -- |"]
        lines += ["| " + " | ".join(row) + " |" for row in rows]
        parts.append("\n".join(lines))
    return "\n\n".join(parts) + "\n"


def _element_key(element: str) -> str:
    """An element's name, as ui_elements(...) takes it, to its key in
    VALID_ELEMENT_PROP_TYPES: svg's shapes are svg_ there."""
    from .elements import element_svg_collection_full
    if element != "svg" and element in element_svg_collection_full:
        return f"svg_{element}"
    return element


def _type_text(annotation) -> str:
    """`Union[int, str]`, `tuple[int, int]`, `int`: names without their
    modules."""
    args = getattr(annotation, "__args__", None)
    if args:
        origin = getattr(annotation, "__origin__", None)
        name = getattr(annotation, "_name", None) or getattr(origin, "__name__", str(origin))
        return f"{name}[{', '.join(_type_text(a) for a in args)}]"
    return getattr(annotation, "__name__", None) or str(annotation).replace("typing.", "")


def props(element: str) -> dict:
    """Every property `element` takes, in the docs' order, then any the
    docs don't have yet, by name."""
    from .properties import COLOR_PROPERTIES, VALID_ELEMENT_PROP_TYPES
    from .value_types import types
    valid = VALID_ELEMENT_PROP_TYPES.get(_element_key(element))
    if not valid:
        return {}
    sets = {p: f"ui_elements.{name}" for name, s in types().items() for p in s.get("props", ())}
    # prop -> (order, group, default, desc); an element's own group wins
    found = {}
    for g, (group, elements, rows) in enumerate(GROUPS):
        if elements and element not in elements:
            continue
        for r, (prop, _type, default, desc) in enumerate(rows):
            if prop in valid and (elements or prop not in found):
                found[prop] = ((g, r), group, default, desc)
    order = sorted(found, key=lambda p: found[p][0]) + sorted(set(valid) - set(found))
    out = {}
    for prop in order:
        _at, group, default, desc = found.get(prop, (None, "", "", ""))
        entry = {"group": group, "type": _type_text(valid[prop]), "default": default,
                 "desc": desc}
        if prop in sets:
            entry["set"] = sets[prop]
        if prop in COLOR_PROPERTIES:
            entry["color"] = True
        out[prop] = entry
    return out
