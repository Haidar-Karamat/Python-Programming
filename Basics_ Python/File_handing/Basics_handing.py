# /#from pathlib import Path
import os
Path.cwd()#cwd:-stand for (curent working directory)means:-tell about path address of file/folder curently you working
#Path.home()
p = Path("c:\Python_programming\Logic_building_Code\File_handling.py")
print(f"Anchor is:-{p.anchor}")
print(f"Parent file is:-{p.parent}")
print(f"Name of main file is:-{p.name}")
print(f"Suffix is:-{p.suffix}")
print(f"Drive name is:-{p.drive}")
#
Size of folder(size in bytes)
print(os.path.getsize("c:\Python_programming\Logic_building_Code\File_handling.py"))
#
list of filename in string format
print(os.listdir("c:\Python_programming\Logic_building_Code\File_handling.py"))

#------------------------------MAIN CONCEPT-----------------------------------------

from pathlib import Path
p = Path('spam.txt')#Relative path
p.write_text('Hello haider')#Wrinting anything in file with {write_text} method
print(p.read_text())#Read anything in file with {read_text()} method
#
from pathlib import Path
try:
   path = Path("C:\\Python_programming\\Algorithm\\nyc_weather.csv")#Absolute path
   print(path.read_text())
except FileNotFoundError:
   print("File is not found,Please check path again!")
except Exception as e:
   print(f"An error occurred: {e}")

