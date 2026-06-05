
is_reg_done='no'
while True:
    roll = input('Please enter your roll no:')
    name = input('Please enter your name:')
    print('Name is:',name,'& Roll No is:',roll)
    is_reg_done = input('Is Registration completed? yes/no::')
    if is_reg_done=='yes':
        break