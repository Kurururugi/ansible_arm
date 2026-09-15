#!/usr/bin/python3

import os

#create users

os.system('useradd -m -c "asutp engineer" engineer')
os.system('usermod --password $(echo "Bzpa/12345" | openssl passwd -1 -stdin) engineer')
os.system('usermod -G "" engineer')

os.system('faillog -u engineer -m 50')

