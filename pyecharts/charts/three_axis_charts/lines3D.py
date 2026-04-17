from ... import options as opts
from ... import types
from ...charts.chart import Chart3D
from ...globals import ChartType
from ...options import InitOpts, RenderOpts


class Lines3D(Chart3D):
    """
    Lines 3D
    """

    def __init__(
        self,
        init_opts: types.Init = InitOpts(),
        render_opts: types.RenderInit = RenderOpts(),
    ):
        super().__init__(init_opts, render_opts)
        self._3d_chart_type = ChartType.LINES3D

    def add(
        self,
        series_name: str,
        data_pair: types.Sequence,
        coordinate_system: str,
        *,
        geo_3d_index: types.Numeric = 0,
        globe_index: types.Numeric = 0,
        is_polyline: bool = False,
        is_show_lines_effect: bool = False,
        lines_effect_period: types.Numeric = 4,
        lines_effect_constant_speed: types.Optional[types.Numeric] = None,
        lines_effect_trail_width: types.Numeric = 4,
        lines_effect_trail_length: types.Numeric = 0.1,
        lines_effect_trail_color: types.Optional[str] = None,
        lines_effect_trail_opacity: types.Optional[types.Numeric] = None,
        blend_mode: str = "source-over",
        linestyle_opts: types.Optional[types.LineStyle] = None,
        z_level: types.Numeric = -10,
        is_silent: bool = False,
    ):
        pass
