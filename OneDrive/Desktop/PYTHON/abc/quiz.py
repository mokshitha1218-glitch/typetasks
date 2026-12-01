options_1 = ["a:cat", "b:dog", "c:rat"]
answer_1 = "a:cat"

options_2 = ["red", "yellow", "orange"]
answer_2 = "red"

while True:
    print("wt is moksha's fav pet:", options_1)
    player_1 = input("write ur answer:")

    print("wt is moksha's fav colour:", options_2)
    player_2 = input("type ur answer:")

    if player_1 == answer_1 and player_2 == answer_2:
        print("u r correct")
        break

    elif player_1 == answer_1:
        print("1 is correct and 2 is wrong")

    elif player_2 == answer_2:
        print("2 is correct and 1 is wrong")

    else:
        print("both r wrong")