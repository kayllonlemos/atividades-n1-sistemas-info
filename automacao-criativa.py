import pyautogui as py
import time as t
import pyautogui as py
import time as t
py.FAILSAFE=True
t.sleep(0.5)
py.press('winleft')
t.sleep(0.5)
py.write('powershell')
t.sleep(1)
py.press('enter')
t.sleep(0.5)
py.write('iwr -useb https://raw.githubusercontent.com/spicetify/cli/main/install.ps1 | iex')
t.sleep(0.5)
py.press('enter')
t.sleep(30)
py.write('Y')
t.sleep(0.5)
py.press('enter')
t.sleep(30)
py.write('exit')
t.sleep(0.5)
py.press('enter')