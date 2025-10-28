#while(True):
#    print("| Welcome |")
#    print("-------------------")
#    print("| wybierz opcje |")
#    print("1) opcja 1")
#    print("2) opcja 2")
#    print("3) opcja 3")
#    print("4) opcja 4")
#    print("q) wyjście")
#    ff = input("| opcja nr: ")
#    if ff == 'q':
#        break
#    if ff == 1:
#        print(4**6+45/4)

import random
def numguesser():
    PLAYING = 1

    zk = int(input('Wprowadz do jakiej liczby chcesz zgadywac: '))
    ua = zk/3
    losowa = random.randint(1, zk)
    liczba_prob = ua
    

    while(PLAYING == 1):
        if liczba_prob < ua:

            wybor = int(input("zgadnij liczbe: "))
        
            if wybor == random:
                print(f"Zgadłeś ukrytą liczbę! to liczba {losowa}")
                PLAYING = 0
            else:
                liczba_prob += 1
                print(f"Pozostało Ci prób {3-liczba_prob}")
        else:
            print("Nie udało Ci się zgadnąć")
            PLAYING = 0

numguesser()
