import matplotlib.pyplot as plt
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from pathlib import Path
from scripts.logos import Logos
import re
import numpy as np

PLOTS_DIR = Path(__file__).resolve().parent.parent / "plots"

def safe_filename(title:str):
    name = re.sub(r'[\\/:*?"<>|]', "-", title)  
    name = re.sub(r"\s+", " ", name).strip(" .")
    return name or "untitled"

def sort_dict(data: dict):
    return dict(sorted(data.items(), key=lambda item: item[1], reverse=True))


class Plot:
    def __init__(self, title: str, path: str = PLOTS_DIR):
        self.title = title
        self.logos = Logos()
        self.path = path

    def draw(self, ax: plt.Axes):
        raise NotImplementedError

    def save_fig(self, fig: plt.Figure):
            self.path.mkdir(parents=True, exist_ok=True)
            fig.savefig(self.path / f"{safe_filename(self.title)}.png", dpi=300)

    def plot(self):
        fig, ax = plt.subplots(figsize=self.figsize)
        self.draw(ax)
        ax.set_title(self.title)
        self.save_fig(fig)

    def _add_logo(self, ax: plt.Axes, team: str, xy, offset=(0,0)):
        logo = self.logos.get_logo(team)
        zoom = self.logos.get_logo_size() / max(logo.shape[:2])
        box = AnnotationBbox(
            OffsetImage(logo, zoom = zoom), xy,
            xybox = offset, boxcoords="offset points",
            frameon = False
        )
        ax.add_artist(box)

class BarPlot(Plot):
    def __init__(self,data: dict, title: str, stat_label: str, descending = True, path: Path = PLOTS_DIR):
        self.figsize = (8,10)
        super().__init__(title = title, path = path)
        self.data = sort_dict(data)
        self.x_data = list(self.data)
        self.y_data = list(self.data.values())
        self.stat_label = stat_label
        self.descending = descending

    def draw(self, ax: plt.Axes):
        bars = ax.barh(self.x_data, self.y_data, height=0.6)
        ax.margins(x=0.25)
        logo_size = self.logos.get_logo_size() 
        ax.bar_label(bars, padding = logo_size * 1.5, fmt='{:,.3f}')
        if self.descending : ax.invert_yaxis()
        ax.set_xlabel(xlabel=self.stat_label)
        ax.set_ylabel(ylabel='Team')
        ax.set_yticks(range(len(self.y_data)), labels=[])
        for i, (team, val) in enumerate(zip(self.x_data, self.y_data)):
            direction = 1 if val >=0 else -1
            offset = direction * (3 + logo_size / 2)
            self._add_logo(ax, team, (val,i), offset=(offset,0))

class ScatterPlot(Plot):
    def __init__(self, x: dict, y: dict, title: str, x_label: str, y_label: str, invert_y = False, path: Path = PLOTS_DIR):
        self.figsize = (8, 10)
        super().__init__(title = title, path = path)
        self.keys = sorted(x.keys() & y.keys())
        self.x = [x[k] for k in self.keys]
        self.y = [y[k] for k in self.keys]
        self.x_label = x_label
        self.y_label = y_label
        self.invert_y = invert_y

    def draw(self, ax: plt.Axes):
        ax.scatter(self.x, self.y, alpha = 0)
        ax.set_xlabel(self.x_label)
        ax.set_ylabel(self.y_label)
        ax.grid(True, linestyle = '--', alpha = 0.5)
        ax.axhline(np.average(self.y), color='black', linewidth=1, zorder=1)
        ax.axvline(np.average(self.x), color='black', linewidth=1, zorder=1)
        for k, xi, yi in zip(self.keys, self.x, self.y):
            self._add_logo(ax, k, (xi, yi))
        if self.invert_y:
            ax.invert_yaxis()