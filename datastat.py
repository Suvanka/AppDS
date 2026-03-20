import openpyxl

rf = openpyxl.load_workbook('result_process.xlsx')['Sheet1']

def keywords_stat():
    key_stat = {}
    for i in range(2, rf.max_row + 1):
        app = rf.cell(row = i, column = 1).value
        key = app + ',' + rf.cell(row = i, column = 4).value
        weight = rf.cell(row = i, column = 11).value
        if key in key_stat:
            key_stat[key] += weight
        else:
            key_stat[key] = weight
    for key in key_stat:
        print(f'{key}:{key_stat[key]}')
        

def share_stat():
    share_stat = {}
    for i in range(2, rf.max_row + 1):
        app = rf.cell(row = i, column = 1).value
        weight = rf.cell(row = i, column = 11).value
        if app in share_stat:
            share_stat[app] += weight
        else:
            share_stat[app] = weight
    for app in share_stat:
        print(f'{app}:{share_stat[app]}')
        

def receive_stat():
    receive_stat = {}
    for i in range(2, rf.max_row + 1):
        app = rf.cell(row = i, column = 2).value
        weight = rf.cell(row = i, column = 11).value
        if app in receive_stat:
            receive_stat[app] += weight
        else:
            receive_stat[app] = weight
    for app in receive_stat:
        print(f'{app}:{receive_stat[app]}')
        

def oneway_relation_stat():
    relation_stat = {}
    for i in range(2, rf.max_row + 1):
        source = rf.cell(row = i, column = 1).value
        target = rf.cell(row = i, column = 2).value
        relation = source + ' → ' + target
        weight = rf.cell(row = i, column = 11).value
        if relation in relation_stat:
            relation_stat[relation] += weight
        else:
            relation_stat[relation] = weight
    for relation in relation_stat:
        print(f'{relation}:{relation_stat[relation]}')
        
def twoway_relation_stat():
    relation_stat = {}
    for i in range(2, rf.max_row + 1):
        source = rf.cell(row = i, column = 1).value
        target = rf.cell(row = i, column = 2).value
        relation = source + ' ↔ ' + target
        relation_reverse = target + ' ↔ ' + source
        weight = rf.cell(row = i, column = 11).value
        if relation in relation_stat:
            relation_stat[relation] += weight
        elif relation_reverse in relation_stat:
            relation_stat[relation_reverse] += weight
        else:
            relation_stat[relation] = weight
    for relation in relation_stat:
        print(f'{relation}:{relation_stat[relation]}')

if __name__ == '__main__':
    # keywords_stat()
    # share_stat()
    # receive_stat()
    # oneway_relation_stat()
    twoway_relation_stat()
    