from outlier_detection import detect_outliers_iqr

def test_detect_outliers_flags_extreme_value():
    data = [1, 2, 2, 1, 2, 1, 2, 100]
    result = detect_outliers_iqr(data)
    assert result == [100]
