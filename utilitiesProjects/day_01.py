from datetime import datetime
import textwrap

name = input("Enter your name: ").strip()
gender = input("Enter your gender: ").strip()
age = input("Enter your age: ").strip()
hobby = input("Enter your hobby: ").strip()

self_script = f"\nHello!, my name is {name} age {age}, my gender in {gender}, and my hobby is {hobby} Which i perform with interest if you will say do it all the day i am on it definitly. \n"
current_date_time = datetime.now().strftime("%Y-%m-%d")

print(textwrap.dedent(self_script))
print(f"Logged on: {current_date_time}")