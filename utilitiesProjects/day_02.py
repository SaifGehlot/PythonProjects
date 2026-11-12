# User Information
name = input("Enter your name? - ").strip()
profession = input("What is your profession? - ").strip()
passion = input("Enter your passion in one line? - ").strip()
goal = input("Enter your future goal which you want to achieve? - ").strip()
emoji = input("Enter your favourite emoji? - ").strip()

print("\nStylish Bio Generator")
print("1. Aesthetic Style Layout")
print("2. Bold Style Layout")
print("3. Professional Style Layout")
print()

try:
  choice = int(input("Choose Your Style: "))

  match choice:
    case 1:
      print(f"✧ {name} ✧ \n─────────────── \n{emoji} Passion -> {passion} \n♡ {profession} by choice \n☾ Dreaming • Creating • Growing \n─────────────── \n✦ Goal: {goal}")
    case 2:
      print(f"𓆩 {name} 𓆪 \n👑 {profession} | {passion} \n━━━━━━━━━━━━━━━━━━━━━━━━━ \n{emoji} Built different, driven by purpose \n⚡ No limits • No excuses \n🎯 Mission: {goal} \n━━━━━━━━━━━━━━━━━━━━━━━━━ \n♛ Making my own legacy.")
    case 3:
      print(f"✦ {name} | {profession} \n─────────────── \n{emoji} Passionate about {passion} \n▸ Learning something new every day \n▸ Turning ideas into reality \n─────────────── \n🚀 Working towards: {goal} \n| Dream. Build. Achieve. |")
except ValueError:
  print("Enter a valid number")