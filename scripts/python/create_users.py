#!/usr/bin/python3

import os

# Создание пользователя operator_arm
os.system('useradd -m -c "asutp operator" operator_arm')
os.system('usermod --password $(echo "Bzpa/12345" | openssl passwd -1 -stdin) operator_arm')
os.system('usermod -G "" operator_arm')

# 50 попыток ввода пароля для пользователя
os.system('faillog -u operator_arm -m 50')
# после 50 попыток блокировка УЗ на 15 минут
os.system('faillog -l 900 -u operator_arm')
