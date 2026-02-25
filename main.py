import sys
import argparse
import csv
import tabulate

def read_csv(path: str):
    rows = list()

    try:
        with open(path, 'r', encoding='utf-8') as file:
            reader = csv.reader(file)
            for row in reader:
                rows.append(row)
    except:
        raise ValueError(f'Не удалось открыть файл: {path}')
    
    return rows

def parse_rows(rows: list):
    data = dict()
    repeats = dict()
    is_header = True

    for row in rows:
        if is_header:
            gdp_index = row.index('gdp')
            is_header = False
            continue

        country_name = row[0]
        gdp = int(row[gdp_index])

        if data.get(country_name) == None:
            data[country_name] = gdp
            repeats[country_name] = 1
            continue

        data[country_name] += gdp
        repeats[country_name] += 1

    return data, repeats

def calc_gdp(data: dict, repeats: dict):
    for country_name in data:
        data[country_name] /= repeats[country_name]

def fmt_report(data: dict):
    report = list()
    row_ids = list()
    id_counter = 1

    for country_name in data:
        report.append([country_name, data[country_name]])
        row_ids.append(id_counter)

        id_counter += 1

    report.sort(key=lambda x: x[1], reverse=True)
    report.insert(0, ['country', 'gdp'])

    return report, row_ids

def combine_data(data: dict, repeats: dict, new_data: dict, new_repeats: dict):
    for country_name in new_data:
        if data.get(country_name) == None:
            data[country_name] = new_data[country_name]
            repeats[country_name] = new_repeats[country_name]
            continue

        data[country_name] += new_data[country_name]
        repeats[country_name] += new_repeats[country_name]

    return data, repeats

def create_file_report(filename: str, report: list):
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerows(report)
    except:
        print(f'Не удалось создать файл: {filename}')
        sys.exit(1)

def main():
    data = dict()
    repeats = dict()

    parser = argparse.ArgumentParser()
    parser.add_argument('--files', nargs='+')
    parser.add_argument('--report', nargs=1)

    args = parser.parse_args()

    for file in args.files:
        try:
            rows = read_csv(file)
            new_data, new_repeats = parse_rows(rows)
            data, repeats = combine_data(data, repeats, new_data, new_repeats)
        except ValueError as err_text:
            print(err_text)
            sys.exit(1)

    calc_gdp(data, repeats)
    report, row_ids = fmt_report(data)

    print(tabulate.tabulate(
        report,
        headers='firstrow',
        tablefmt='github',
        showindex=row_ids
    ))

    if args.report and len(args.report) == 1:
        create_file_report(args.report[0], report)

if __name__ == '__main__':
    main()