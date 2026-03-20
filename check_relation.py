import os
import openpyxl
from config import keywords_path, rel_directory

def process_keywords():
    keywords_all = {}
    keywords_data = openpyxl.load_workbook(keywords_path)['Sheet1']
    for row in keywords_data.iter_rows(max_row = keywords_data.max_row, max_col = keywords_data.max_column):
        keywords = []
        cur_app = row[0].value
        for cell in row[1:]:
            if (cell.value != None):
                keywords.append(cell.value)
        keywords_all[cur_app] = keywords
    return keywords_all


def is_exist(data, row_num, values):
    if (data.cell(row = row_num, column = 5).value == values[4]
        and data.cell(row = row_num, column = 6).value == values[1]
        and (data.cell(row = row_num, column = 3).value == values[2]
            or data.cell(row = row_num - 1, column = 3).value == values[2])):
        return True
    else:
        return False


def write_result(result_path, values, type):
    result_file = openpyxl.load_workbook(result_path)
    result_data = result_file['Sheet1']
    row_num = result_data.max_row
    if (row_num > 1 and is_exist(result_data, row_num, values)):
        return 0
    values.append(type)
    for i, value in enumerate(values):
        result_data.cell(row = row_num + 1, column = i + 1, value = value)
    result_file.save(result_path)
    return row_num + 1


def check_correlation(rel_dir = rel_directory):
    rel_files = os.listdir(rel_dir)
    keywords_all = process_keywords()
    for rel in rel_files:
        pre_app, this_app, index, time_stamp = rel[:-4].split('_')
        with open(os.path.join(rel_dir, rel), 'r', encoding='utf-8') as f:
            content = f.read()
            if (content != '0'):
                for app in keywords_all:
                    if (app != this_app):
                        if (content in keywords_all[app]):
                            values = [app, this_app, content, content, pre_app, this_app, index, time_stamp, rel]
                            num = write_result('result.xlsx', values, "relation")
                            if (num > 0):
                                print(f'Relation: {num}\t{app} -> {this_app}: {content}\tfound in {rel}')
                            break


if __name__ == '__main__':
    check_correlation()
