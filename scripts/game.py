import pandas as pd
from scripts.data import DataSet
from scripts.play import Play


class Game:
    def __init__(self, pbp: DataSet, game_id: str):
        self.game_id = game_id
        try:
            pbp = pbp.return_dataset()
            self.df = pbp[pbp["game_id"] == game_id]
        except:
            raise ValueError("Game ID:", game_id, "does not exist")
    @property
    def num_plays(self):
        return len(self.df)
    
    def plays(self):
        for row in self.df.itertuples():
            yield Play(row)

    def clean_plays(self):
        self.df = self.df[self.df["qb_kneel"] != 1]
        self.df = self.df[self.df["qb_spike"] != 1]
        self.df = self.df[self.df["penalty"] != 1]
        self.df = self.df[self.df["two_point_attempt"] != 1]

    def remove_garbage_time(self):
        self.df = self.df[self.df["wp"] > .1 and self.df['wp'] < .9]

    def scoring_plays(self):
        return [p for p in self.plays() if p.is_scoring_play()]

    def scoring_summary(self):
        return [p.description() for p in self.scoring_plays()]