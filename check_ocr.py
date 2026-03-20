import os
import openpyxl
from config import keywords_path, ocr_directory, iu_directory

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


def direct_search(keywords_all, subkeywords_all, cur_app, dir, type):
    files = os.listdir(dir)
    for file in files:
        pre_app, this_app, index, time_stamp = file[:-4].split('_')
        if (pre_app == cur_app):
            path = os.path.join(dir, file)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read().replace('\n', '').lower()
                for app in keywords_all:
                    if (app != this_app):
                        for keyword in keywords_all[app]:
                            if (keyword in content):
                                values = [app, this_app, keyword, keyword, pre_app, this_app, index, time_stamp, file]
                                num = write_result('result.xlsx', values, type + "_key")
                                if (num > 0):
                                    print(f'OCR: {num}\t{app} -> {this_app}: {keyword}\tfound in {file}')
                            else:
                                for subkeyword in subkeywords_all[app][keyword]:
                                    if (subkeyword in content):
                                        values = [app, this_app, subkeyword, keyword, pre_app, this_app, index, time_stamp, file]
                                        num = write_result('result.xlsx', values, type + "_subkey")
                                        if (num > 0):
                                            print(f'OCR: {num}\t{app} -> {this_app}: {subkeyword}\tfound in {file}')
                                        break


def process_keywords(dir, type):
    keywords_all = {}
    subkeywords_all = {}
    keywords_data = openpyxl.load_workbook(keywords_path)['Sheet1']
    subkeywords_data = openpyxl.load_workbook(keywords_path)['Sheet2']
    for i in range(1, keywords_data.max_row + 1):
        keywords = []
        subkeywords = {}
        cur_app = keywords_data.cell(row = i, column = 1).value
        for j in range(2, keywords_data.max_column + 1):
            cell = keywords_data.cell(row = i, column = j)
            if (cell.value != None):
                keywords.append(cell.value.lower())
            cell_sub = subkeywords_data.cell(row = i, column = j)
            if (cell_sub.value != None):
                subkeys = cell_sub.value.split(',')
                subkeywords[cell.value.lower()] = subkeys
        keywords_all[cur_app] = keywords
        subkeywords_all[cur_app] = subkeywords
        direct_search(keywords_all, subkeywords_all, cur_app, dir, type)


if __name__ == '__main__':
    process_keywords(ocr_directory, "ocr")
    process_keywords(iu_directory, "iu")
