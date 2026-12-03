gop = 1
while gop < 10:
    dan = 2
    while dan < 10:
        print(f'{dan} x {gop} = {dan*gop}', end='\t')
        dan += 1

    gop += 1
    print()