from scripts.data import DataSet


class Metric:
    def __init__(self, label: str, stat: str, offense: bool = True, play_type: str | None = None, descending: bool = True):
        self.label = label
        self.stat = stat
        self.offense = offense
        self.play_type = play_type
        self.descending = descending
    def return_label(self):
        return self.label
    def compute(self, data: DataSet) -> dict:
        if self.play_type:
            data = data.filter_on_stat(self.play_type, 1)
        return data.team_averages(self.stat, offense=self.offense)

