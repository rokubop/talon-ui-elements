# Talon Actions

All actions are prefixed with `user.ui_elements_*`

| Action | Parameters | Description |
| -- | -- | -- |
| `user.ui_elements()` | `elements: Union[str, List[str]]` | **Primary method for building UIs.** Get UI elements by name. Returns tuple or single element. Example: `div, text = actions.user.ui_elements(["div", "text"])`. See [Elements documentation](./elements.md)<br><br>**Root elements:** `screen`, `active_window`<br>**Standard elements:** `window`, `div`, `form`, `text`, `code`, `button`, `input_text`, `textarea`, `select`, `checkbox`, `link`, `icon`, `table`, `tr`, `th`, `td`, `cursor`<br>**SVG elements:** `svg`, `path`, `rect`, `circle`, `line`, `polyline`, `polygon`<br>**Utility elements:** `state`, `ref`, `effect`, `component`, `style` |
| `user.ui_elements_show()` | `renderer: Callable`<br>`props: dict = None`<br>`on_mount: Callable = None`<br>`on_unmount: Callable = None`<br>`show_hints: bool = None`<br>`initial_state: dict = None`<br>`min_version: str = None`<br>`duration: str = None`<br>`scale: float = None` | **Primary method for displaying UIs.** Render and show the UI. The `renderer` parameter (required) is a function that returns an element tree (typically starting with `screen()` or `active_window()`). All other parameters are optional. `on_mount` runs after visible, `on_unmount` runs before hidden. `duration` auto-hides (e.g., `"1s"`). `scale` overrides default scale |
| `user.ui_elements_hide()` | `renderer_or_tree_id: Union[str, Callable]` | Destroy, garbage collect, and hide a specific UI by renderer function or tree ID |
| `user.ui_elements_hide_all()` | None | Destroy, garbage collect, and hide all UIs |
| `user.ui_elements_toggle()` | `renderer: Union[str, Callable]`<br>`props: dict = None`<br>`on_mount: Callable = None`<br>`on_unmount: Callable = None`<br>`show_hints: bool = None`<br>`initial_state: dict = None`<br>`min_version: str = None`<br>`scale: float = None` | Toggle visibility of a UI. Same parameters as `ui_elements_show()`. Returns boolean indicating new state |
| `user.ui_elements_is_active()` | `renderer: Union[str, Callable]` | Check if a specific UI is active by renderer function or tree ID. Returns boolean |
| `user.ui_elements_set_state()` | `name: Union[str, dict]`<br>`value: Any = UNSET` | Set global state value(s). Triggers full re-render with relayout. Pass dict to set multiple: `{"key": value}`. Pass callable to update: `lambda current: current + 1` |
| `user.ui_elements_get_state()` | `name: str = None`<br>`initial_state: Any = None` | Get global state value by name. Returns `initial_state` if not found. Pass no args to get all states. Does not trigger re-render |
| `user.ui_elements_store()` | `name: str`<br>`initial_state: dict = None` | Create a named store owned by your package instead of by a UI. Values survive hiding the UI. Read them in a render as `state.get("name.key")`, or anywhere with `store.get()` / `store.set()`. Calling again with the same name returns the same store. See [Store documentation](./concepts/store.md) |
| `user.ui_elements_set_text()` | `id: str`<br>`text_or_callable: Any` | Set text content by element ID. Fast update on decoration layer only, no rerender or relayout. Pass callable to update: `lambda current: current + "!"`. Can also pass a list of styled parts: `[("Error", {"color": "red"}), ": file not found"]` |
| `user.ui_elements_highlight()` | `id: str`<br>`color: str = None`<br>`outline: int = None` | Highlight element by ID. Optional color override. `outline`, a width: a line round the element's edge, inside it, instead of a fill, drawn even over a `highlight_style`. Renders on decoration layer only, no relayout. Cancels a pending `highlight_briefly` unhighlight, so it stays lit until `unhighlight`. An id not on screen does nothing, so a HUD can pass on every input |
| `user.ui_elements_unhighlight()` | `id: str` | Remove highlight from element by ID. Decoration layer only, no relayout |
| `user.ui_elements_highlight_briefly()` | `id: str`<br>`color: str = None`<br>`outline: int = None` | Highlight element briefly (auto-removes). Optional color override, and `outline` as `highlight` takes it. Decoration layer only, no relayout |
| `user.ui_elements_set_property()` | `id: str`<br>`property_name: Union[str, dict]`<br>`value: Any = UNSET` | Set element property by ID. Triggers full re-render with relayout. Pass dict to set multiple properties: `{"background_color": "red", "padding": 20}` |
| `user.ui_elements_get_input_value()` | `id: str` | Get the current value of an `input_text` or `textarea` element by ID |
| `user.ui_elements_toggle_hints()` | `enabled: bool = None` | Toggle hints visibility globally. Pass `True`/`False` to set explicitly, or no args to toggle |
| `user.ui_elements_register_effect()` | `callback: Callable`<br>`arg2: Any`<br>`arg3: Any = None` | Register effect independently outside component tree. Works like `effect` element. Use `(on_mount, [])` or `(on_change, [deps])` |
| `user.ui_elements_get_node()` | `id: str` | Get node object by ID for inspection. Access `.box_model`, `.tree`, `.parent_node`, `.children_nodes`, etc. |
| `user.ui_elements_get_trees()` | None | Get all tree objects. Each tree represents a rendered UI with all information and methods |
| `user.ui_elements_render_image()` | `renderer: Callable`<br>`initial_state: dict = None`<br>`effects: bool = False`<br>`texts: dict = None`<br>`properties: dict = None`<br>`highlighted: list \| dict = None` | Render a UI to an image without showing it. Returns `(image, rect)`: a skia `Image` of the root area on a transparent background, and where that is on screen. No hover, focus, hints or scrollbars. `effects=True` mounts then unmounts effects. `texts`, `properties` and `highlighted` are by id, as `set_text`, `set_property` and `highlight` would set them on a shown UI. A `highlighted` value is a color, or `(color, outline)` |
| `user.ui_elements_dev_tools()` | None | Toggle dev tools UI for debugging and inspecting elements |
| `user.ui_elements_debug_gc()` | None | Print garbage collection debug info to log for troubleshooting memory issues |
| `user.ui_elements_version()` | None | Get version object with `.major`, `.minor`, `.patch` attributes. Supports comparison: `version < "0.6.2"` |
| `user.ui_elements_reset_all_scale_overrides()` | None | Clear all manual scale overrides (from Ctrl/Cmd +/-) and revert to default scale |
| `user.ui_elements_register()` | `kind: str`<br>`name: str`<br>`value: Any` | Register a named extension. `kind="code_theme"` (value is dict of token to hex), `kind="code_language"` (value is list of `(token_type, compiled_regex)` tuples). Built-in themes: monokai, vscode_dark, dracula, one_dark, github_light. Built-in languages: python, talon |
| `user.ui_elements_types()` | None | Named sets of values ui_elements takes: element names, and prop values like `anchor`, `overflow`, `font_weight`. `{name: {"desc", "props", "values": [{"id", "desc"}]}}`. An open set also has `accepts`, a regex for values beyond its list (`45deg`, `700`). Docstrings link to a set with `Type: ui_elements.<name>` |
| `user.ui_elements_props(element)` | `element: str` | Every property an element takes, as [properties](properties.md) has them, in its order. `{name: {"group", "type", "default", "desc"}}`, plus `set` (its `ui_elements_types()` set) and `color` where they apply. `{}` for an element it doesn't know |
| `user.ui_elements_svg()` | `elements: List[str]` | SVG elements only. The same `svg`, `path`, etc. that `user.ui_elements()` gives. See [SVG](concepts/svgs.md) |
| `user.ui_elements_storybook_toggle()` | None | Toggle storybook UI for browsing component examples |
| `user.ui_elements_examples()` | None | Toggle example UIs for demonstration and testing |
| `user.ui_elements_test_runner()` | None | Toggle test runner UI for running and viewing tests |

