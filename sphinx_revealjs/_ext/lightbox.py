from __future__ import annotations

from typing import TYPE_CHECKING

from docutils import nodes
from docutils.parsers.rst import directives
from docutils.parsers.rst.directives import images
from sphinx.util.logging import getLogger

if TYPE_CHECKING:
    from sphinx.application import Sphinx
    from sphinx.config import Config

from .. import __version__ as core_version

logger = getLogger(__name__)


def append_image_options(app: Sphinx, config: Config):
    images.Image.option_spec["lightbox"] = directives.unchanged
    images.Figure.option_spec["lightbox"] = directives.unchanged
    _run = images.Image.run

    def run(self: images.Image):
        if "lightbox" in self.options:
            self.options["data-preview-image"] = self.options["lightbox"]
        return _run(self)

    images.Image.run = run


def try_append_video_options(app: Sphinx, config: Config):
    if "sphinxcontrib.video" in app.extensions:
        app.setup_extension("sphinx_revealjs._ext.sphinxcontrib.video")


def visit_image(self, node: nodes.image):
    super(type(self), self).visit_image(node)
    if self.body[-1].strip().endswith("/>"):
        items = self.body[-1].split("/>")
        for k, v in node.attributes.items():
            if not k.startswith("data-"):
                continue
            if v == "":
                items[-2] += f" {k}"
            elif isinstance(v, str):
                items[-2] += f'{k}="{v}"'
        self.body[-1] = "/>".join(items)


def setup(app: Sphinx):
    """Entrypoint."""
    app.connect("config-inited", append_image_options)
    app.connect("config-inited", try_append_video_options)
    app.add_node(
        nodes.image,
        override=True,
        html=(visit_image, None),
    )
    return {
        "version": core_version,
        "env_version": 1,
        "parallel_read_safe": True,
    }
