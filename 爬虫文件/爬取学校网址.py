from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import time

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
EDGE_DRIVER = r"C:\Users\陈瑜倩\Desktop\edge\msedgedriver.exe"

keywords = ["合肥滨湖职业技术学院", "安徽电气工程职业技术学院", "安徽冶金科技职业学院", "安徽城市管理职业学院", "安徽机电职业技术学院", "安徽工商职业学院", "安徽中澳科技职业学院", "阜阳科技职业学院", "亳州职业技术学院", "安徽国防科技职业学院", "安庆职业技术学院", "安徽艺术职业学院", "马鞍山师范高等专科学校", "安徽财贸职业学院", "安徽国际商务职业学院", "安徽公安职业学院", "安徽林业职业技术学院", "安徽审计职业学院", "安徽新闻出版职业技术学院", "安徽邮电职业技术学院", "安徽工业职业技术学院", "合肥财经职业学院", "安庆医药高等专科学校", "安徽涉外经济职业学院", "安徽绿海商务职业学院", "合肥共达职业技术学院", "蚌埠经济技术职业学院", "民办安徽旅游职业学院", "徽商职业学院", "马鞍山职业技术学院", "安徽现代信息工程职业学院", "安徽矿业职业技术学院", "合肥信息技术职业学院", "桐城师范高等专科学校", "黄山职业技术学院", "滁州城市职业学院", "安徽汽车职业技术学院", "皖西卫生职业学院", "合肥幼儿师范高等专科学校", "安徽扬子职业技术学院", "安徽黄梅戏艺术职业学院", "安徽粮食工程职业学院", "安徽卫生健康职业学院", "合肥科技职业学院", "皖北卫生职业学院", "阜阳幼儿师范高等专科学校", "黄山健康职业学院", "宿州航空职业学院", "厦门大学", "华侨大学", "福州大学", "福建工程学院", "福建农林大学", "集美大学", "福建医科大学", "福建中医药大学", "福建师范大学", "闽江学院", "武夷学院", "宁德师范学院"]
options = Options()
options.binary_location = EDGE_PATH
service = Service(EDGE_DRIVER)
driver = webdriver.Edge(service=service, options=options)
for keyword in keywords:
    try:
        url = f"https://www.baike.com/search?keyword={keyword}&activeTab=DOC_TAB"
        driver.get(url)
        time.sleep(5)
        links = driver.find_elements(By.XPATH, "//a[contains(@href, '/wikiid/')]")
        if links:
            href = links[0].get_attribute('href')
            if href:
                if not href.startswith('http'):
                    href = f'https://www.baike.com{href}'
                if '?source=search' not in href:
                    href += '?source=search'
                print(href)
            else:
                print("")
        else:
            print("")
    except:
        print("")
    time.sleep(2)
driver.quit()