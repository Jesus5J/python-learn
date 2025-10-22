from selenium import webdriver

"""
    Selenium 是用于 Web 自动化测试的工具
"""
chrome_options = webdriver.ChromeOptions()
# 无头显示（无界面）
chrome_options.add_argument('--headless')

# 禁用 GPU
chrome_options.add_argument('--disable-gpu')

browser = webdriver.Chrome(options=chrome_options)

browser.get('http://time.geekbang.org/')
# 打印网页的标题
print(browser.find_element_by_class_name('content'))
browser.quit()