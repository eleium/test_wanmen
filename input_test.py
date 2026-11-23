def guest(persons):
  
    if int(persons)>8:
        print('sorry,there is no table')
    else:
        print('no.3 tabale is empty.')

if __name__=='__main__':
    
    persons=input('请输入有几个客人:  ')
    guest(persons)
