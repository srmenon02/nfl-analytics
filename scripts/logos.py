from pathlib import Path
import matplotlib.pyplot as plt
import nflreadpy as nfl
import urllib.request

LOGOS_DIR = Path(__file__).resolve().parent.parent / "data/logos/"

class Logos:
    def __init__(self, logo_size_px = 25):
        if not LOGOS_DIR.exists():
            LOGOS_DIR.mkdir(parents=True, exist_ok=True)
        self.logo_size_px = logo_size_px
        self.logo_directory = LOGOS_DIR
        self.teams = nfl.load_teams().to_pandas().set_index('team_abbr')

    def url_lookup(self, team: str):
        try:
            return self.teams.loc[team, 'team_logo_espn']
        except:
            raise ValueError("Team ", team, " has no logo")

    def get_logo(self, team: str):
        path = Path(LOGOS_DIR / (team + ".png"))
        if not path.exists():
            urllib.request.urlretrieve(self.url_lookup(team), path)
        return plt.imread(path)

    def get_logo_size(self):
        return self.logo_size_px