from pathlib import Path
from scripts.data import DataSet
from scripts.metric import Metric
from scripts.plot import BarPlot, ScatterPlot, PLOTS_DIR


class Report:
    def __init__(self, metrics: list[Metric], scatters: list[tuple[str, str]]):
        self.metrics = {m.return_label(): m for m in metrics}
        self.scatters = scatters

    def make_plots(self, data:DataSet, path: Path = PLOTS_DIR):
        print("Dataset", data)
        print("Metrics Items: ", [m for label, m in self.metrics.items()])
        values = {label: m.compute(data) for label, m in self.metrics.items()}

        for label, m in self.metrics.items():
            BarPlot(values[label], title=label, stat_label = label,
                    descending=m.descending, path = path).plot()

        for x, y in self.scatters:
            ScatterPlot(x=values[x], y=values[y], title=f"{x} vs {y}",
                        x_label = x, y_label = y,
                        invert_y=not self.metrics[y].descending, path = path).plot()