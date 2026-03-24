import os
from demographic_data_analyzer import calculate_demographic_data


def test_calculate_demographic_data_should_return_expected_keys():
    data_file = os.path.join(os.path.dirname(__file__), 'adult.data.csv')
    if not os.path.exists(data_file):
        # If dataset is not present in this workspace, skip or assert nothing
        import pytest
        pytest.skip('adult.data.csv not found in workspace; no test data available.')

    result = calculate_demographic_data(print_data=False, file_path=data_file)
    expected_keys = {
        'race_count', 'average_age_men', 'percentage_bachelors', 'higher_education_rich',
        'lower_education_rich', 'min_work_hours', 'rich_percentage',
        'highest_earning_country', 'highest_earning_country_percentage', 'top_IN_occupation'
    }
    assert set(result.keys()) == expected_keys
    assert isinstance(result['race_count'], (dict, type(None))) or hasattr(result['race_count'], 'to_dict')
    assert isinstance(result['average_age_men'], float)
    assert isinstance(result['percentage_bachelors'], float)
    assert 0 <= result['percentage_bachelors'] <= 100
    assert 0 <= result['higher_education_rich'] <= 100
    assert 0 <= result['lower_education_rich'] <= 100
    assert result['min_work_hours'] >= 1
    assert 0 <= result['rich_percentage'] <= 100
    assert 0 <= result['highest_earning_country_percentage'] <= 100
