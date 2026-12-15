from typing import Optional, TypedDict, Tuple
from ..interfaces import (
    Effect,
    TreeType,
    NodeType,
    ReactiveStateType,
    Point2d
)

class MouseState(TypedDict):
    hovered_id: Optional[str]
    mousedown_start_id: Optional[str]
    mousedown_start_pos: Optional[Tuple[int, int]]
    is_drag_active: bool
    drag_relative_offset: Optional[Tuple[int, int]]

class Store():
    def __init__(self):
        self.trees: list[TreeType] = []
        self.focused_id: Optional[str] = None
        self.focused_tree: Optional[TreeType] = None
        self.focused_visible: Optional[bool] = None
        self.blur_pos: Optional[Point2d] = None
        self.processing_tree_stack: list[TreeType] = []
        self.processing_components: dict[TreeType, list[NodeType]] = {}
        self.processing_states: set[str] = set()
        self.root_nodes: list[NodeType] = []
        self.id_to_node: dict[str, NodeType] = {}
        self.id_to_hint: dict[str, str] = {}
        # Every id a UI was given and rendered, kept when it closes, and
        # those said once as never rendered (`StateManager.check_id`).
        # Outlive `clear`. Ids made for a node given none are left out:
        # a new tree makes new ones, and no caller knows them.
        self.ids_seen: set[str] = set()
        self.ids_warned: set[str] = set()
        self.pause_renders = False
        self.reactive_state: dict[str, ReactiveStateType] = {}
        self.named_stores: dict[str, "StateStore"] = {}
        self.staged_effects: list[Effect] = []
        self.ref_count_nodes = 0
        self.ref_count_trees = 0
        self.scale: float = 1.0  # UI scale, initialized from settings per tree
        self.mouse_state: MouseState = {
            "disable_events": False,
            "hovered_id": None,
            "last_clicked_pos": None,
            "mousedown_start_id": None,
            "mousedown_start_pos": None,
            "mousedown_start_offset": Point2d(0, 0),
            "is_drag_active": False,
            "drag_relative_offset": None,
        }

    def reset_mouse_state(self):
        self.mouse_state = {
            "disable_events": False,
            "hovered_id": None,
            "last_clicked_pos": None,
            "mousedown_start_id": None,
            "mousedown_start_pos": None,
            "mousedown_start_offset": Point2d(0, 0),
            "is_drag_active": False,
            "drag_relative_offset": None,
        }

    def owning_store(self, key: str):
        """The store `"gk.game"` belongs to, or None if nothing owns "gk"."""
        name, separator, _ = key.partition(".")
        if separator and name in self.named_stores:
            return self.named_stores[name]
        return None

    def synchronize_ids(self):
        new_id_to_node = {}
        for tree in self.trees:
            new_id_to_node.update(tree.meta_state.id_to_node)
        self.id_to_node = new_id_to_node

    def clear(self):
        self.trees = []
        self.focused_id = None
        self.focused_tree = None
        self.focused_visible = None
        self.blur_pos = None
        self.pause_renders = False
        self.processing_tree_stack = []
        self.processing_components = {}
        self.processing_states.clear()
        self.root_nodes = []
        self.id_to_node = {}
        self.id_to_hint = {}
        # Stores outlive every tree, so their values survive clearing.
        self.reactive_state = {
            key: value
            for key, value in self.reactive_state.items()
            if self.owning_store(key)
        }
        self.staged_effects = []
        self.reset_mouse_state()

store = Store()
