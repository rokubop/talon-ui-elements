from talon import Module, actions, cron
from typing import List, Any, Union, Callable
from .src.core.entity_manager import entity_manager
from .src.core.state_manager import state_manager, debug_gc, create_store
from .src.dev_tools import DevTools
from .src.elements import ui_elements, ui_elements_svg, use_effect_without_tree
from .src.entry import render_ui, render_image
from .src.errors import show_error_if_not_compatible
from .src.hints import show_scale_notification
from .src.property_docs import props as element_props
from .src.syntax import register_theme, register_language
from .src.value_types import REGISTER_KIND, types as value_types
from .tests.test_runner_ui import runner_ui
from .examples.examples_main import toggle_elements_examples
from .storybook.main import storybook_ui

mod = Module()
UNSET = object()

@mod.action_class
class Actions:
    def ui_elements(elements: Union[str, List[str]]) -> Union[tuple[callable], callable]:
        """
        Provides elements and utilities to build your UI.

        ```
        div, text, screen = actions.user.ui_elements(["div", "text", "screen"])
        screen, active_window, window = actions.user.ui_elements(["screen", "active_window", "window"])
        button, input_text, state = actions.user.ui_elements(["button", "input_text", "state"])
        ref, effect, icon = actions.user.ui_elements(["ref", "effect", "icon"])
        component, error_boundary, style = actions.user.ui_elements(["component", "error_boundary", "style"])
        checkbox, code, link, cursor = actions.user.ui_elements(["checkbox", "code", "link", "cursor"])
        table, th, tr, td = actions.user.ui_elements(["table", "th", "tr", "td"])
        svg, path, rect, line = actions.user.ui_elements(["svg", "path", "rect", "line"])
        circle, polyline, polygon = actions.user.ui_elements(["circle", "polyline", "polygon"])
        ```

        Args:
            elements: One element's name, or a list of them. Type: ui_elements.element
        """
        return ui_elements(elements)

    def ui_elements_show(
            renderer: Callable,
            props: dict[str, Any] = None,
            on_mount: Callable = None,
            on_unmount: Callable = None,
            show_hints: bool = None,
            initial_state: dict[str, Any] = None,
            min_version: str = None,
            duration: str = None,
            scale: float = None,
        ):
        """
        Render and show the UI

        ```
        div, text, screen = actions.user.ui_elements(["div", "text", "screen"])

        def ui():
            return screen()[
                div()[
                    text("Hello world"),
                ]
            ]

        actions.user.ui_elements_show(ui)

        # with initial state
        actions.user.ui_elements_show(ui, initial_state={"color": "red"})

        # `on_mount` (after UI is visible) and `on_unmount` (before UI is hidden)
        actions.user.ui_elements_show(ui, on_mount=lambda: print("mounted"), on_unmount=lambda: print("unmounted"))

        # Auto-hide after duration (notification style)
        actions.user.ui_elements_show(ui, duration="1s")

        # Set scale (overrides stored/default scale for this tree)
        # Default: uses stored scale from previous sessions, or user.ui_elements_scale setting, or 1.0
        actions.user.ui_elements_show(ui, scale=1.5)
        ```
        """
        if min_version and show_error_if_not_compatible(renderer, min_version):
            return

        if duration:
            # Hide previous instance first to prevent overlapping notifications
            entity_manager.hide_tree(renderer)

        render_ui(renderer, props, on_mount, on_unmount, show_hints, initial_state, scale=scale)

        if duration:
            def hide_notification():
                actions.user.ui_elements_hide(renderer)
            cron.after(duration, hide_notification)

    def ui_elements_hide(renderer_or_tree_id: Union[str, Callable]):
        """Destroy and hide a specific ui based on its renderer_or_tree_id function or an id on the root node (screen)"""
        entity_manager.hide_tree(renderer_or_tree_id)

    def ui_elements_hide_all():
        """Destroy and hide all UIs"""
        entity_manager.hide_all_trees()

    def ui_elements_toggle(
            renderer: Union[str, Callable],
            props: dict[str, Any] = None,
            on_mount: callable = None,
            on_unmount: callable = None,
            show_hints: bool = None,
            initial_state: dict[str, Any] = None,
            min_version: str = None,
            scale: float = None,
        ):
        """Toggle visibility of a specific ui based on its renderer function or an id on the root node"""
        new_state_visible = not entity_manager.does_tree_exist(renderer)

        if new_state_visible:
            actions.user.ui_elements_show(renderer, props, on_mount, on_unmount, show_hints, initial_state, min_version, scale=scale)
        else:
            entity_manager.hide_tree(renderer)

        return new_state_visible

    def ui_elements_is_active(renderer: Union[str, Callable]):
        """Check if a specific ui is active based on its renderer function or an id on the root node"""
        return entity_manager.does_tree_exist(renderer)

    def ui_elements_set_state(name: Union[str, dict], value: Union[Any, callable] = UNSET):
        """
        Set global state which will cause a rerender to any respective UIs using the state.

        ```
        actions.user.ui_elements_set_state("active_tab", 1)
        ```

        Set multiple states at once:
        ```
        actions.user.ui_elements_set_state({
            "title": "Notes",
            "subtitle": "Write a note"
            "actions": {
                "text": "Action 1",
                "action": lambda: print("Action 1 clicked")
            }
        })
        ```
        """
        if isinstance(name, dict):
            for key, val in name.items():
                state_manager.set_state_value(key, val)
        else:
            if value is UNSET:
                raise TypeError("actions.user.ui_elements_set_state requires a string key and a value.")
            state_manager.set_state_value(name, value)

    def ui_elements_get_state(name: str = None, initial_state: Any = None):
        """
        Get global state value by its name or None for all states.
        ```
        actions.user.ui_elements_get_state("my_key")
        actions.user.ui_elements_get_state("my_key", "default_value")
        ```
        """
        if name:
            return state_manager.get_state_value(name, initial_state)
        return state_manager.get_all_states()

    def ui_elements_store(name: str, initial_state: dict[str, Any] = None):
        """
        Create a named state store owned by your package instead of by a UI.
        Its values survive hiding the UI, so they are the place for data
        that means something with no UI open.

        ```py
        # once, at module level
        gk = actions.user.ui_elements_store("gk", {
            "game": None,
            "bindings": {},
        })

        # anywhere, with or without a UI open
        gk.set("game", "celeste")
        gk.get("game")

        # in a UI, read it by its full "<store>.<key>" name
        game = state.get("gk.game")
        ```

        Calling this again with the same name returns the same store, so a
        file save re-seeds new keys without discarding existing values.

        See [Store documentation](./docs/concepts/store.md)
        """
        return create_store(name, initial_state)

    def ui_elements_set_text(id: str, text_or_callable: Any):
        """
        Set text based on its `id`. Renders on a decoration layer, and faster than using `ui_elements_set_state`.

        ```
        text("Hello", id="my_id")[...]

        actions.user.ui_elements_set_text("my_id", "Hello world")
        actions.user.ui_elements_set_text("my_id", lambda current_text: current_text + "!")
        ```

        A list sets parts, drawn on one line, each after the last. A part is a str or a
        (str, style) tuple, the style's `color` and `font_weight` over the text's:
        ```
        actions.user.ui_elements_set_text("my_id", [("pop", {"color": "87ceeb"}), "  jump"])
        ```
        A callable gets the current text as a str.
        """
        state_manager.check_id(id, "ui_elements_set_text")
        state_manager.set_text_mutation(id, text_or_callable)

    def ui_elements_set_property(id: str, property_name: Union[str, dict], value: Any = None):
        """
        Set a property of an element based on its `id`. Will cause a rerender.

        For example: `color`, `background_color`, `font_size`, `flex_direction`, `justify_content`, `align_items`, `width`, etc...
        ```
        div(id="my_id")[...]

        actions.user.ui_elements_set_property("my_id", "background_color", "red")
        actions.user.ui_elements_set_property("my_id", "justify_content", "flex_start")
        actions.user.ui_elements_set_property("my_id", {
            "background_color": "red",
            "justify_content": "flex_start"
        })
        ```
        """
        state_manager.check_id(id, "ui_elements_set_property")
        if isinstance(property_name, dict):
            for key, val in property_name.items():
                state_manager.set_ref_property_override(id, key, val)
        else:
            state_manager.set_ref_property_override(id, property_name, value)

    def ui_elements_toggle_hints(enabled: bool = None):
        """Toggle hints visibility"""
        state_manager.toggle_hints(enabled)

    def ui_elements_get_input_value(id: str):
        """Get the value of a `input_text` element based on its id"""
        return state_manager.get_input_value(id)

    def ui_elements_highlight(id: str, color: str = None, outline: int = None):
        """Highlight element based on its id. Renders on a decoration layer. `outline`, a width: a line round the element's edge, inside it, rather than a fill."""
        state_manager.check_id(id, "ui_elements_highlight")
        state_manager.highlight(id, color, outline)

    def ui_elements_unhighlight(id: str):
        """Unhighlight element based on its id. Renders on a decoration layer."""
        state_manager.check_id(id, "ui_elements_unhighlight")
        state_manager.unhighlight(id)

    def ui_elements_highlight_briefly(id: str, color: str = None, outline: int = None):
        """Highlight element briefly based on its id. Renders on a decoration layer. `outline`, a width: a line round the element's edge, inside it, rather than a fill."""
        state_manager.check_id(id, "ui_elements_highlight_briefly")
        state_manager.highlight_briefly(id, color, outline)

    def ui_elements_get_node(id: str):
        """Get node for informational purposes e.g. to access `.box_model`, `.tree`, `.parent_node`, `.children_nodes`, or other properties"""
        return entity_manager.get_node(id)

    def ui_elements_get_trees():
        """Get all trees. A tree is responsible for each individual UI that is rendered and has all information and methods related to that UI."""
        return entity_manager.get_all_trees()

    def ui_elements_render_image(
            renderer: Callable,
            initial_state: dict[str, Any] = None,
            effects: bool = False,
            texts: dict = None,
            properties: dict = None,
            highlighted: Union[list, dict] = None,
        ) -> tuple:
        """
        Render the UI to an image instead of showing it. Returns `(image, rect)`:
        a skia `Image` of the whole root area on a transparent background, and
        that area's `Rect` in screen coordinates. Nothing appears on screen and
        UIs already showing are unaffected. If the renderer raises, so does
        this, where a shown UI would draw an error card.

        ```
        image, rect = actions.user.ui_elements_render_image(ui)

        # with initial state
        image, rect = actions.user.ui_elements_render_image(ui, initial_state={"color": "red"})

        # run effects: mount, then unmount straight after. Off by default.
        image, rect = actions.user.ui_elements_render_image(ui, effects=True)

        # by id, as set_text, set_property and highlight would on a shown UI
        image, rect = actions.user.ui_elements_render_image(
            ui,
            texts={"status": "Ready"},
            properties={"panel": {"background_color": "222222"}},
            highlighted=["key_w"],  # or {"key_w": "ff0000"}, or {"key_w": ("ff0000", 3)} outlined
        )
        ```
        """
        return render_image(renderer, initial_state, effects, texts, properties, highlighted)

    def ui_elements_register(kind: str, name: str, value: Any):
        """
        Register a named extension for use with ui_elements. Forward-compatible
        single entry point so future plugins/extensions share one action.

        Supported kinds:
        - `"code_theme"` - value is a dict mapping token types to hex colors
        - `"code_language"` - value is a list of (token_type, compiled_regex) tuples

        Args:
            kind: What to add: "code_theme" or "code_language". Type: ui_elements.register_kind
            name: The name it is used by, as `theme="nord"`
            value: What the kind takes, as above

        ```
        actions.user.ui_elements_register("code_theme", "nord", {
            "keyword": "81A1C1",
            "string": "A3BE8C",
            "comment": "616E88",
            "number": "B48EAD",
            "function": "88C0D0",
            "text": "D8DEE9",
        })
        code("def hello():", theme="nord")

        import re
        actions.user.ui_elements_register("code_language", "json", [
            ("string", re.compile(r'"(?:[^"\\\\\\\\]|\\\\\\\\.)*"')),
            ("number", re.compile(r'-?\\b\\d+(?:\\.\\d+)?\\b')),
            ("keyword", re.compile(r'\\b(?:true|false|null)\\b')),
            ("punctuation", re.compile(r'[{}\\[\\]:,]')),
        ])
        code('{"key": "value"}', language="json")
        ```
        """
        if kind == "code_theme":
            register_theme(name, value)
        elif kind == "code_language":
            register_language(name, value)
        else:
            raise ValueError(f"Unknown ui_elements_register kind: {kind!r}. "
                             f"Valid kinds: {', '.join(REGISTER_KIND)}")

    def ui_elements_types() -> dict:
        """
        Named sets of values ui_elements takes: element names, and prop
        values like anchor, overflow and font_weight.

        A param that takes one says so in its docstring: `Type: ui_elements.<name>`.

        ```
        {"anchor": {"desc": "...", "props": ["anchor"],
                    "values": [{"id": "top_left", "desc": ""}, ...]},
         ...}
        ```
        An open set also has `accepts`, a full-match regex for the values
        it takes beyond its list (`45deg`, `700`).
        """
        return value_types()

    def ui_elements_props(element: str) -> dict:
        """
        Every property an element takes, as docs/properties.md has it:
        its groups in order, then any the docs don't cover yet, with an
        empty group. `element` is a name ui_elements takes
        (Type: ui_elements.element); {} for one it doesn't.

        ```py
        actions.user.ui_elements_props("div")
        # {"gap": {"group": "Layout", "type": "Union[int, float]",
        #          "default": "None", "desc": "Gap between children. ..."},
        #  "flex_direction": {..., "set": "ui_elements.flex_direction"},
        #  "background_color": {..., "color": True},
        #  ...}
        ```
        type is the annotation the validator checks. default and desc are
        the docs' cells, markdown. set names the ui_elements_types() set
        of values it takes. color is there for a property read as a color.
        """
        return element_props(element)

    def ui_elements_storybook_toggle():
        """Toggle the storybook UI"""
        actions.user.ui_elements_toggle(storybook_ui)

    def ui_elements_examples():
        """Test example UIs"""
        toggle_elements_examples()

    def ui_elements_dev_tools():
        """Opens dev tools"""
        actions.user.ui_elements_toggle(DevTools)

    def ui_elements_debug_gc():
        """Debug garbage collection - print to log"""
        debug_gc()

    def ui_elements_reset_all_scale_overrides():
        """Clear all manual scale overrides (from ctrl/cmd +, ctrl/cmd -, etc)"""
        default_scale = entity_manager.reset_all_scale_overrides()
        show_scale_notification(default_scale)

    def ui_elements_svg(elements: List[str]) -> Union[tuple[callable], callable]:
        """
        Provides elements to create standard SVG elements, based on view_box 0 0 24 24.

        ```
        # Example 1
        svg, path = actions.user.ui_elements_svg(["svg", "path"])

        # Example 2 - All elements
        elements = ["svg", "path", "rect", "circle", "line", "polyline", "polygon"]
        svg, path, rect, circle, line, polyline, polygon = actions.user.ui_elements_svg(elements)

        svg()[
            path(d="M150 0 L75 200 L225 200 Z", fill="red"),
            rect(x=10, y=10, width=100, height=100, fill="blue"),
        ]
        ```
        """
        return ui_elements_svg(elements)

    def ui_elements_register_effect(callback: callable, arg2: Any, arg3: Any = None):
        """
        Same as `effect`, but can be registered independently, and will be attached to current or upcoming renderer.

        `ui_elements_register_effect(on_mount, [])`

        `ui_elements_register_effect(on_mount, on_unmount, [])`

        `ui_elements_register_effect(on_change, [state_key])`

        Dependencies are `str` state keys, or empty `[]` for mount/unmount effects.
        ```
        """
        use_effect_without_tree(callback, arg2, arg3)

    def ui_elements_test_runner():
        """Run the test runner for regression tests"""
        actions.user.ui_elements_toggle(runner_ui)