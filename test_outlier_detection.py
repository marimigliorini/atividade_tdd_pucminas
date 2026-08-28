from hypothesis import given, strategies as st
from outlier_detection import detect_outliers_iqr, detect_outliers_iqr_buggy

def test_detect_outliers_flags_extreme_value():
    data = [1, 2, 2, 1, 2, 1, 2, 100]
    result = detect_outliers_iqr(data)
    assert result == [100]


@given(
    st.lists(
        st.floats(min_value=-1e3, max_value=1e3, allow_nan=False, allow_infinity=False),
        min_size=6,
        max_size=20,
    )
)
def test_detect_outliers_extreme_insertion(scores):
    extreme = max(abs(s) for s in scores) * 1000 + 1e6
    with_outlier = scores + [extreme]
    result = detect_outliers_iqr(with_outlier)
    assert with_outlier[-1] in result


def test_detect_outliers_flags_extreme_value_buggy():
    data = [1, 2, 2, 1, 2, 1, 2, 100]
    result = detect_outliers_iqr_buggy(data)
    assert result == [100]


@given(
    st.lists(
        st.integers(min_value=0, max_value=10),
        min_size=6,
        max_size=20,
    )
)
def test_detect_outliers_repeated_extreme_buggy(scores):
    extreme = 1000
    with_outliers = scores + [extreme] * 5
    result = detect_outliers_iqr_buggy(with_outliers)
    assert extreme in result

