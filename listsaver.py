def saver(buy_list):
    file_name = input('Cual sera el nombre del archivo?: ').capitalize()
    with open(file_name + '.txt', 'w' ) as my_file:
        my_file.write(f'Tu lista final es:\n'
                    f'{'\n'.join(buy_list)}')
        return
