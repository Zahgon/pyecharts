from ... import options as opts
from ... import types
from ...charts.chart import Chart
from ...globals import ChartType


class Parallel(Chart):
    """
    <<< Parallel >>>

    Parallel coordinate systems are commonly used to visualize graphs of
    high dimensional data.
    """

    def __init__(
        self,
        init_opts: types.Init = opts.InitOpts(),
        render_opts: types.RenderInit = opts.RenderOpts(),
    ):
        super().__init__(init_opts=init_opts, render_opts=render_opts)
        self.options.update(parallel=opts.ParallelOpts().opts)

    def add_schema(
        self,
        schema: types.Sequence[types.Union[opts.ParallelAxisOpts, dict]],
        parallel_opts: types.Union[opts.ParallelOpts, dict, None] = None,
    ):
        pass

    def add(
        self,
        series_name: str,
        data: types.Sequence[types.Union[opts.ParallelItem, dict]],
        *,
        coordinate_system: types.Optional[str] = "parallel",
        coordinate_system_usage: types.Optional[str] = None,
        coord: types.Union[types.Sequence, types.Numeric, str] = None,
        parallel_index: types.Optional[types.Numeric] = None,
        parallel_id: types.Optional[types.Numeric] = None,
        color_by: types.Optional[str] = None,
        inactive_opacity: types.Optional[types.Numeric] = 0.05,
        active_opacity: types.Optional[types.Numeric] = 1,
        is_realtime: bool = True,
        is_smooth: bool = False,
        z_level: types.Numeric = 0,
        z: types.Numeric = 2,
        linestyle_opts: types.LineStyle = opts.LineStyleOpts(),
        tooltip_opts: types.Tooltip = None,
        itemstyle_opts: types.ItemStyle = None,
        emphasis_opts: types.Emphasis = None,
    ):
        pass
