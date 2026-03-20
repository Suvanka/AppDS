import os
import openpyxl
from zhipuai import ZhipuAI
from config import keywords_path, iu_directory, rel_directory

client = ZhipuAI(api_key="")
iu_count = 0

def correlation_match(keywords_all, cur_app, iu_dir = iu_directory, rel_dir = rel_directory):
    global iu_count
    global client
    iu_files = os.listdir(iu_dir)
    rel_files = os.listdir(rel_dir)
    for iu in iu_files:
        keywords_text = ""
        if (iu in rel_files):
            continue
        pre_app, this_app, index, time_stamp = iu[:-4].split('_')
        for app in keywords_all:
            if (app != this_app):
                keywords_text += ','.join(keywords_all[app]) + ','
        if (pre_app == cur_app):
            iu_path = os.path.join(iu_directory, iu)
            rel_path = os.path.join(rel_directory, iu)
            with open(iu_path, 'r', encoding='utf-8') as f:
                question = "根据下面这段手机应用界面的文字描述，判断应用所显示的内容是否与关键词列表中的某个关键词有联系。\n若是，回答与列表中的哪一个关键词有关，只输出一个关键词，不要输出任何其他内容；若否，仅回答0，不要输出任何其他内容。\n\n文字描述：\n" + f.read().replace('\n\n', '\n') + "\n\n关键词列表：\n" + keywords_text
                while True:
                    try:
                        response = client.chat.completions.create(
                            model = "glm-4",
                            messages = [{
                                "role": "user",
                                "content": question
                            }],
                            temperature = 0.3,
                            max_tokens = 32,
                        )
                        break
                    except Exception as e:
                        print(e)
                        input("Enter to retry: ")
                with open(rel_path, 'w', encoding='utf-8') as f:
                    f.write(response.choices[0].message.content)


def process_keywords(keywords_path = keywords_path):
    keywords_all = {}
    keywords_data = openpyxl.load_workbook(keywords_path)['Sheet1']
    for row in keywords_data.iter_rows(max_row = keywords_data.max_row, max_col = keywords_data.max_column):
        keywords = []
        cur_app = row[0].value
        for cell in row[1:]:
            if (cell.value != None):
                keywords.append(cell.value)
        keywords_all[cur_app] = keywords
        correlation_match(keywords_all, cur_app)


if __name__ == '__main__':
    process_keywords()
    print(f'Total: {iu_count} keywords found in image understanding.')
