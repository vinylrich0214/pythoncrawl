import requests
from bs4 import BeautifulSoup#크롤링 본체
import openpyxl # 우리의 가공된 정보를 엑셀로 정리

wb =openpyxl.Workbook() # 큰 틀 잡아주기

sheet= wb.active
sheet.append(["순위","곡 제목","아티스트","앨범"])
header = {'User-Agent':'Mozilla/5.0 (Window NT 10.0); Win64;x64 AppleWebKit/537.36'}
url ="https://www.melon.com/chart/index.htm"
data = requests.get(url,headers=header)
soup = BeautifulSoup(data.text,'html.parser')
slist1 = soup.select("tr.lst50")#list
slist2 = soup.select("tr.lst100")
slist1.extend(slist2)
for data in slist1:
    rank= data.select_one("span.rank").text.strip()
    title =data.select_one("div.ellipsis.rank01").text.strip()
    artist = data.select_one("div.ellipsis.rank02 > a").text.strip()
    album = data.select_one("div.ellipsis.rank03").text.strip()
    sheet.append([rank,title,artist,album])

wb.save("MelonTop100Chart.xlsx")