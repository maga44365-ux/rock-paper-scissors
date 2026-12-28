import random
print("Привет!,играем до трех побед")
v=["бумага","ножницы","камень"]
def get_computer_choice(g):
    return random.choice(g)

def winner(a,b):
    if a=="камень" and b=="ножницы":
        return "player"
    elif a=="бумага" and b=="камень":
        return "player"
    elif a=="ножницы" and b=="бумага":
        return "player"
    elif a=="ножницы" and b=="камень":
        return  "comp"
    elif a=="бумага" and b=="ножницы":
        return "comp"
    elif a=="камень" and b=="бумага":
        return "comp"
    elif a==b:
        print("Ничья")
    else:
        print("Ошибка")
cballs=0
pballs=0
while cballs<3 and pballs<3:
    compchoice=get_computer_choice(v)
    m=input()
    playerchoice=m.lower()
    result=winner(playerchoice,compchoice)
    print("Комп выбрал",compchoice)
    if result=="player":
        pballs+=1
        print("Вы выиграли! Счет:",pballs,":",cballs)
    elif result=="comp":
        cballs+=1
        print("Вы проиграли! Счет:",pballs,":",cballs)
print("Игра окончена")