"""Lightbox support for video directives from 'sphinxcontrib.video'."""

from __future__ import annotations

from typing import TYPE_CHECKING

from docutils.parsers.rst import directives
from sphinx.util.logging import getLogger
from sphinxcontrib.video import (
    Video,
    depart_video_node_html,
    video_node,
    visit_video_node_html,
)

if TYPE_CHECKING:
    from sphinx.application import Sphinx

from ... import __version__ as core_version

logger = getLogger(__name__)


def append_lightbox_options():
    Video.option_spec["lightbox"] = directives.unchanged

    _run = Video.run

    def run(self: Video) -> list[video_node]:
        nodes = _run(self)
        if "lightbox" in self.options:
            nodes[0]["data-preview-video"] = self.options["lightbox"]
        return nodes

    Video.run = run


def visit_video(self, node: video_node):
    visit_video_node_html(self, node)
    token = "><video "
    if token in self.body[-1]:
        items = self.body[-1].split(token)
        attrs = []
        for k, v in node.attributes.items():
            if not k.startswith("data-"):
                continue
            if v == "":
                attrs.append(f"{k}")
            elif isinstance(v, str):
                attrs.append(f'{k}="{v}"')
        self.body[-1] = "".join([items[0], token, " ".join(attrs), " ", items[1]])


def setup(app: Sphinx):
    """Entrypoint."""
    append_lightbox_options()
    app.add_node(
        video_node,
        override=True,
        html=(visit_video, depart_video_node_html),
        revealjs=(visit_video, depart_video_node_html),
    )
    return {
        "version": core_version,
        "env_version": 1,
        "parallel_read_safe": True,
    }
