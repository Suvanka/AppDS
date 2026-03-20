import time
import datetime
import openpyxl
from config import *
from appium import webdriver
from selenium.webdriver.common.by import By

class inject_app:
    def __init__(self, cur_app):
        self.app_name = cur_app
        self.ele = elements[cur_app]
        self.caps = caps
        self.caps['appPackage'] = self.ele['package']
        self.caps['appActivity'] = self.ele['activity']
        self.keywords = []
        self.keyword = ''
        self.driver = webdriver.Remote('http://localhost:4723/wd/hub', self.caps)
        print(f'[{self.app_name}] Start injection')


    def main_process(self):
        keywords_data = openpyxl.load_workbook(keywords_path)['Sheet1']
        for row in keywords_data.iter_rows(max_row = keywords_data.max_row, max_col = keywords_data.max_column):
            if (row[0].value == self.app_name):
                for cell in row[1:]:
                    if (cell.value != None):
                        self.keywords.append(cell.value)
                break
        time.sleep(5)
        for key in self.keywords:
            self.keyword = key
            self.search()
            self.find_post()
            time.sleep(1)
            self.driver.keyevent('4')
            time.sleep(1)
            self.driver.keyevent('4')
        time.sleep(1)
        print(f'[{self.app_name}] Quit')
        self.driver.quit()
        del self
        return True


    def find_ele(self, target, max_attempt = 10):
        attempt = 0
        while (attempt < max_attempt):
            try:
                if (target[0] == '/' or target[0] == '('):
                    ele = self.driver.find_element(By.XPATH, target)
                elif (target != ''):
                    ele = self.driver.find_element(By.ID, target)
                else:
                    ele = None
                break
            except:
                attempt += 1
                time.sleep(1)
        if (attempt == max_attempt):
            print(f'[{self.app_name}] Element not found')
            return None
        else:
            return ele
    
    
    def switch(self):
        switch = self.find_ele(self.ele['switch'])
        if (switch == None):
            self.handle_error('switch')
        else:
            switch.click()
    
    
    def search_button(self):
        search_button = self.find_ele(self.ele['search_button'], 15)
        if (search_button == None):
            self.handle_error('search_button')
        else:
            search_button.click()
    
    
    def search_input(self):
        search_input = self.find_ele(self.ele['search_input'])
        attempt = 0
        while (search_input == None and attempt < 3):
            self.driver.keyevent('4')
            self.driver.keyevent('4')
            self.search_button()
            search_input = self.find_ele(self.ele['search_input'])
            attempt += 1
        if (search_input == None):
            self.handle_error('search_input')
        else:
            search_input.click()
            search_input.send_keys(self.keyword)
            print(f'[{self.app_name}] Search {self.keyword}')
    
    
    def search_confirm(self):
        if (self.ele['search_confirm'] == ''):
            self.driver.keyevent('66')
        elif (self.ele['search_confirm'] == 'sogou'):
            time.sleep(1)
            self.driver.execute_script("mobile:performEditorAction", {"action": "search"})
        else:
            search_confirm = self.find_ele(self.ele['search_confirm'])
            if (search_confirm == None):
                self.handle_error('search_confirm')
            else:
                search_confirm.click()
    
     
    def filter(self):
        filter = self.find_ele(self.ele['filter'], 3)
        if (filter == None):
            self.handle_error('filter')
        else:
            filter.click()
        if ('filter2' in self.ele):
            filter2 = self.find_ele(self.ele['filter2'], 3)
            if (filter2 == None):
                self.handle_error('filter')
            else:
                filter2.click()
    
    
    def search(self):
        if ('switch' in self.ele):
            self.switch()
        self.search_button()
        self.search_input()
        self.search_confirm()
        if ('filter' in self.ele):
            self.filter()
        time.sleep(3)
        self.save_image('list')


    def like_mark_repost(self):
        if ('like' in self.ele):
            like = self.find_ele(self.ele['like'], 2)
            if (like != None):
                like.click()
                print(f'[{self.app_name}] Post liked')
        if ('mark' in self.ele):
            mark = self.find_ele(self.ele['mark'], 2)
            if (mark != None):
                mark.click()
                print(f'[{self.app_name}] Post marked')
        if ('repost' in self.ele):
            repost = self.find_ele(self.ele['repost'], 2)
            if (repost != None):
                repost.click()
                print(f'[{self.app_name}] Post reposted')


    def save_image(self, type):
        time_stamp = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
        self.driver.save_screenshot(f'inject_screenshot/{self.app_name}_{type}_{time_stamp}.png')

    def find_post(self):
        num = 0
        while (num < len(self.ele['post'])):
            postele = self.find_ele(self.ele['post'][num], 3)
            if (postele == None):
                action = input(f'[{self.app_name}] Post {num + 1} not found, enter to continue, or type "r" to retry: ')
                if (action == 'r'):
                    continue
            else:
                postele.click()
            print(f'[{self.app_name}] Post {num + 1} opened')
            time.sleep(1)
            self.save_image('post')
            self.like_mark_repost()
            time.sleep(1)
            self.driver.keyevent('4')
            num += 1
    
    
    def handle_error(self, cur_step):
        action = input(f'[{self.app_name}] {cur_step} not found, enter to continue, or type "c" to close the window, or type "r" to retry: ')
        if (action == ''):
            return
        elif (action == 'c'):
            if (self.attempt_close()):
                return
            else:
                self.handle_error(cur_step)
        elif (action == 'r'):
            getattr(self, cur_step)()
        else:
            self.handle_error(cur_step)
    
    
    def attempt_close(self):
        close_keys = ['关', '不', '否', '取消', '再说', '稍', '拒', '忽', '返回', '退', 'close', 'no', 'cancel', 'back', 'deny', 'exit', 'quit', 'ignore', 'disagree']
        for key in close_keys:
            try:
                ele = self.driver.find_element(By.XPATH, f"//*[contains(@text, '{key}') or contains(@content-desc, '{key}') or contains(@resource-id, '{key}')]")
                break
            except:
                continue
        if (ele != None):
            ele.click()
            print(f'[{self.app_name}] window closed')
            return True
        else:    
            print(f'[{self.app_name}] window close failed')
            return False
