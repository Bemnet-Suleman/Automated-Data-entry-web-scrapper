import requests
from selenium import webdriver
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.support.ui import WebDriverWait
import pyautogui
import bs4
import ast
import re
import sys
from time import sleep
url="https://www.nba.com/games?date=2025-03-01"
def do_the_work(url:str) -> None:
    response=requests.get(url)
    page=response.content
    scrapper=bs4.BeautifulSoup(page,"html.parser")
    links=[]
    for i in scrapper.find_all("a"):
        if (i.get("href").startswith("/game")) and ("box" in i.get("href")):
            links.append(i.get("href"))
    for link in links:
        print(link)
    teamA=[]
    teamB=[]
    date=[]
    match=[f"{url[-10:]}"]
    for link in links:
        teamA.append(re.findall("game/(.*?)-",link))
        teamB.append(re.findall("vs-(.*?)-",link))
    for Aname in teamA:
            match.append(Aname[0]+"-"+teamB[teamA.index(Aname)][0])
    print(match)
    with open(r"C:\Users\Bemnet\Documents\Nba.txt","a") as file:
        for i in match:
            file.write(i+"\n")
# for i in range(1,31):
#      if i in range(1,10):
#         do_the_work(f"{url[0:-2]}0{i}")
#      else:
#         do_the_work(f"{url[0:-2]}{i}")
# options = EdgeOptions()
# prefs={"profile.managed_default_content_settings.images":2}
# options.add_argument("user-agent=me")
# # options.add_argument("--headless=new")
# options.add_experimental_option('excludeSwitches', ['enable-logging'])
# # options.add_experimental_option('prefs',prefs)
# driver = webdriver.Edge(options=options)

