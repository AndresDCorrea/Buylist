import listsaver




def add_list():

    if len(buy_list) == 0:                              #check que la lista este vacia
        question = input('Que desea agregar a la lista?: ')
        question = question.capitalize()
        buy_list.append(question)
        add_list()

    else:                                               #si la lista  ya tiene productos ejecuta el codigo
        question = input('Desea agregar algo mas a la lista?: \n'
                         'Ingrese [lista] para ver los articulos disponibles ')
        question = question.capitalize()
        if question == 'No':                            #check si el usuario desea salir
            print(f'Tu lista final es:\n'
                  f'{'\n'.join(buy_list)}')
        elif question in buy_list:                      #Check que el producto no haya sido agregado anteriormente
            print('Este elemento ya se encuentra en la lista')
            add_list()
        else:
            buy_list.append(question)                   #Agrega el articulo a la lista
            print(f'Tu lista actual es {buy_list}')
            add_list()


        listsaver.saver(buy_list)                  #Guarda la lista en un archivo aparte




buy_list = []


add_list()