## Usage Examples

### Basic Show/Hide

```python
div, text, screen = actions.user.ui_elements(["div", "text", "screen"])

def my_ui():
    return screen()[
        div()[
            text("Hello world")
        ]
    ]

# Show
actions.user.ui_elements_show(my_ui)

# Show briefly
actions.user.ui_elements_show(my_ui, duration="2s")

# Hide
actions.user.ui_elements_hide(my_ui)

# Toggle
actions.user.ui_elements_toggle(my_ui)
```

### With Options

```python
actions.user.ui_elements_show(
    my_ui,
    props={"title": "My App"},
    on_mount=lambda: print("Mounted"),
    on_unmount=lambda: print("Hidden"),
    show_hints=True,
    initial_state={"count": 5},
    min_version="0.9.0",
    duration="3s",  # Auto-hide after 3 seconds
    scale=1.5
)
```

### Highlight elements and Update Text

```python
# Update text (no rerender)
actions.user.ui_elements_set_text("status", "Processing...")

# Highlight
actions.user.ui_elements_highlight("button_1", "#FF0000")
actions.user.ui_elements_highlight_briefly("button_2")
actions.user.ui_elements_highlight("button_3", "#FF0000", outline=3)  # a line round it, not a fill
actions.user.ui_elements_unhighlight("button_1")
```

### State Management

```python
# Set state
actions.user.ui_elements_set_state("counter", 10)
actions.user.ui_elements_set_state("counter", lambda c: c + 1)
actions.user.ui_elements_set_state({"name": "John", "age": 30})

# Get state
value = actions.user.ui_elements_get_state("counter", 0)
all_states = actions.user.ui_elements_get_state()
```

### Store (State That Outlives The UI)

```python
# once, at module level
gk = actions.user.ui_elements_store("gk", {"game": None, "bindings": {}})

# anywhere, with or without a UI open
gk.set("game", "celeste")
gk.get("game")
gk.get_all()
gk.reset()

# save it yourself, ui_elements does not write files
gk.subscribe(lambda: save_config(gk.get_all()))

# in a UI, read it by its full name
game = state.get("gk.game")
```

### Property Updates (Full Rerender)

```python
# Single property
actions.user.ui_elements_set_property("my_div", "background_color", "#FF0000")

# Multiple properties
actions.user.ui_elements_set_property("my_div", {
    "background_color": "#0000FF",
    "color": "#FFFFFF",
    "padding": 20
})
```

### Voice Commands

```talon
# In your .talon file
show my app: user.ui_elements_show(my_app_ui)
hide my app: user.ui_elements_hide(my_app_ui)
toggle my app: user.ui_elements_toggle(my_app_ui)

# State updates
set counter <number>: user.ui_elements_set_state("counter", number)
increase counter:
    user.ui_elements_set_state("counter", lambda c: c + 1)

# Fast updates
status <user.text>: user.ui_elements_set_text("status", text)
highlight <user.text>: user.ui_elements_highlight_briefly(text)
```