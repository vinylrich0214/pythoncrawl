import requests
from bs4 import BeautifulSoup
import openpyxl

url = 'https://news.naver.com/section/105'
data = requests.get(url)
soup =BeautifulSoup(data.text,'html.parser')
contents = ''
blist = soup.select('div.sa_item_inner')
for val in blist:
    title = val.select_one('a.sa_text_title').text.strip()
    print(title)
    # summary
    # press
    # date