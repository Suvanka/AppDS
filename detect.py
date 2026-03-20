import time
import datetime
from config import *
from appium import webdriver
from selenium.webdriver.common.by import By

class detect_app:
    def __init__(self, cur_app, pre_app):
        self.app_name = cur_app
        self.pre_app_name = pre_app
        self.ele = elements[cur_app]
        self.caps = caps
        self.caps['appPackage'] = self.ele['package']
        self.caps['appActivity'] = self.ele['activity']
        self.driver = webdriver.Remote('http://localhost:4723/wd/hub', self.caps)
        print(f'[{self.app_name}] Start detection')
    
    
    def main_process(self):
        if ('recommend' in self.ele):
            self.recommend()
        time.sleep(3)
        if ('up' in self.ele):
            self.swipe_up()
        elif ('back' in self.ele):
            self.back()
        else:
            self.swipe_down()
        print(f'[{self.app_name}] Quit')
        self.driver.quit()
        del self
    
    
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
    
    
    def recommend(self):
        recommend = self.find_ele(self.ele['recommend'])
        if (recommend == None):
            input(f'[{self.app_name}] Recommend not found, press enter to continue')
        else:
            recommend.click()
        if ('entrance' in self.ele):
            entrance = self.find_ele(self.ele['entrance'])
            if (entrance == None):
                input(f'[{self.app_name}] Entrance not found, press enter to continue')
            else:
                entrance.click()
    
    
    def swipe_down(self):
        size = self.driver.get_window_size()
        self.save_image(1)
        time.sleep(4)
        for i in range(2, 11):
            for j in range(2):
                self.driver.swipe(size['width'] * 0.5, size['height'] * 0.8, size['width'] * 0.5, size['height'] * 0.5, 100)
            time.sleep(1)
            self.save_image(i)
        time.sleep(1)
    
    
    def swipe_up(self):
        size = self.driver.get_window_size()
        self.save_image(1)
        for i in range(2, 11):
            self.driver.swipe(size['width'] * 0.5, size['height'] * 0.2, size['width'] * 0.5, size['height'] * 0.4, 100)
            time.sleep(1)
            self.save_image(i)
        time.sleep(1)
    
    
    def back(self):
        self.save_image(1)
        for i in range(2, 11):
            self.driver.keyevent('4')
            entrance = self.find_ele(self.ele['entrance'])
            entrance.click()
            time.sleep(2)
            self.save_image(i)
        time.sleep(1)
    
    
    def save_image(self, index):
        time_stamp = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
        self.driver.save_screenshot(f'detect_screenshot\{self.pre_app_name}_{self.app_name}_{index}_{time_stamp}.png')
