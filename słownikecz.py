meme_dict = {
            "CRINGE": "Coś wyjątkowo dziwnego lub zawstydzającego",
            "LOL": "Częsta reakcja na coś zabawnego",
            }

word = input("Wpisz słowo, którego nie rozumiesz: ").upper()


if word in meme_dict.keys():
    print('to słowo oznacza:')
    print(meme_dict[word])
else:
    print('Nie ma takiego słowa, mozesz je dodać')
    for i in range(5):
        head= input('wpisz jakie słowo dodajesz')
        body = input('wpisz jego znaczenie:')
        meme_dict[head]=body
        print('dodano nowe slowo do słownika!')
        print(head, ':', body)
    
    
