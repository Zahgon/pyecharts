from ... import options as opts
from ... import types
from ...charts.chart import Chart
from ...globals import ChartType


class Custom(Chart):
    """
    <<< Custom >>>

    Custom series allows you to customize the rendering of graphical elements
    in the series. This enables the extension of different charts.
    """

    def register_echarts_x(self, chart_type: str):
        pass

    def add_xaxis(self, xaxis_data: types.Sequence):
        pass

    def add(
        self,
        series_name: str,
        render_item: types.JSFunc,
        *,
        type_: str = ChartType.CUSTOM,
        color_by: str = "series",
        is_legend_hover_link: bool = True,
        coordinate_system: str = "cartesian2d",
        coordinate_system_usage: types.Optional[str] = None,
        coord: types.Union[types.Sequence, types.Numeric, str] = None,
        x_axis_index: types.Numeric = 0,
        xaxis_id: types.Optional[types.Numeric] = None,
        y_axis_index: types.Numeric = 0,
        yaxis_id: types.Optional[types.Numeric] = None,
        polar_index: types.Numeric = 0,
        polar_id: types.Optional[types.Numeric] = None,
        single_axis_index: types.Optional[types.Numeric] = None,
        single_axis_id: types.Optional[types.Numeric] = None,
        geo_index: types.Numeric = 0,
        geo_id: types.Optional[types.Numeric] = None,
        calendar_index: types.Numeric = 0,
        calendar_id: types.Optional[types.Numeric] = None,
        matrix_index: types.Optional[types.Numeric] = None,
        matrix_id: types.Optional[types.Numeric] = None,
        dataset_index: types.Numeric = 0,
        series_layout_by: str = "column",
        selected_mode: types.Union[bool, str] = False,
        dimensions: types.Optional[types.Sequence] = None,
        encode: types.Union[types.Sequence, dict, None] = None,
        data: types.Optional[types.Sequence] = None,
        is_clip: bool = True,
        z_level: types.Numeric = 0,
        z: types.Numeric = 2,
        itemstyle_opts: types.ItemStyle = None,
        tooltip_opts: types.Tooltip = None,
        label_opts: types.Label = None,
        emphasis_opts: types.Emphasis = None,
        item_payload_opts: types.CustomItemPayload = None,
    ):
        pass
