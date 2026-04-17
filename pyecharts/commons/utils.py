import re

from ..datasets import EXTRA, FILENAMES


class JsCode:
    def __init__(self, js_code: str):
        self.js_code = "--x_x--0_0--" + js_code + "--x_x--0_0--"

    def replace(self, pattern: str, repl: str):
        pass


class OrderedSet:
    def __init__(self, *args):
        self._values = dict()
        self.items = []
        for a in args:
            self.add(a)

    def add(self, *items):
        pass


def produce_require_dict(js_dependencies, js_host) -> dict:
    pass


def replace_placeholder(html: str) -> str:
    pass


def replace_placeholder_with_quotes(html: str) -> str:
    pass


# def _flat(obj):
#     if hasattr(obj, "js_dependencies"):
#         return list(obj.js_dependencies)
#
#     if isinstance(obj, (list, tuple, set)):
#         return obj
#
#     return (obj,)  # tuple


def _expand(dict_generator):
    pass


def _clean_dict(mydict):
    pass


def _clean_array(myarray):
    pass


def remove_key_with_none_value(incoming_dict):
    pass
