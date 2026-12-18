class Play:
    def __init__(self, row):
        self.row = row

    def __play_lookup(self, col):
        try:
            return getattr(self.row, col, None)
        except:
            raise ValueError("Column ", col, " does not exist")

    def description(self):
        return str(self.__play_lookup("desc"))
    
    @property
    def is_td(self):
        return int(self.__play_lookup("touchdown")) == 1
    @property
    def is_safety(self):
        return int(self.__play_lookup("safety")) == 1
    @property
    def fg_made(self):
        return "made" in self.__play_lookup("field_goal_result").lower()
    @property
    def xp_made(self):
        return "good" in self.__play_lookup("extra_point_result").lower()
    @property
    def made_2pt(self):
        return "success" in self.__play_lookup("two_point_conv_result").lower()
    def is_scoring_play(self):
        return self.is_td or self.fg_made or self.xp_made or self.made_2pt or self.is_safety

    @property
    def qb_kneel(self):
        return int(self.__play_lookup("qb_kneel")) == 1

    @property
    def qb_kneel(self):
        return int(self.__play_lookup("qb_spike")) == 1

    @property
    def penalty(self):
        return int(self.__play_lookup("penalty")) == 1

    @property
    def attempt_2pt(self):
        return int(self.__play_lookup("two_point_attempt")) == 1
