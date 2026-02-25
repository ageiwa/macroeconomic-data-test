from main import parse_rows, fmt_report, combine_data

def test_parse_rows():
    rows = [
        ['country', 'year', 'gdp', 'gdp_growth', 'inflation', 'unemployment', 'population', 'continent'],
        ['United States', '2023', '25462', '2.1', '3.4', '3.7', '339', 'North America'],
        ['United States', '2022', '23315', '2.1', '8.0', '3.6', '338', 'North America'],
        ['United States', '2021', '22994', '5.9', '4.7', '5.3', '337', 'North America'],
        ['China', '2023', '17963', '5.2', '2.5', '5.2', '1425', 'Asia'],
        ['China', '2022', '17734', '3.0', '2.0', '5.6', '1423', 'Asia'],
        ['China', '2021', '17734', '8.4', '1.0', '5.1', '1420', 'Asia']
    ]

    test_data = dict({
        'United States': 71771,
        'China': 53431
    })

    test_repeats = dict({
        'United States': 3,
        'China': 3
    })

    data, repeats = parse_rows(rows)

    for country_name in data:
        assert data[country_name] == test_data[country_name]

    for country_name in repeats:
        assert repeats[country_name] == test_repeats[country_name]

def test_fmt_report():
    test_data = dict({
        'United States': 71771,
        'China': 53431
    })

    report, row_ids = fmt_report(test_data)

    assert report[1][0] == 'United States'
    assert report[1][1] == 71771

    assert report[2][0] == 'China'
    assert report[2][1] == 53431
    
    assert len(row_ids) == 2

    for i in range(2):
        assert i + 1 == row_ids[i]

def test_combine_data():
    test_data = dict({
        'United States': 100,
        'China': 200
    })

    test_repeats = dict({
        'United States': 1,
        'China': 1
    })

    test_new_data = dict({
        'United States': 100,
        'China': 200,
        'Japan': 300
    })

    test_new_repeats = dict({
        'United States': 1,
        'China': 1,
        'Japan': 1
    })

    data, repeats = combine_data(test_data, test_repeats, test_new_data, test_new_repeats)

    assert data['United States'] == 200
    assert data['China'] == 400
    assert data['Japan'] == 300

    assert repeats['United States'] == 2
    assert repeats['China'] == 2
    assert repeats['Japan'] == 1