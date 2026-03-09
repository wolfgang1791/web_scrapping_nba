def get_match_struct():
    return {
        "team_1": "",
        "team_2": "",
        "score_1": 0,
        "score_2": 0,
        "diff": 0,
        "total_points": 0,
        "quarters": {
            "team_1": {"q1": 0, "q2": 0, "q3": 0, "q4": 0},
            "team_2": {"q1": 0, "q2": 0, "q3": 0, "q4": 0}
        },
        "winner": "",
        "date": None,
    }