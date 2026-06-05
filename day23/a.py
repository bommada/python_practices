def func():
    print('func started..')
    for i in range(5):
        print('Iteration No:',i,'Started')
        if i==3:
            break
        print('Iteration No:',i,'Ended')
        print()
    print('func ended..')
    

func()