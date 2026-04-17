from ... import options as opts
from ... import types
from ...charts.basic_charts.geo import GeoChartBase
from ...commons.utils import OrderedSet, JsCode
from ...exceptions import NonexistentCoordinatesException
from ...globals import ChartType

GMAP_API = "https://maps.googleapis.com/maps/api/js?key={}"


class GMap(GeoChartBase):
    """
    <<< GMap(Google Map) coordinate system >>>

    Support scatter plot, line.
    """

    def __init__(
        self,
        init_opts: types.Init = opts.InitOpts(),
        is_ignore_nonexistent_coord: bool = False,
        render_opts: types.RenderInit = opts.RenderOpts(),
    ):
        super().__init__(init_opts=init_opts, render_opts=render_opts)
        self.js_dependencies.add("gmap")
        self._is_geo_chart = True
        self._coordinate_system: types.Optional[str] = "gmap"
        self.gmap_js_functions: OrderedSet = OrderedSet()
        self._is_ignore_nonexistent_coord = is_ignore_nonexistent_coord

    def _feed_data(self, data_pair: types.Sequence, type_: str) -> types.Sequence:
        pass

    def add_schema(
        self,
        gmap_ak: str,
        center: types.Sequence,
        zoom: types.Union[types.Numeric, str] = None,
        is_render_on_map: bool = True,
        z_index: types.Optional[int] = None,
        is_roam: bool = True,
    ):
        pass

    def add_control_panel(
        self,
        is_add_traffic_layer: bool = False,
    ):
        pass
