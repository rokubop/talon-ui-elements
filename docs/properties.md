# Properties

Properties go inside parentheses after the element name. For example, `div(width="100%", background_color="red")[...]`. If there are no properties, use an empty call `div()[...]`.

Properties mostly match standard CSS properties.

<!-- The tables below are src/property_docs.py's GROUPS, which user.ui_elements_props reads: change a row in both. tests/test_types.py checks they match. -->

- [Properties](#properties)
  - [Layout Properties](#layout-properties)
  - [Sizing Properties](#sizing-properties)
  - [Spacing Properties](#spacing-properties)
  - [Border Properties](#border-properties)
  - [Color \& Visual Properties](#color--visual-properties)
  - [Positioning Properties](#positioning-properties)
  - [Overflow \& Scrolling Properties](#overflow--scrolling-properties)
  - [Text \& Font Properties](#text--font-properties)
  - [Interaction Properties](#interaction-properties)
  - [Focus \& Highlight Properties](#focus--highlight-properties)
  - [Transition Properties](#transition-properties)
  - [Identification Properties](#identification-properties)
  - [Window-Specific Properties](#window-specific-properties)
  - [Textarea-Specific Properties](#textarea-specific-properties)
  - [Data Table-Specific Properties](#data-table-specific-properties)
  - [Select-Specific Properties](#select-specific-properties)
  - [Checkbox-Specific Properties](#checkbox-specific-properties)
  - [Switch-Specific Properties](#switch-specific-properties)
  - [Button-Specific Properties](#button-specific-properties)
  - [Form-Specific Properties](#form-specific-properties)
  - [Modal-Specific Properties](#modal-specific-properties)
  - [Code-Specific Properties](#code-specific-properties)
  - [Link-Specific Properties](#link-specific-properties)
  - [Table-Specific Properties](#table-specific-properties)
  - [Icon-Specific Properties](#icon-specific-properties)
  - [Cursor-Specific Properties](#cursor-specific-properties)
  - [Screen-Specific Properties](#screen-specific-properties)
  - [SVG-Specific Properties](#svg-specific-properties)
  - [SVG Shape-Specific Properties](#svg-shape-specific-properties)

## Layout Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| align_items | "center", "flex_start", "flex_end", "stretch" | "stretch" | How items are aligned in the cross axis |
| align_self | "center", "flex_start", "flex_end", "stretch" | None | Align self in the cross axis. On an absolute or fixed node with no `top`/`bottom`: where it sits vertically in its parent |
| flex | int | None | `1` to stretch fully. |
| flex_direction | "row", "column" | "column" | "row" to align items horizontally, "column" to align items vertically. Note that the default is "column", which is different than HTML/CSS which defaults to "row". |
| flex_shrink | int | None | `0` keeps its size along its parent's main axis when space runs short, instead of shrinking to fit |
| flex_wrap | bool \| "wrap" | False | `True` or `"wrap"` puts children on a new line when they don't fit. Wraps at the node's `width` in a row, its `height` in a column, so it needs one. Children keep their own sizes |
| gap | int | None | Gap between children. Always applicable since every element is flex |
| justify_content | "center", "flex_start", "flex_end", "space_between", "space_evenly" | "flex_start" | Justify content in the main axis |
| justify_self | "center", "flex_start", "flex_end" | None | On an absolute or fixed node with no `left`/`right`: where it sits horizontally in its parent. Ignored in flex layout, like CSS |

## Sizing Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| height | Union[int, str, float] | 0 | int/float value, or you can specify "100%" as a string. |
| max_height | int | None | Max height |
| max_width | int | None | Max width |
| min_height | int | None | Min height |
| min_width | int | None | Min width |
| width | Union[int, str, float] | 0 | int/float value, or you can specify "100%" as a string. |

## Spacing Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| margin | int \| "auto" | 0 | Uniform margin width. "auto" absorbs remaining space in flex containers |
| margin_bottom | int \| "auto" | 0 | Bottom margin |
| margin_left | int \| "auto" | 0 | Left margin |
| margin_right | int \| "auto" | 0 | Right margin |
| margin_top | int \| "auto" | 0 | Top margin |
| margin_x | int \| "auto" | 0 | Left and right margin shorthand |
| margin_y | int \| "auto" | 0 | Top and bottom margin shorthand |
| padding | int | 0 | Uniform padding width |
| padding_bottom | int | 0 | Bottom padding |
| padding_left | int | 0 | Left padding |
| padding_right | int | 0 | Right padding |
| padding_top | int | 0 | Top padding |

## Border Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| border | int | 0 | Uniform border width. `border_width` wins when both are set |
| border_color | str | "#555555" | Border color. Use 6-char hex ("#FFFFFF") or 8-char with opacity ("#FFFFFFFF" for fully visible, "#FFFFFF00" for invisible) |
| border_bottom | int | 0 | Bottom border width |
| border_bottom_color | str | None | Bottom border color. Falls back to `border_color` |
| border_bottom_left_radius | Union[int, float] | 0 | Bottom left corner radius. Wins over `border_radius` for that corner |
| border_bottom_right_radius | Union[int, float] | 0 | Bottom right corner radius. Wins over `border_radius` for that corner |
| border_left | int | 0 | Left border width |
| border_left_color | str | None | Left border color. Falls back to `border_color` |
| border_radius | Union[int, float, tuple] | 0 | For rounded corners. Can be a single int for uniform radius, or a tuple of 4 values `(top_left, top_right, bottom_right, bottom_left)` for per-corner radii. Example: `border_radius=20` or `border_radius=(30, 10, 30, 10)` |
| border_right | int | 0 | Right border width |
| border_right_color | str | None | Right border color. Falls back to `border_color` |
| border_top | int | 0 | Top border width |
| border_top_color | str | None | Top border color. Falls back to `border_color` |
| border_top_left_radius | Union[int, float] | 0 | Top left corner radius. Wins over `border_radius` for that corner |
| border_top_right_radius | Union[int, float] | 0 | Top right corner radius. Wins over `border_radius` for that corner |
| border_width | int | None | Uniform border width value (shorthand) |

## Color & Visual Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| background | str | None | Background with gradient support. Plain color: `background="FF0000"`. Linear gradient: `background="linear_gradient(to_right, FF0000, 0000FF)"`. Directions: `to_right`, `to_left`, `to_bottom` (default), `to_top`, `to_bottom_right`, `to_bottom_left`, `to_top_right`, `to_top_left`, or angle like `45deg`. |
| background_color | str | None | Background color. Use 6-char hex ("#FFFFFF") or 8-char with opacity ("#FFFFFFFF" for fully visible, "#FFFFFF00" for invisible). Also supports color names like "red", "blue", etc. |
| color | str | "#FFFFFF" | Text color - Cascades to children. Use 6-char hex ("#FFFFFF") or 8-char with opacity ("#FFFFFFFF" for fully visible, "#FFFFFF00" for invisible) |
| drop_shadow | tuple[int, int, int, int, str] | None | Drop shadow as `(x_offset, y_offset, blur_x, blur_y, color)` |
| opacity | float | None | For example `0.7`. Affects children as well. To only affect one node, use 8-char hex color with opacity instead (e.g., "#FFFFFF80" for 50% opacity) |

## Positioning Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| anchor | "top_left", "top", "top_right", "left", "center", "right", "bottom_left", "bottom", "bottom_right" | None | Puts the node's matching point on its parent's: `"bottom_right"` puts its bottom right corner on the parent's. Shorthand for `justify_self` + `align_self`, implies `position="absolute"`, replaces `left`/`right`/`top`/`bottom`. Offset with `translate`. Measured from the parent's border edge, like `left`/`right`. Doesn't re-anchor after `set_text`, so give right or center anchored text a fixed width. Not on `window` or `cursor`, and not through `style()` |
| bottom | Union[int, str, float] | None | Used with `"position"` property. Inset from the bottom. e.g. `0`, `50`, `"25%"`, `"100%"` |
| left | Union[int, str, float] | None | Used with `"position"` property. Inset from the left. e.g. `0`, `50`, `"25%"`, `"100%"` |
| position | "static", "relative", "absolute", "fixed" | "static" | Positioning of element. |
| right | Union[int, str, float] | None | Used with `"position"` property. Inset from the right. e.g. `0`, `50`, `"25%"`, `"100%"` |
| top | Union[int, str, float] | None | Used with `"position"` property. Inset from the top. e.g. `0`, `50`, `"25%"`, `"100%"` |
| translate | tuple | None | `(x, y)` shift after layout, positive is right/down. Moves the node and its children, not its siblings. Any position, not on `window` or SVG shapes. Percentages are of the node's own size: `("-50%", 0)` |
| z_index | int | 0 | higher value will render on top of lower values. Cascades to children |

## Overflow & Scrolling Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| overflow | "visible", "hidden", "scroll", "auto" | "visible" | Behavior of content that exceeds bounds |
| overflow_x | "visible", "hidden", "scroll", "auto" | "visible" | Behavior of content that exceeds bounds in x direction |
| overflow_y | "visible", "hidden", "scroll", "auto" | "visible" | Behavior of content that exceeds bounds in y direction |
| scroll_bar | "overlay", "visible" | "overlay" | Scrollbar display mode. `"overlay"` floats over content and auto-hides after idle. `"visible"` always shows and reserves layout space. |
| scroll_buttons | bool | True | Buttons at a scrolling node's edges while there's more to scroll that way. `False` hides them |
| scroll_buttons_style | dict | None | Scroll buttons' look. Keys: `size`, `background_color`, `hover_background_color`, `border_color`, `icon_color` |

## Text & Font Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| font_family | str | "" | Font family |
| font_size | Union[int, float] | 16 | Font size |
| font_style | "normal", "italic" | "normal" | Font style |
| font_weight | "light", "normal", "medium", "semibold", "bold", "black" (or 100-900) | "normal" | Font weight. Resolves to a real installed face when one exists, and is synthesized otherwise |
| for_id | str | None | Associates a label with an input (for `text` element) |
| selectable | bool | False | Enable text selection by click-and-drag (for `text` element) |
| selection_color | str | "4488FF88" | Highlight color for selected text (for `text` element) |
| stroke_color | str | None | Text stroke/outline color (for `text` element) |
| stroke_width | Union[int, float] | None | Text stroke/outline width (for `text` element) |
| text_align | "left", "center", "right" | "left" | Text alignment |
| white_space | "normal", "nowrap" | "normal" | `"normal"` wraps text to container width. `"nowrap"` prevents wrapping. |

## Interaction Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| autofocus | bool | False | Autofocus for `input_text`, `textarea`, or `button` |
| disabled | bool | False | Whether element is disabled (for interactive elements) |
| disabled_style | dict | None | Style overrides when disabled |
| draggable | bool | False | Whether element can be dragged. Any number per tree; one without an `id` gets one assigned. See [Drag](concepts/drag.md) |
| drag_handle | bool | False | Treat this area as the drag handle for the nearest draggable above it |
| drag_bounds | str \| tuple | None | Keep a drag or resize inside `"root"` (the root's area: its screen for `screen`, the window for `active_window`) or `(x, y, width, height)` in screen pixels. See [Drag](concepts/drag.md) |
| on_change | callable | None | On change callback, for `input_text`, `textarea`, `select`, `checkbox`, `switch`. Accepts 1 event argument. |
| on_click | callable | None | On click callback, for `button`. Accepts 1 event argument. |
| on_drag_end | callable | None | Callback when a draggable is dropped, not on Esc. Accepts 1 event argument with `id`, `dx` and `dy`, how far that drag moved it, unscaled. |
| on_resize_end | callable | None | Callback when a resize drag ends. Accepts 1 event argument with `id`, `width`, `height` and `edge`. |
| resizable | bool \| str \| list | False | Drag an element's edges to resize. `True` is all four, or name them: `"right"`, `["right", "bottom"]`. Clamped by `min_width`/`max_width`/`min_height`/`max_height`. Lasts until the UI hides. See [Drag](concepts/drag.md) |
| value | str | None | Value of `input_text`, `textarea`, or `select` |
| placeholder | str | "" | Placeholder hint text for `input_text`, `textarea`, or `select`, shown when empty/unfocused |
| placeholder_color | str | "FFFFFF55" | Color of placeholder text |
| selection_color | str | "4488FF88" | Selection highlight color for `input_text` and `textarea` |
| cursor_color | str | None | Cursor (caret) color for `input_text` and `textarea`. Falls back to `color` |

## Focus & Highlight Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| focus_outline_color | str | "#FFFFFF" | Focus outline color - for keyboard accessibility and after you have interacted with an element. Cascades to children. Use 8-char hex for opacity |
| focus_outline_width | Union[int, float] | 1.5 | Focus outline width - for keyboard accessibility and after you have interacted with an element. Cascades to children |
| highlight_color | str | `{color}33` | Highlight color (on hover/interaction). Cascades to children. Defaults to text color with 20% opacity |
| highlight_style | dict | None | Style overrides when highlighted, instead of the `highlight_color` overlay. Valid keys: `background_color`, `border_color`, `color`, `fill`, `stroke`. Animates smoothly when `transition` is also set. Auto-generated for interactive nodes with `transition` + color properties |
| hint_offset | tuple | None | Custom (x, y) offset for voice hint position relative to the element's padding rect. Overrides the default hint placement |
| hint_style | dict | None | The voice hint's look on this element. Keys: `font_size`, `color`, `background_color`, `border_color` |

## Transition Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| mount_style | dict | None | Starting values when the element first appears. Animates FROM these values TO the current property values. Needs `transition` |
| transition | dict | None | Animates changes to the properties it names: `{"width": 400, "opacity": (300, "linear"), "all": 300}`, in milliseconds, with an easing or `ease_out`. See [Transitions](concepts/transitions.md) |
| unmount_style | dict | None | Target values when the element is removed. Animates FROM current values TO these values before removal. Needs `transition` |

## Identification Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| class_name | str | None | CSS-like class name for styling/identification |
| id | str | None | Unique identifier for the element |
| key | str | None | Key for element identity in lists (for reconciliation) |

## Window-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| close_on_click_outside | bool | False | Close the window when a mouse press lands outside it |
| flash_on_minimize | bool \| str \| dict | True | Wash the window as it minimizes, so the collapse is noticed. A colour string or `{"color", "duration"}` overrides the default `"FFFFFF59"` over 450ms |
| drag_title_bar_only | bool | True | Whether window can only be dragged by title bar |
| icon | Union[str, SVG element] | None | Window icon in the title bar. Pass a built-in icon name string or a custom SVG element. Auto-scales to match title font size |
| minimize_on_click_outside | bool | False | Minimize the window when a mouse press lands outside it. No-op if already minimized |
| minimized | bool | False | Whether window is minimized |
| minimized_body | callable | None | Function that returns alternate body when minimized |
| minimized_style | dict | None | Style overrides when minimized |
| on_click_outside | callable | None | Callback when a mouse press lands outside the window. Runs after `minimize_on_click_outside` / `close_on_click_outside`, if either is set |
| on_close | callable | None | Callback when window is closed |
| on_minimize | callable | None | Callback when window is minimized |
| on_restore | callable | None | Callback when window is restored from minimized state |
| show_close | bool | True | Whether to show close button |
| show_minimize | bool | True | Whether to show minimize button |
| show_title_bar | bool | True | Whether to show title bar |
| title | str | None | Window title text |
| title_bar_style | dict | None | Style overrides for title bar |

## Textarea-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| id | str | Required | Unique identifier for the textarea |
| rows | int | 3 | Number of visible text rows (determines height) |
| value | str | "" | Initial text content |
| placeholder | str | "" | Hint text shown when empty and unfocused |
| placeholder_color | str | "FFFFFF55" | Color of placeholder text |
| selection_color | str | "4488FF88" | Selection highlight color |
| cursor_color | str | None | Cursor (caret) color. Falls back to `color` |
| on_change | callable | None | Callback when text changes. Receives `ChangeEvent` |
| autofocus | bool | False | Auto-focus on mount |

## Data Table-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| id | str | Required | Unique identifier for the data table |
| columns | list | Required | List of column defs: `{"key": str, "label": str, "sortable": bool, "width": int, "align": str, "render": callable}` |
| data | list | [] | List of row dicts |
| on_select | callable | None | Callback when a row is clicked. Receives `DataTableSelectEvent(row, index, id)` |
| on_change | callable | None | Callback when multi-select selection changes. Receives `DataTableChangeEvent(selected_rows, id)` |
| multi_select | bool | False | Enable checkbox multi-select mode |
| row_key | str | None | Unique key field in row dicts for tracking selection (falls back to index) |
| searchable | bool | True | Show search input above the table |
| search_placeholder | str | "Search..." | Placeholder text for search input |
| sort_fn | callable | None | Sorts the rows itself: called with `(rows, sort_key, sort_direction)`, returns them sorted. In place of the columns' own sorting |
| sort_key | str | None | Initial sort column key |
| sort_direction | str | "asc" | Initial sort direction ("asc" or "desc") |
| body_height | int \| str | None | Fixed height for the scrollable body |
| header_background_color | str | "222222" | Header row background color |
| header_color | str | "BBBBBB" | Header text color |
| row_background_color | str | "00000000" | Default row background color |
| stripe_background_color | str | "FFFFFF08" | Alternating row stripe color |
| selected_background_color | str | "67A4FF22" | Background color for selected rows (multi-select) |
| row_hint_offset | tuple | (4, 4) | Custom (x, y) offset for voice hint position on data table rows |

## Select-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| id | str | Required | Unique identifier for the select |
| options | list | Required | List of options. Can be strings `["Red", "Blue"]` or dicts `[{"label": "Red", "value": "r"}]` |
| value | str | "" | Currently selected value |
| placeholder | str | "Select..." | Hint text shown when no value is selected |
| placeholder_color | str | "FFFFFF55" | Color of placeholder text |
| on_change | callable | None | Callback when selection changes. Receives `ChangeEvent` |

## Checkbox-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| checked | bool | False | Whether checkbox is checked |
| on_change | callable | None | Callback when checked state changes |
| size | Union[int, float] | 20 | Check mark size |
| stroke_linecap | "butt", "round", "square" | "round" | Check mark's line cap |
| stroke_linejoin | "miter", "round", "bevel" | "round" | Check mark's line join |
| stroke_width | Union[int, float] | 3 | Check mark's line width |
| view_box | str | "0 0 24 24" | Check mark's view box |

## Switch-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| animated | bool | False | Enable smooth transition animation for thumb and track color |
| checked | bool | False | Whether switch is on |
| on_change | callable | None | Callback when switch state changes. Receives `SwitchEvent(checked, id)` |
| size | int | 14 | Scale factor for switch dimensions |
| thumb_color | str | "FFFFFF" | Thumb color |
| track_color | str | "444444" | Track color while off. `color` is its color while on |

## Button-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| text | str | None | Its label, as the first argument gives it |
| type | "button", "submit" | "button" | `"submit"` makes a click submit the `form` it's in |

## Form-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| on_submit | callable | None | Called with a `SubmitEvent` of its inputs' values on Enter in an `input_text`, Ctrl+Enter in a `textarea`, or a click on a `button(type="submit")`. Takes 0 or 1 argument |

## Modal-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| backdrop | bool | True | Whether to dim what's behind it |
| backdrop_click_close | bool | True | Whether a backdrop click calls `on_close` |
| backdrop_color | str | "00000080" | Backdrop color |
| on_close | callable | None | Called on Esc or a backdrop click, and by the title bar's close button |
| open | bool | False | Shows the modal while `True` |
| show_title_bar | bool | True | Whether to show the title bar |
| title | str | None | Title bar text |

## Code-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| copyable | bool | True | Adds a copy button |
| diff | bool | False | Reads the text as a diff: `+` lines added, `-` removed, `@@` hunks. Not highlighted |
| language | str | "python" | Highlighting language. Built in: `python`, `talon`. More with `ui_elements_register("code_language", ...)` |
| line_number_start | int | 1 | The first line's number |
| line_numbers | bool | False | Adds a line number gutter |
| theme | Union[str, dict] | None | Color theme: `monokai` (default), `vscode_dark`, `dracula`, `one_dark`, `github_light`, one registered with `ui_elements_register("code_theme", ...)`, or a dict |

## Link-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| close_on_click | bool | False | Whether to close UI when link is clicked |
| minimize_on_click | bool | False | Whether to minimize UI when link is clicked |
| url | str | None | URL to open when clicked |

## Table-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| colspan | int | 1 | Number of columns cell should span (for `td`, `th`) |

## Icon-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| name | str | Required | Icon name (see icons documentation for available icons) |
| size | Union[int, float] | 24 | Icon size (affects both width and height) |
| fill | Union[str, bool] | None | Fill color. Use `False` for no fill. Use 8-char hex for opacity |
| stroke | Union[str, bool] | None | Stroke color. Use `False` for no stroke. Use 8-char hex for opacity |
| stroke_width | Union[int, float] | None | Stroke width |
| stroke_linecap | "butt", "round", "square" | None | Stroke line cap |
| stroke_linejoin | "miter", "round", "bevel" | None | Stroke line join |

## Cursor-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| refresh_rate | int | 16 | Update frequency in milliseconds for `cursor` element (16ms ≈ 60fps) |

## Screen-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| screen | int | 0 | Specify the screen index, only applicable to `screen` element |

## SVG-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| fill | Union[str, bool] | None | Fill color. Use `False` for no fill. Use 8-char hex for opacity |
| size | Union[int, float] | 24 | affects both width and height (for `svg` element) |
| stroke | Union[str, bool] | None | Stroke color. Use `False` for no stroke. Use 8-char hex for opacity |
| stroke_linecap | "butt", "round", "square" | "round" | Stroke line cap |
| stroke_linejoin | "miter", "round", "bevel" | "round" | Stroke line join |
| stroke_width | Union[int, float] | 2 | Stroke width |
| view_box | str | "0 0 24 24" | View box |

## SVG Shape-Specific Properties

| Property | Type | Default | Description |
| -- | -- | -- | -- |
| cx | Union[int, float] | 0 | `circle`'s center x |
| cy | Union[int, float] | 0 | `circle`'s center y |
| d | str | "" | `path`'s path data, as SVG's `d` |
| points | str | "" | `polyline` and `polygon`: x y pairs, e.g. `"2 2 12 12 22 2"` |
| r | Union[int, float] | 0 | `circle`'s radius |
| rx | Union[int, float] | 0 | `rect`'s corner radius in x |
| ry | Union[int, float] | 0 | `rect`'s corner radius in y |
| x | Union[int, float] | 0 | `rect`'s left edge |
| x1 | Union[int, float] | 0 | `line`'s start x |
| x2 | Union[int, float] | 0 | `line`'s end x |
| y | Union[int, float] | 0 | `rect`'s top edge |
| y1 | Union[int, float] | 0 | `line`'s start y |
| y2 | Union[int, float] | 0 | `line`'s end y |
