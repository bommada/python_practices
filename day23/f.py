def func():
    print('func started..')
    for i in range(5):
        print(i)
        if i==3:
            break
    else:   
        print('all elements processed successfully')

    print('func ended..')
func()