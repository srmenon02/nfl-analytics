import nflreadpy as nfl
import pandas as pd
from scripts.plot import *
from scripts.data import DataSet
from scripts.loader import Loader, PbpLoader
from scripts.game import Game

if __name__ == "__main__":
    nfl_2026 = DataSet.from_loader(PbpLoader(2026))
    nfl_2026.fill_na()
    nfl_2026.clean_plays()

    offensive_epa = nfl_2026.team_averages(stat='epa')
    defensive_epa = nfl_2026.team_averages(stat='epa', offense=False)

    rush_epa = nfl_2026.filter_on_stat("rush", 1).team_averages(stat= 'epa')
    pass_epa = nfl_2026.filter_on_stat("pass", 1).team_averages(stat = 'epa')

    offensive_success_rate = nfl_2026.team_averages(stat="success")
    defensive_success_rate = nfl_2026.team_averages(stat='success', offense = False)

    BarPlot(offensive_epa, title="Offensive EPA/Play", stat_label="Offensive EPA/play").plot()
    BarPlot(defensive_epa, title="Defensive EPA/Play", stat_label="Defensive EPA/play", descending=False).plot()
    BarPlot(rush_epa, title = "Rush EPA/play", stat_label="Rush EPA/play").plot()
    BarPlot(pass_epa, title = "Pass EPA/play", stat_label="Pass EPA/play").plot()
    BarPlot(offensive_success_rate, title="Offensive Sucess Rate", stat_label="Offensive Success Rate").plot()
    BarPlot(defensive_success_rate, title="Defensive Sucess Rate", stat_label="Defensive Success Rate", descending=False).plot()

    ScatterPlot(x=offensive_epa, y=defensive_epa, title="Offensive v Defense EPA/play", x_label="Offensive EPA/play", y_label="Defensive EPA/play", invert_y=True).plot()
    ScatterPlot(x=rush_epa, y=pass_epa, title="Rush v Pass EPA/play", x_label="Rush EPA/play", y_label="Pass EPA/play").plot()
    ScatterPlot(x=offensive_success_rate, y=defensive_success_rate, title="Offensive v Defensive Success Rate", x_label="Offensive Success Rate", y_label="Defensive Success Rate", invert_y=True).plot()

    nfl_2026.remove_garbage_time(lower_bound=0.05, upper_bound=.95)
    path = PLOTS_DIR / "no-garbage-time"

    offensive_epa = nfl_2026.team_averages(stat='epa')
    defensive_epa = nfl_2026.team_averages(stat='epa', offense=False)

    rush_epa = nfl_2026.filter_on_stat("rush", 1).team_averages(stat= 'epa')
    pass_epa = nfl_2026.filter_on_stat("pass", 1).team_averages(stat = 'epa')

    offensive_success_rate = nfl_2026.team_averages(stat="success")
    defensive_success_rate = nfl_2026.team_averages(stat='success', offense = False)

    BarPlot(offensive_epa, title="Offensive EPA/Play", stat_label="Offensive EPA/play", path = path).plot()
    BarPlot(defensive_epa, title="Defensive EPA/Play", stat_label="Defensive EPA/play", path = path, descending=False).plot()
    BarPlot(rush_epa, title = "Rush EPA/play", stat_label="Rush EPA/play", path = path).plot()
    BarPlot(pass_epa, title = "Pass EPA/play", stat_label="Pass EPA/play", path = path).plot()
    BarPlot(offensive_success_rate, title="Offensive Sucess Rate", stat_label="Offensive Success Rate", path = path).plot()
    BarPlot(defensive_success_rate, title="Defensive Sucess Rate", stat_label="Defensive Success Rate", path = path, descending=False).plot()

    ScatterPlot(x=offensive_epa, y=defensive_epa, title="Offensive v Defense EPA/play", x_label="Offensive EPA/play", y_label="Defensive EPA/play", path = path, invert_y=True).plot()
    ScatterPlot(x=rush_epa, y=pass_epa, title="Rush v Pass EPA/play", x_label="Rush EPA/play", y_label="Pass EPA/play", path = path).plot()
    ScatterPlot(x=offensive_success_rate, y=defensive_success_rate, title="Offensive v Defensive Success Rate", x_label="Offensive Success Rate", y_label="Defensive Success Rate", path = path, invert_y=True).plot()

