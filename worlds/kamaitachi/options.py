from Options import PerGameCommonOptions, Range, FreeText, NumericOption


class KTGameName(FreeText):
    """
    What game is being played?

    This refers to kamaitachi's API game names, under the supportedGames field (https://kamai.tachi.ac/api/v1/games)
    """
    display_name = "API Game Name"

class KTPlayStyle(FreeText):
    """
    What style is being played of the game?
    """
    display_name = "Play Style"

class KTMinDifficulty(NumericOption):
    """
    What is the minimum difficulty constant for goals in this game?
    """
    display_name = "Minimum Difficulty"

class KTMaxDifficulty(NumericOption):
    """
    What is the maximum difficulty constant for goals in this game?
    """
    display_name = "Maximum Difficulty"

class KTScoreDivisor(NumericOption):
    """
    Because some games use a fraction of a percentage point as a barrier for certain ranks
    """

class KTSegaLevelSelect(Range):
    game: KTGameName
    play_style: KTPlayStyle