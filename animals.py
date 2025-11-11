follow = True

animals = ['Loro', 'Gato', 'Perro', 'perro', 'perro', 'perro']

while follow:
    print('')
    print('*** ZOO-LOGIC RIWI ***')
    print('1. Agregar Animal')
    print('2. Ver animales')
    print('3. Borrar animal por (ID)')
    print('4. Borrar animal por (Nombre)')
    print('5. Borrar Todos')
    print('6. Listar animal por (ID)')
    print('7. Salir del Sistema')
    
    try: 
        desicion = int(input('¿Qué desea hacer?: '))

        if(desicion == 1):
            print('Porfavor escriba el nombre de un nuevo animal')
            print('')
            new_animal = input('Ingrese un nuevo animal: ')
            animals.append(new_animal)
            print('****************************')
            print('*******************')
            print('')
            print(f'Nuevo animal agregado: {new_animal}')
            print('****************************')
            print('*******************')
            print('')
            continue
        elif(desicion == 2):
            print('****************************')
            print('*******************')
            print('')
            print(animals)
            print('')
            print('****************************')
            print('*******************')
            continue
        elif(desicion == 3):
            try:
                indexDelete = int(input('¿Cual es el ID del animal a eliminar?: '))
                if(animals != ""):
                    print('****************************')
                    print('*******************')
                    print(f'Animal Eliminado: {animals[indexDelete]}')
                    print('---------------------------------------------------')
                    animals.pop(indexDelete)
            except IndexError:
                print('---------------------------------------------------')
                print('Lo sentimos no tenemos un valor valido para eliminar.')
                print('Intente nuevamente!.')
                print('---------------------------------------------------')
            except ValueError:
                raise ValueError
        elif(desicion == 4):
            while True:
                try:
                    toDelete = input('¿Cual es el nombre animal a eliminar?: ').strip()
                    if(animals.count(toDelete) > 0):
                        while toDelete in animals:
                            print(f'Total de animales eliminados: {len(toDelete)}')
                            animals.remove(toDelete)
                        break
                    else:
                        print(f'Animal eliminado: {toDelete}')
                        animals.remove(toDelete)
                except ValueError:
                    print('---------------------------------------------------')
                    print('Lo sentimos no tenemos un valor valido para eliminar.')
                    print('Intente nuevamente!.')
                    print('---------------------------------------------------')
                    print('¿Desea continuar?:')
                    print('No: Para volver al menú')
                    print('Si: para diligenciar nuevamente')
                    print('---------------------------------------------------')
                    out = input('¿Si / No?: ').lower()
                    print('')
                    if(out == 'si'):
                        continue
                    else:
                        break 
        elif(desicion == 5):
            animals.clear()
            continue
        elif(desicion == 6):
            try:
                index = int(input('¿Cual es el ID a visualizar?: '))
                print('****************************')
                print('*******************')
                print('')
                print(f'Animal: {animals[index]}')
                print('')
                print('****************************')
                print('*******************')
                continue
            except IndexError:
                print('No existe un animal con ese ID')
                continue
        elif(desicion == 7):
            print('Saliendo del sistema, Hasta luego!')
            print('')
            break
    except ValueError:
        print('-----------------------------------------')
        print('El valor no puede ser un texto')
        print('-----------------------------------------')
        continue

