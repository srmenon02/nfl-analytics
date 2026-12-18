import nflreadpy as nfl
import pandas as pd
from scripts.plot import *
from scripts.data import DataSet
from scripts.loader import Loader, PbpLoader
from scripts.game import Game
from scripts.metric import Metric
from scripts.report import Report

METRICS = [
    Metric("Offensive EPA/play", "epa"),
    Metric("Defensive EPA/play", "epa", offense = False, descending = False),
    Metric("Rush EPA/play", "epa", play_type = "rush"),
    Metric("Pass EPA/play", "epa", play_type="pass"),
    Metric("Offensive Success Rate", "success"),
    Metric("Defensive Success Rate", "success", offense = False, descending = False)
]

SCATTERS = [
    ("Offensive EPA/play", "Defensive EPA/play"),
    ("Rush EPA/play", "Pass EPA/play"),
    ("Offensive Success Rate", "Defensive Success Rate"),
]

if __name__ == "__main__":
    nfl_2026 = DataSet.from_loader(PbpLoader(2026))
    nfl_2026.fill_na()
    nfl_2026.clean_plays()

    nfl_2026_no_garbage_time = nfl_2026
    nfl_2026_no_garbage_time.remove_garbage_time(lower_bound=0.5, upper_bound=0.95)
    
    report = Report(METRICS, SCATTERS)

    report.make_plots(nfl_2026)
    report.make_plots(nfl_2026_no_garbage_time, path = PLOTS_DIR / "no-garbage-time")
    