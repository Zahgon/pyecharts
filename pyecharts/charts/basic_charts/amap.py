from ... import options as opts
from ... import types
from ...charts.basic_charts.geo import GeoChartBase
from ...commons.utils import OrderedSet, JsCode
from ...exceptions import NonexistentCoordinatesException
from ...globals import ChartType

AMAP_API = "https://webapi.amap.com/maps?v=2.0&key={}&plugin=AMap.Scale,AMap.ToolBar"


class AMap(GeoChartBase):
    """
    <<< AMap(GaoDe) coordinate system >>>

    Support scatter plot, line.
    """

    def __init__(
        self,
        init_opts: types.Init = opts.InitOpts(),
        is_ignore_nonexistent_coord: bool = False,
        render_opts: types.RenderInit = opts.RenderOpts(),
    ):
        super().__init__(init_opts=init_opts, render_opts=render_opts)
        self.js_dependencies.add("amap")
        self._is_geo_chart = True
        self._coordinate_system: types.Optional[str] = "amap"
        self.amap_js_functions: OrderedSet = OrderedSet()
        self._is_ignore_nonexistent_coord = is_ignore_nonexistent_coord

    def _feed_data(self, data_pair: types.Sequence, type_: str) -> types.Sequence:
        pass

    def add_schema(
        self,
        amap_ak: str,
        center: types.Sequence,
        zoom: types.Union[types.Numeric, str] = None,
        is_enable_resize: bool = True,
        map_style: types.Optional[dict] = None,
        is_render_on_map: bool = True,
        is_layer_interactive: bool = True,
        is_large: bool = False,
    ):
        pass

    def add_control_panel(
        self,
        is_add_satellite_layer: bool = False,
        is_add_road_net_layer: bool = False,
    ):
        pass
