import os

try:
    from collections.abc import Iterable
except ImportError:
    from collections import Iterable

from jinja2 import Environment

from ..commons import utils
from ..datasets import EXTRA, FILENAMES
from ..globals import CurrentConfig, NotebookType, RenderSepType
from ..types import Any, Optional
from .display import HTML, Javascript


def write_utf8_html_file(file_name: str, html_content: str):
    pass


class RenderEngine:
    def __init__(self, env: Optional[Environment] = None):
        self.env = env or CurrentConfig.GLOBAL_ENV

    @staticmethod
    def generate_js_link(chart: Any) -> Any:
        pass

    def render_chart_to_file(self, template_name: str, chart: Any, path: str, **kwargs):
        """
        Render a chart or page to local html files.

        :param chart: A Chart or Page object
        :param path: The destination file which the html code write to
        :param template_name: The name of template file.
        """
        pass

    def render_chart_to_template(self, template_name: str, chart: Any, **kwargs) -> str:
        pass

    def render_chart_to_notebook(self, template_name: str, **kwargs) -> str:
        pass


def render(
    chart, path: str, template_name: str, env: Optional[Environment], **kwargs
) -> str:
    pass


def render_embed(
    chart, template_name: str, env: Optional[Environment], **kwargs
) -> str:
    pass


def render_notebook(self, notebook_template, lab_template):
    pass


def load_javascript(chart):
    pass
