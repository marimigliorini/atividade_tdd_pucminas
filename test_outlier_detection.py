from hypothesis import given, strategies as st
from outlier_detection import detect_outliers_iqr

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
