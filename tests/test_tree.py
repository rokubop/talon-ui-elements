from ..src.core.store import store
from ..src.entry import render_ui
from .test_helpers import test_module, it, spy
from ..src.core.state_manager import state_manager
from talon import actions, cron

def test_ui():
    screen, div, text = actions.user.ui_elements(["screen", "div", "text"])
    return screen()[
        div()[
            text("Hello world!")
        ]
    ]

@test_module
class TreeTests:
    def test_tree_init(self, done):
        mock_tree = render_ui(test_ui, test_mode=True)
        cron.after("50ms", lambda tree=mock_tree: (
            print("tree.called", tree.called),
            it("should populate tree to the store", expect=True, actual=tree in store.trees),
            it("should call render_base_canvas", expect=1, actual=tree.called_times("render_base_canvas")),
            it("should call render_decorator_canvas", expect=1, actual=tree.called_times("render_decorator_canvas")),
            it("should call on_draw_base_canvas", expect=1, actual=tree.called_times("on_draw_base_canvas")),
            it("should call on_draw_decorator_canvas", expect=1, actual=tree.called_times("on_draw_decorator_canvas")),
            it("should call draw_blockable_canvases", expect=1, actual=tree.called_times("draw_blockable_canvases")),
            cron.after("500ms", lambda tree=tree: (
                tree.destroy(),
                it("should not have the tree in the store", expect=False, actual=tree in store.trees),
                done()
            ))
        ))


def property_test_ui():
    screen, div, text = actions.user.ui_elements(["screen", "div", "text"])
    return screen()[
        div(id="box", background_color="FF0000")[
            text("x")
        ]
    ]


@test_module
class SetPropertyTests:
    def test_a_forgotten_value_raises(self, done):
        mock_tree = render_ui(property_test_ui, test_mode=True)
        def check(tree=mock_tree):
            set_property = actions.user.ui_elements_set_property
            def override():
                return (tree.meta_state.get_ref_property_overrides("box") or {}).get("background_color", "unset")

            raised = False
            try:
                set_property("box", "background_color")
            except Exception:
                raised = True
            it("should raise with no value", expect=True, actual=raised)
            it("should set nothing with no value", expect="unset", actual=override())
            set_property("box", "background_color", None)
            it("should set None when passed", expect=None, actual=override())

            tree.destroy()
            done()
        cron.after("50ms", check)


def highlight_test_ui():
    screen, div, text = actions.user.ui_elements(["screen", "div", "text"])
    return screen()[
        div(id="key_x", highlight_style={"background_color": "FF0000"})[
            text("x")
        ]
    ]

def outline_test_ui():
    screen, div, text = actions.user.ui_elements(["screen", "div", "text"])
    return screen()[
        div(id="key_x", highlight_style={"background_color": "FF0000"})[
            text("x")
        ],
        div(id="plain", width=40, height=40),
    ]

def inert_highlight_test_ui():
    screen, div = actions.user.ui_elements(["screen", "div"])
    return screen()[
        div(id="paints", border_color="4a5270",
            highlight_style={"border_color": "6db3ff"}, on_click=lambda e: None),
        # Spelled both ways on purpose. Colors normalize on the way in, so
        # the "#" must not make an inert style look like it paints.
        div(id="inert", border_color="#4a5270", highlight_color="#4a9af5",
            highlight_style={"border_color": "4a5270"}, on_click=lambda e: None),
    ]

@test_module
class HighlightTests:
    def test_unhighlight_survives_a_render_walk(self, done):
        mock_tree = render_ui(highlight_test_ui, test_mode=True)
        def check(tree=mock_tree):
            state_manager.highlight("key_x")
            it("should highlight by id", expect=True,
                actual="key_x" in tree.meta_state.highlighted)

            # What a base render looks like between clearing its node map and
            # the walk re-registering it. An unhighlight landing here used to
            # resolve to no tree at all and leave the element lit for good.
            tree.meta_state.clear_nodes()
            state_manager.unhighlight("key_x")
            it("should unhighlight mid render walk", expect=False,
                actual="key_x" in tree.meta_state.highlighted)

            tree.destroy()
            done()
        cron.after("50ms", check)

    def test_highlight_cancels_a_brief_unhighlight(self, done):
        mock_tree = render_ui(highlight_test_ui, test_mode=True)
        def check(tree=mock_tree):
            state_manager.highlight_briefly("key_x")
            state_manager.highlight("key_x")
            it("should drop the pending unhighlight", expect=False,
                actual="key_x" in tree.meta_state.unhighlight_jobs)
            def after(tree=tree):
                it("should stay lit past the brief duration", expect=True,
                    actual="key_x" in tree.meta_state.highlighted)
                tree.destroy()
                done()
            cron.after("500ms", after)
        cron.after("50ms", check)

    def test_outline_highlight(self, done):
        mock_tree = render_ui(outline_test_ui, test_mode=True)
        def check(tree=mock_tree):
            from types import SimpleNamespace
            from talon.types import Point2d
            state_manager.highlight("plain", "ff0000", 3)
            it("should keep an outline by id", expect=3,
                actual=tree.meta_state.outlines.get("plain"))
            state_manager.highlight("key_x", "ff0000", 2)

            # What draws: the plain one, and the styled one too, its outline
            # asked for by name, so drawn over its style
            drawn = []
            real = tree.draw_highlight_overlay
            tree.draw_highlight_overlay = (lambda canvas, node, offset, color=None, outline=None:
                                           drawn.append((node.id, outline)))
            canvas = SimpleNamespace(paint=SimpleNamespace(style=None,
                                                           Style=SimpleNamespace(FILL=0)))
            try:
                tree.draw_highlight_overlays(canvas, Point2d(0, 0))
            finally:
                tree.draw_highlight_overlay = real
            it("should draw an outline on a plain node", expect=True,
                actual=("plain", 3) in drawn)
            it("should draw an outline over a highlight_style", expect=True,
                actual=("key_x", 2) in drawn)

            state_manager.unhighlight("plain")
            it("should drop the outline with the highlight", expect=None,
                actual=tree.meta_state.outlines.get("plain"))
            state_manager.highlight("plain", "ff0000")
            it("should fill without an outline", expect=None,
                actual=tree.meta_state.outlines.get("plain"))

            tree.destroy()
            done()
        cron.after("50ms", check)

    def test_inert_highlight_style_keeps_the_overlay(self, done):
        mock_tree = render_ui(inert_highlight_test_ui, test_mode=True)
        def check(tree=mock_tree):
            renders = tree.meta_state.decoration_renders
            it("should decoration render a style that paints", expect=True,
                actual="paints" in renders)
            # Declaring a style that matches the resting style used to opt the
            # node out of the overlay and leave it with no highlight at all.
            it("should not decoration render an inert style", expect=False,
                actual="inert" in renders)

            inert = tree.meta_state.id_to_node["inert"]
            it("should strip # from highlight_color", expect="4a9af5",
                actual=inert.properties.highlight_color)

            tree.destroy()
            done()
        cron.after("50ms", check)
