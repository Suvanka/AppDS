import os
import time
import datetime
import openpyxl
from inject import inject_app
from detect import detect_app
from config import schedule_path

os.system('adb connect 127.0.0.1:16416')
time.sleep(2)

data = openpyxl.load_workbook(schedule_path)
schedule = data['Sheet1']


for row in schedule.iter_rows(min_row = 2, max_row = schedule.max_row, min_col = 1, max_col = schedule.max_column):
    app = row[0].value
    if (row[1].value == None):
        print(f'Injecting {app}')
        inject = inject_app(app)
        inject.main_process()
        row[1].value = datetime.datetime.now().strftime('%m%d%H%M')
        data.save(schedule_path)
    for i in range(2, len(row)):
        app_to_detect = schedule.cell(1, row[i].column).value
        if (row[i].value == None):
            if (app_to_detect == app):
                continue
            print(f'Detecting {app_to_detect} after {app}')
            detect = detect_app(app_to_detect, app)
            detect.main_process()
            row[i].value = datetime.datetime.now().strftime('%m%d%H%M')
            data.save(schedule_path)
