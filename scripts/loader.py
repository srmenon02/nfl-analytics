from typing import Protocol
import pandas as pd
import nflreadpy as nfl

class Loader(Protocol):
    def load(self) -> pd.DataFrame: ...

class PbpLoader:
    def __init__(self, seasons: int | list[int]):
        self.seasons = seasons

    def load(self) -> pd.DataFrame:
        return nfl.load_pbp(self.seasons).to_pandas()


