"""Test cases for builtin theme."""

from __future__ import annotations

from typing import TYPE_CHECKING
from urllib.parse import urlparse

import pytest
from testutils import soup_html

if TYPE_CHECKING:
    from sphinx.testing.util import SphinxTestApp


@pytest.mark.sphinx("revealjs", testroot="lightbox")
def test_build(app: SphinxTestApp, status, warning):  # noqa
    soup = soup_html(app, "index.html")
    images = soup.find_all("img")
    for img in images:
        assert "data-preview-image" in img.attrs
    videos = soup.find_all("video")
    assert videos
    for elm in videos:
        assert "data-preview-video" in elm.attrs
