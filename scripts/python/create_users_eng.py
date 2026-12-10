#!/usr/bin/python3

import os

# создание пользователя engineer
os.system('useradd -m -c "asutp engineer" engineer')
os.system('usermod --password $(echo "Bzpa/12345" | openssl passwd -1 -stdin) engineer')
os.system('usermod -G "" engineer')

# 50 поыток ввода пароля для пользователя
os.system('faillog -u engineer -m 50')
# после 50 попыток - блокировка пользователя на 15 минут
os.system('faillog -l 900 -u engineer')

