def greet_user() :
   print("Hello my friend")
greet_user()

def user_greeting(username):
   print(f"Helo! {username}")
user_greeting("Hadi")

def display_messsage() :
   print("Whats you learn from this chapter:-")
display_messsage()

def favourite_book(title):
   print(f"One of my favorite book is:-{title}")
favourite_book("Quran")

def make_Tshirt(size) :
    print(f"The size of tshirt:-{size}")
make_Tshirt(39) # positional argument
make_Tshirt(size=39)    # keyward argument


def describe_city(city_name, country_name):
    print(f"{city_name} is in {country_name}")
describe_city("chandigarh", "india")
describe_city(city_name="moscow", country_name="russia")


def get_formatted_name(First_name, Last_name) :
    full_name = f"{First_name} {Last_name}"
    return full_name.title()
Khalifa = get_formatted_name("Umar ibn", "Khattab")
print(Khalifa)

def city_country(city_name, country_name):
    format_name = f"{city_name}, {country_name}"
    return format_name.title()
format = city_country("warsaw", "poland")
print(format)
