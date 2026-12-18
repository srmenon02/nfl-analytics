import pandas as pd
from scripts.loader import Loader

class DataSet:
    def __init__(self, df: pd.DataFrame):
        self.dataset = df

    @classmethod
    def from_loader(cls, loader: Loader) -> "DataSet":
        return cls(loader.load())
    def return_dataset(self):
        return self.dataset

    def clean_plays(self):
        self.dataset = self.dataset[self.dataset["qb_kneel"] != 1]
        self.dataset = self.dataset[self.dataset["qb_spike"] != 1]
        self.dataset = self.dataset[self.dataset["penalty"] != 1]
        self.dataset = self.dataset[self.dataset["two_point_attempt"] != 1]

    def remove_garbage_time(self, lower_bound: float = 0.1, upper_bound: float = 0.9):
        if lower_bound <=0 or upper_bound >= 1:
            raise ValueError("Win Probability must be between 0 and 1")
        self.dataset = self.dataset[self.dataset["wp"] > lower_bound]
        self.dataset = self.dataset[self.dataset["wp"] < upper_bound]

    def fill_na(self) -> "DataSet":
        str_cols = self.dataset.select_dtypes(include=['object', 'string']).columns
        num_cols = self.dataset.select_dtypes(include=['number']).columns
        self.dataset[num_cols] = self.dataset[num_cols].fillna(0)
        self.dataset[str_cols] = self.dataset[str_cols].fillna("N/A")
        return DataSet(self.dataset)

    def filter_on_stat(self, col: str, val):
        return DataSet(self.dataset[self.dataset[col] == val])

    def all_teams(self):
        return self.dataset['home_team'].unique()
    
    def filter_team(self, team: str):
        return self.dataset[(self.dataset['home_team'] == team) | (self.dataset['away_team'] == team) ]

    def team_averages(self, stat: str, offense: bool = True):
        team_col = "posteam" if offense else "defteam"
        return self.dataset.groupby(team_col)[stat].mean().drop("N/A", errors="ignore").to_dict()
    
    def team_average_per_play(self, team: str, stat: 'str', offense = True):
        df = self.filter_team(team)
        df = df[df['posteam'] == team] if offense else df[df['defteam'] == team]
        return df[stat].mean()

    def _all_stats(self):
        return list(self.dataset.columns)

    def stat_search(self,substr: str):
        return [s for s in self._all_stats() if substr in s]
