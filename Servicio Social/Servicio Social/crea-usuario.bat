@echo off
set /p user=Ingrese el nombre de usuario: 
set /p pass=Ingrese la contraseña: 
net user %user% %pass% /add
::net localgroup Administradores %user% /add