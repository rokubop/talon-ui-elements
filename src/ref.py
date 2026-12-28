from typing import Any
from .core.entity_manager import entity_manager
from .core.state_manager import state_manager

class Ref:
    """
    A reference to an element in the UI tree. Provides a way to
    imperatively get and set properties of the element. Setting
    properties will trigger a reactive update in the UI (batched).

    ```
    input_ref = ref("input_id")
    input_ref.value = "new value" # reactive update
    input_ref.focus()

    text_ref = ref("text_id")
    text_ref.text = "new text" # reactive update (batched)
    text_ref.font_size = 20 # reactive update (batched)

    div_ref = ref("div_id")
    div_ref.align_items = "flex_start"  # reactive update
    ```
    """
    def __init__(self, id: str):
        self._set("id", id)
        self._set("element_type", None)

    def _get(self, name):
        """get self.something without triggering __getattr__"""
        return object.__getattribute__(self, name)

    def _set(self, name, value):
        """set self.something without triggering __setattr__"""
        object.__setattr__(self, name, value)

    def __getattr__(self, name):
        return self.get(name)

    def __setattr__(self, name, value):
        self.set(name, value)

    def get_element_type(self):
        element_type = self._get("element_type")
        if not element_type:
            node = self.get_node()
            if node:
                self._set("element_type", node.element_type)
                return node.element_type
            return None
        return element_type

    def _checked(self, called: str):
        """This ref's id, said once if no UI has ever rendered it"""
        id = self._get("id")
        state_manager.check_id(id, f"ref(\"{id}\").{called}")
        return id

    def get_node(self):
        return entity_manager.get_node(self._get("id"))

    def clear(self):
        from .platform.custom_input import custom_input_manager
        custom_input_manager.set_value(self._get("id"), "")

    def focus(self):
        node = self.get_node()
        state_manager.focus_node(node)

    def set_text(self, new_value: Any):
        state_manager.set_text_mutation(self._checked("set_text"), new_value)

    def set_value(self, new_value: Any):
        node = self.get_node()
        if not node:
            raise ValueError(f"ref('{self._get('id')}'): no element with this id is mounted")
        if node.element_type in ("input_text", "textarea"):
            from .platform.custom_input import custom_input_manager
            custom_input_manager.set_value(self._get("id"), str(new_value))
        else:
            raise ValueError(f"Element type '{node.element_type}' does not support 'value' property")

    def set(self, name: str, new_value: Any):
        element_type = self.get_element_type()
        if not element_type:
            raise ValueError(f"ref('{self._get('id')}'): no element with this id is mounted")
        if name == "text":
            if element_type == "text":
                self.set_text(new_value)
            else:
                raise ValueError(f"Element type '{element_type}' does not support 'text' property")
        elif name == "value":
            if element_type in ("input_text", "textarea"):
                self.set_value(new_value)
            else:
                raise ValueError(f"Element type '{element_type}' does not support 'value' property")
        else:
            state_manager.set_ref_property_override(self._get("id"), name, new_value)

    def get(self, name: str):
        element_type = self.get_element_type()
        if not element_type:
            raise ValueError(f"ref('{self._get('id')}'): no element with this id is mounted")
        if name == "text":
            if element_type == "text":
                return state_manager.get_text_mutation(self._get("id"))
            else:
                raise ValueError(f"Element type '{element_type}' does not support 'text' property")
        elif name == "value":
            if element_type in ("input_text", "textarea"):
                from .platform.custom_input import custom_input_manager
                return custom_input_manager.get_value(self._get("id"))
            else:
                raise ValueError(f"Element type '{element_type}' does not support 'value' property")
        # TODO: think how to handle this - checkbox isn't actually a node, and its state is local
        # elif name == "checked":
        #     if element_type == "button":
        #         node = self.get_node()
        #         if node:
        #             return node.properties.checked
        #         else:
        #             raise ValueError(f"Element type '{element_type}' does not support 'checked' property")
        #     else:
        #         raise ValueError(f"Element type '{element_type}' does not support 'checked' property")
        else:
            if node := self.get_node():
                if overrides := node.tree.meta_state.get_ref_property_overrides(self._get("id")):
                    return overrides.get(name)
                return getattr(node.properties, name, None)

    def highlight(self, color=None):
        state_manager.highlight(self._checked("highlight"), color)

    def unhighlight(self):
        state_manager.unhighlight(self._checked("unhighlight"))

    def highlight_briefly(self, color=None):
        state_manager.highlight_briefly(self._checked("highlight_briefly"), color)

    def scroll_to(self, x: int, y: int):
        state_manager.scroll_to(self._checked("scroll_to"), x, y)

    def scroll_to_top(self):
        state_manager.scroll_to_top(self._checked("scroll_to_top"))

    def scroll_to_bottom(self):
        state_manager.scroll_to_bottom(self._checked("scroll_to_bottom"))

    def scroll_to_key(self, key):
        """Scroll a data_table so the row with the given key is visible."""
        state_manager.scroll_to_key(self._checked("scroll_to_key"), key)

    def scroll_into_view(self, focus: bool = True):
        """Scroll the nearest scrollable ancestor so this element is visible, and optionally focus it."""
        state_manager.scroll_to_id(self._checked("scroll_into_view"), focus=focus)
