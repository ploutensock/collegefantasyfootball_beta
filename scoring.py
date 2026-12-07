"""Points awarded for a KenPom rank. Ranks are scored in groups of five."""

# Points for ranks 1-5, 6-10, ..., 361-365
_POINTS_BY_GROUP = [
    25.0, 19.86, 17.29, 15.57, 14.29, 13.26, 12.4, 11.66, 11.02, 10.45,
    9.94, 9.47, 9.04, 8.64, 8.28, 7.93, 7.61, 7.31, 7.02, 6.75,
    6.5, 6.25, 6.02, 5.79, 5.58, 5.37, 5.18, 4.99, 4.8, 4.62,
    4.45, 4.29, 4.13, 3.97, 3.82, 3.67, 3.53, 3.39, 3.26, 3.12,
    2.99, 2.87, 2.75, 2.63, 2.51, 2.4, 2.28, 2.17, 2.07, 1.96,
    1.86, 1.76, 1.66, 1.56, 1.47, 1.37, 1.28, 1.19, 1.1, 1.02,
    0.93, 0.85, 0.76, 0.68, 0.6, 0.52, 0.44, 0.37, 0.29, 0.22,
    0.14, 0.07, 0.0,
]


def points_for_rank(rank):
    """Points for a rank; 0 for anything outside 1-365."""
    if rank is None or not 1 <= rank <= len(_POINTS_BY_GROUP) * 5:
        return 0.0
    return _POINTS_BY_GROUP[(rank - 1) // 5]
