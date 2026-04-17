from ... import options as opts
from ... import types
from ...charts.basic_charts.geo import GeoChartBase
from ...commons.utils import OrderedSet, JsCode
from ...exceptions import NonexistentCoordinatesException
from ...globals import ChartType


class LMap(GeoChartBase):
    """
    <<< LMap(leaflet) coordinate system >>>

    Support scatter plot, line.
    """

    def __init__(
        self,
        init_opts: types.Init = opts.InitOpts(),
        is_ignore_nonexistent_coord: bool = False,
        render_opts: types.RenderInit = opts.RenderOpts(),
    ):
        super().__init__(init_opts=init_opts, render_opts=render_opts)
        self.js_dependencies.add("lmap-css")
        self.js_dependencies.add("lmap-src")
        self.js_dependencies.add("lmap")
        self._is_geo_chart = True
        self._coordinate_system: types.Optional[str] = "lmap"
        self.lmap_js_functions: OrderedSet = OrderedSet()
        self._is_ignore_nonexistent_coord = is_ignore_nonexistent_coord

    def _feed_data(self, data_pair: types.Sequence, type_: str) -> types.Sequence:
        pass

    def add_schema(
        self,
        center: types.Sequence,
        zoom: types.Union[types.Numeric, str] = None,
        is_enable_resize: bool = True,
        is_render_on_map: bool = True,
        is_layer_interactive: bool = True,
        is_large: bool = False,
    ):
        pass
