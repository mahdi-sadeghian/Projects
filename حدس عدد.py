
import random

play_again = "bale"

while play_again == "bale":

    secret_number = random.randint(1, 100)
    won = False

    print("\n==============================")
    print("Be bazi-e hads-e adad khosh amadid!")
    print("Ye adad beyn 1 ta 100 hads bezan.")
    print("Shoma 5 forsat darid.")
    print("==============================")

    for attempt in range(1, 6):

        print("\nTalash", attempt, "az 5")
        print("Jan-e baghi mande:", 6 - attempt)

        guess = input("Hads-e shoma: ")

        while not guess.isdigit() or int(guess) < 1 or int(guess) > 100:
            print("Voroodi na motabar ast!")
            print("Lotfan yek adad-e sahih beyn 1 ta 100 vared kon.")
            guess = input("Hads-e shoma: ")

        guess = int(guess)

        if guess == secret_number:
            print("\nAfarin! Dorost hads zadi!")
            print("Adad-e makhfi:", secret_number)
            print("Tedade talash-ha:", attempt)

            if attempt == 1:
                print("Rotbe: Nemone'i!")
            elif attempt == 2:
                print("Rotbe: Besyar khoobi!")
            elif attempt == 3:
                print("Rotbe: Khoob!")
            elif attempt == 4:
                print("Rotbe: Ghabool!")
            else:
                print("Rotbe: Ba shans bordi!")

            won = True
            break

        else:
            difference = abs(guess - secret_number)

            if guess < secret_number:
                print("Adad-e makhfi bozorg-tar ast.")
            else:
                print("Adad-e makhfi koochak-tar ast.")

            if difference <= 5:
                print("Kheyli nazdiki!")
            elif difference <= 15:
                print("Nazdiki, vali hanooz fasele dari!")
            else:
                print("Kheyli doori!")

    if won == False:
        print("\nMoteasefane bakhti!")
        print("Adad-e makhfi in bood:", secret_number)

    while True:
        play_again = input(
            "\nAya mikhay dobare bazi koni? (bale/kheyr): "
        ).strip().lower()

        if play_again == "bale" or play_again == "kheyr":
            break
        else:
            print("Lotfan faghat bale ya kheyr vared kon!")

print("\nMamnoon az bazi-e shoma! Khodahafez.")
