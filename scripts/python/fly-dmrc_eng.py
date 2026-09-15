#!/usr/bin/python3

import os
from configupdater import ConfigUpdater

if not os.path.isfile('/etc/X11/fly-dm/fly-dmrc.bak'):
    os.system('cp /etc/X11/fly-dm/fly-dmrc /etc/X11/fly-dm/fly-dmrc.bak')
config = ConfigUpdater()

config.read('/etc/X11/fly-dm/fly-dmrc')
config['X-*-Greeter']['NumLock'].value = 'On'
config['X-*-Greeter']['UserList'].value = 'true'

with open('/etc/X11/fly-dm/fly-dmrc', 'w') as configfile:
    config.write(configfile)
