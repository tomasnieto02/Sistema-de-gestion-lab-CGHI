@echo off
set /p user=Ingrese el nombre de usuario que desea eliminar: 
net user %user% /delete
rmdir "C:\Users\%user%" /s /q