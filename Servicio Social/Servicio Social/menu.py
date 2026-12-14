import subprocess

op = 0

while (op != 2):
    print("Seleccione una opcion a realizar: \n1.- Crear un usuario\n2.- Borrar un usuario")
    op = int(input())
    if(op == 1):
        subprocess.run(['crea-usuario.bat'])
    elif(op == 2):
        subprocess.run(['borra-usuario.bat'])
    print("Desea realizar otra operacion? (1.- Si, 2.- No)")
    op = int(input())
    if(op == 2):
        break