# # WebDriverWait(driver, 10).until(
# #     lambda d: d.execute_script('return document.readyState') == 'complete'
# # )
# #     import os
# #     os.system("taskkill /im msedge.exe /f /t")
# #     wait=WebDriverWait(driver,20)
# #     element=wait.until(lambda d: len(d.find_elements(By.CLASS_NAME,'MaxWidthContainer_mwc__ID5AG')) >=1)
# def do_the_score(url:str) -> dict:
#     response=requests.get(url)
#     page=response.content
#     scrapper=bs4.BeautifulSoup(page,"html.parser")
#     links=[]
#     for i in scrapper.find_all("a"):
#         if (i.get("href").startswith("/game")) and ("box" in i.get("href")):
#             links.append(i.get("href"))
#     for link in links:
#         data=[]
#         Ot=re.findall("game/(.*?)-vs",link)[0]
#         Ht=re.findall("vs-(.*?)-",link)[0]
#         if "nop" in Ot:
#             Ot="noh"
#         if "nop" in Ht:
#             Ht="noh"
#         score={"date":f"{url[-10:]}",Ht:{"offense":0,"defense":0},Ot:{"offense":0,"defense":0}}
#         for quarter in range(1,5):
#             reboundlinks=[]
#             if quarter==1:
#                 slink=re.sub("#play-by-play","",url[:-22]+re.sub("box-score","play-by-play",link))
#             else:
#                 slink=re.sub("#play-by-play","",url[:-22]+re.sub("box-score","play-by-play",link))+f"?period=Q{quarter}"
#             while len(reboundlinks)==0:
#                 driver.get(slink)
#                 # sleep(2)
#                 # page_source=requests.get(slink).content
#                 rscraper=bs4.BeautifulSoup(driver.page_source,"html.parser")
#                 for i in rscraper.find_all("div"):
#                         if 'MaxWidthContainer_mwc__ID5AG' in str(i.get("class")):
#
#                                 reboundlinks.append(i)
#             events=reboundlinks[1].select("article")
#             for event in events:
#                 if "Rebound"  in event.select("span")[-1].string:
#                     time=event.select("p")[0].select("span")[0].string
#                     rebound=event.select("span")[-1].string
#                     if event.select("p")[0].get("data-is-home-team")=="true":
#                         team=True
#                     else:
#                         team=False
#                     if events[events.index(event)-1].select("p")[0].get("data-is-home-team")=="true":
#                         team_before=True
#                     else:
#                         team_before=False
#                     try:
#                         data.append({"team":team,"time":time,"rebound":rebound,"event_before":{"team":team_before,"time":events[events.index(event)-1].select("p")[0].select("span")[0].string,"event":events[events.index(event)-1].select("span")[-1].string.lower()},"event_after":{"team":team,"time":events[events.index(event)+1].select("p")[0].select("span")[0].string,"event":events[events.index(event)+1].select("span")[-1].string.lower()}})
#                     except IndexError:
#                         data.append({"team":team,"time":time,"rebound":rebound,"event_before":{"team":team_before,"time":events[events.index(event)-1].select("p")[0].select("span")[0].string,"event":events[events.index(event)-1].select("span")[-1].string.lower()},"event_after":False})
#         for info in data:
#             if info["event_after"]!=False:
#                 if info["team"]:
#                     if ("technical" not in info["event_before"]["event"]) and ("1 of 2" not in info["event_before"]["event"]) and ("1 of 3" not in info["event_before"]["event"]) and ("2 of 3" not in info["event_before"]["event"]):
#                         if (info["event_before"]["team"]) and ("miss" in info["event_before"]["event"]) and ("flagrant" not in info["event_before"]["event"]):
#                             score[Ht]["offense"]+=1
#                         elif (not info["event_before"]["team"]) and ("miss" in info["event_before"]["event"]) and ("flagrant" not in info["event_before"]["event"]):
#                             score[Ht]["defense"]+=1
#                         elif (not info["event_before"]["team"]) and ("block" in info["event_before"]["event"]) and ("flagrant" not in info["event_before"]["event"]):
#                             score[Ht]["offense"]+=1
#                         elif (info["event_before"]["team"]) and ("block" in info["event_before"]["event"]) and ("flagrant" not in info["event_before"]["event"]):
#                             score[Ht]["defense"]+=1
#                     if "flagrant" in info["event_before"]["event"]:
#                         if info["event_before"]["team"]:
#                             continue
#                         else:
#                             score[Ht]["defense"]+=1
#                 if not info["team"]:
#                     if ("technical" not in info["event_before"]["event"]) and ("1 of 2" not in info["event_before"]["event"]) and ("1 of 3" not in info["event_before"]["event"]) and ("2 of 3" not in info["event_before"]["event"]):
#                         if (not info["event_before"]["team"]) and ("miss" in info["event_before"]["event"]) and ("flagrant" not in info["event_before"]["event"]):
#                             score[Ot]["offense"]+=1
#                         elif (info["event_before"]["team"])and ("miss" in info["event_before"]["event"]) and ("flagrant" not in info["event_before"]["event"]):
#                             score[Ot]["defense"]+=1
#                         elif (info["event_before"]["team"])and ("block" in info["event_before"]["event"]) and ("flagrant" not in info["event_before"]["event"]):
#                             score[Ot]["offense"]+=1
#                         elif (not info["event_before"]["team"])and ("block" in info["event_before"]["event"]) and ("flagrant" not in info["event_before"]["event"]):
#                             score[Ot]["defense"]+=1
#                     if "flagrant" in info["event_before"]["event"]:
#                         if not info["event_before"]["team"]:
#                             continue
#                         else:
#                             score[Ot]["defense"]+=1
#         print(score)
#         with open(r"C:\Users\Bemnet\Documents\NbaScore25_3.txt","a") as file:
#             file.write(str(score)+"\n")
# for i in range(1,32):
#     if i in range(1,10):
#         do_the_score(f"{url[0:-2]}0{i}")
#     else:
#         do_the_score(f"{url[0:-2]}{i}")
def organize(fname:str) -> str:
        task=str(input("[Task?] :"))
        date=None
        count=0
        with open(fname,"r") as scoresf:
            with open(r"C:\Users\Bemnet\Documents\NBA_DATA.txt","a") as dataf:
                thelist=scoresf.readlines()
                for line in thelist:
                    if line.startswith("{")==False:
                        continue
                    else:
                            score=list(ast.literal_eval(line).items())
                            data=f"{score[0][1]}     offensive      defensive\n        {score[2][0]}       {score[2][1]["offense"]}              {score[2][1]["defense"]}\n        {score[1][0]}       {score[1][1]["offense"]}              {score[1][1]["defense"]}"
                            if "nop" in data:
                                data=data.replace("nop","noh")
                            if task=="o":
                                dataf.write(data+"\n")
                                print("ORGANIZED!")
                            if task=="c":
                                count+=1
                            elif task=="e":
                                if thelist.index(line)==0:
                                    pyautogui.moveTo(1150,10)
                                    pyautogui.click()
                                    pyautogui.moveTo(1000,10)
                                    pyautogui.doubleClick()
                                    sleep(3)
                                    pyautogui.write("mount c C:\\")
                                    sleep(2)
                                    pyautogui.press("enter")
                                    pyautogui.write("C:\\")
                                    sleep(1)
                                    pyautogui.press("enter")
                                    pyautogui.write("S")
                                    pyautogui.press("enter")
                                    sleep(5)
                                    pyautogui.press("enter")
                                    pyautogui.press("f9")
                                    pyautogui.press("right")
                                    pyautogui.press("enter")
                                    pyautogui.press("right")
                                    pyautogui.press("enter")
                                    pyautogui.press("enter")
                                    sleep(2)
                                    # pyautogui.press("end")
                                    # pyautogui.press("pageup")
                                    # pyautogui.press("down")
                                if date==score[0][1] or date==None:
                                    pyautogui.write(str(score[2][1]["offense"]))
                                    pyautogui.press("right")
                                    pyautogui.write(str(score[2][1]["defense"]))
                                    pyautogui.press("left")
                                    pyautogui.press("down")
                                    pyautogui.write(str(score[1][1]["offense"]))
                                    pyautogui.press("right")
                                    pyautogui.write(str(score[1][1]["defense"]))
                                    pyautogui.press("left")
                                    pyautogui.press("down")
                                    sleep(0.5)
                                else:
                                    pyautogui.press("down")
                                    pyautogui.write(str(score[2][1]["offense"]))
                                    pyautogui.press("right")
                                    pyautogui.write(str(score[2][1]["defense"]))
                                    pyautogui.press("left")
                                    pyautogui.press("down")
                                    pyautogui.write(str(score[1][1]["offense"]))
                                    pyautogui.press("right")
                                    pyautogui.write(str(score[1][1]["defense"]))
                                    pyautogui.press("left")
                                    pyautogui.press("down")
                                date=score[0][1]
                            elif task=="n":
                                 cg=score[0][1][2:].replace("-",",")
                                 if thelist.index(line)==0:
                                    pyautogui.moveTo(1150,10)
                                    pyautogui.click()
                                    pyautogui.moveTo(1000,10)
                                    pyautogui.doubleClick()
                                    sleep(3)
                                    pyautogui.write("mount c C:\\")
                                    sleep(2)
                                    pyautogui.press("enter")
                                    pyautogui.write("C:\\")
                                    sleep(1)
                                    pyautogui.press("enter")
                                    pyautogui.write("S")
                                    pyautogui.press("enter")
                                    sleep(5)
                                    pyautogui.press("enter")
                                    pyautogui.press("f9")
                                    pyautogui.press("right")
                                    pyautogui.press("enter")
                                    pyautogui.press("right")
                                    pyautogui.press("enter")
                                    pyautogui.press("enter")
                                    sleep(2)
                                    pyautogui.write(cg)
                                    pyautogui.write(")")
                                    for i in range(10):
                                        pyautogui.press("left")
                                    pyautogui.write("@date(")
                                    pyautogui.press("enter")
                                    pyautogui.press("f10")
                                    for i in range(6):
                                        pyautogui.press("right")
                                    pyautogui.press("enter")
                                    for i in range(5):
                                        pyautogui.press("right")
                                    pyautogui.press("enter")
                                    pyautogui.press("enter")
                                    pyautogui.press("enter")
                                    pyautogui.press("down")
                                 if date==score[0][1] or date==None:
                                    pyautogui.write(score[2][0].replace("nop","noh").upper() if "nop" in score[2][0] else score[2][0].upper())
                                    pyautogui.press("down")
                                    pyautogui.write(score[1][0].replace("nop","noh").upper() if "nop" in score[1][0] else score[1][0].upper())
                                    pyautogui.press("down")
                                 else:
                                    pyautogui.write(cg)
                                    pyautogui.write(")")
                                    for i in range(10):
                                        pyautogui.press("left")
                                    pyautogui.write("@date(")
                                    pyautogui.press("enter")
                                    pyautogui.press("f10")
                                    for i in range(6):
                                        pyautogui.press("right")
                                    pyautogui.press("enter")
                                    for i in range(5):
                                        pyautogui.press("right")
                                    pyautogui.press("enter")
                                    pyautogui.press("enter")
                                    pyautogui.press("enter")
                                    pyautogui.press("down")
                                    pyautogui.write(score[2][0].replace("nop","noh").upper() if "nop" in score[2][0] else score[2][0].upper())
                                    pyautogui.press("down")
                                    pyautogui.write(score[1][0].replace("nop","noh").upper() if "nop" in score[1][0] else score[1][0].upper())
                                    pyautogui.press("down")
                                 date=score[0][1]
                            else:
                                 print(data)
        if task=="c":
            print(f"[Total Games Count] : {count}")
            print(f"Estimated net profit : {count//7}")
            print(f"Best case scenario : {(count*2)//7}")
            print(f"Net profit minus margin error : {(count//7)-((float(input("%margin error : ")))*(count//7))}")
organize(r"C:\Users\Bemnet\Documents\NbaScore25_6.txt")
