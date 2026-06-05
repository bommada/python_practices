
def func():
    print('func started..')
    i=0
    while i<5:
        print('Iteration No:',i,'Started')
        if i==3:
            i+=1
            continue
        if i==4:
            break
        print('Iteration No:',i,'Ended')
        print()
        i+=1
    print('func ended..')

func()