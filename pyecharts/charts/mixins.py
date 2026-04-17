from ..render import engine


class ChartMixin:
    def add_js_funcs(self, *fns):
        pass

    def add_js_events(self, *fns):
        pass

    def load_javascript(self):
        pass


class CompositeMixin(ChartMixin):
    def __iter__(self):
        for chart in self._charts:
            yield chart

    def __len__(self):
        return len(self._charts)
