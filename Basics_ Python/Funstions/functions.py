




def make_album(artist_name, album_title, no_of_songs=None):
   Info = {'Name':artist_name, 'Title':album_title}
   if no_of_songs :
       Info['no_of_songs'] = no_of_songs
       return Info
album1 = make_album('Emiway', 'Giraftaar', no_of_songs=6)
album2 = make_album('YOYO', 'kalakar', no_of_songs=12)
print(album1)
print(album2)

def get_user_album():
   """
   Gets user input for artist and album title, and calls make_album().

   Returns:
       dict: A dictionary containing user-provided artist and album information.
   """
   artist = input("Enter the artist's name: ")
   album_title = input("Enter the album title: ")
   num_songs_str = input("Enter the number of songs (optional, press Enter to skip): ")

   if num_songs_str:
       num_songs = int(num_songs_str)
       return make_album(artist, album_title, num_songs)
   else:
       return make_album(artist, album_title)

# Main loop
while True:
   user_album = get_user_album()
   print(user_album)

   quit_input = input("Enter 'q' to quit, or any other key to continue: ")
   if quit_input.lower() == 'q':
       break


def Total_expenses(expense) :
    total = 0
    for i in expense:
        total += i
    return total
hadi_expense = [123, 3532, 443, 7754]
hadi_toatl = Total_expenses(hadi_expense)
 
aati_expense = [234, 4355, 7843, 1322]
aati_total = Total_expenses(aati_expense)
print(hadi_toatl)
print(aati_total)

# CylinderVolume = 22/7*r*r*h

def Cylinder_volume(radius=None, height=None):
    Formula = 3.14 * radius * radius * height
    return Formula
output = Cylinder_volume(10, 5)
print(output)


def Area_Trianle(base, height):
    area = (1/2) * base * height
    return area
Cal = Area_Trianle(2, 10)
print(Cal)

def Calculated_Area(dimension1, dimension2, shape_type =None):
    if shape_type == 'triangle':
        Area = (1/2) * dimension1 * dimension2
    elif shape_type == 'rectangle':
        Area = dimension1 * dimension2
    else :
        print("Error parameter not given")
        Area = None
    return Area
trinangle_area = Calculated_Area(dimension1=2, dimension2=5, shape_type='triangle')
rectangle_area = Calculated_Area(dimension1=3, dimension2=4, shape_type='rectangle')
print(f"Triangle area:-{trinangle_area}")
print(f"Triangle area:-{rectangle_area}")        


def print_pattern(n=None):
    for i in range(n):
        s = ''
        for j in range(i+1):
            s = s + '*'
        print(s)
print_pattern(5)
print_pattern(9)

def pattern(a=None):
    a = input("Enter the number:-")
    a = int(a)
    for i in range(a):
        x = ''
        for j in range(i+1):
            x += "#"
        print(x)
pattern()              







import math
def circle_cal(radius=None) :
   
    Area = math.pi * radius * radius
    Circumference = 2 * math.pi * radius
    Diameter = 2 * radius
    return Area, Circumference, Diameter

if __name__ == '__main__' :
    r = input("Enter the value :-")
    r = float(r)
    Area,c,d = circle_cal(r)
    print(f"Area:-{Area}, circumference:-{c}, diameter:-{d}")


def enter_masjid(Name: str, Age: int, religion_Id: bool ) -> None :
    if Name.upper() == 'SRK' :
        print('Get out SRK, You don\'t enter in masjid. Because you doing sherk')
        return
    
    if Age >= 7 and religion_Id:
        print('You enter in masjid in anytime!')
    else :
        print('You not enter in masjid while prayer(namaz)')

def main() -> None:
    enter_masjid('SRK', 59, religion_Id=True)
    enter_masjid('Sameer', 20, religion_Id=True)
    enter_masjid('Rohan', 20, religion_Id=False)
    enter_masjid('Sadiq', 21, religion_Id=True)
if __name__ == '__main__' :
    main()    


    
    
    































