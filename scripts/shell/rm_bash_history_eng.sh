#!/bin/bash

if [ -f .bash_history ]; then
    rm .bash_history
fi
if [ ! -L .bash_history ]; then
    ln -s /dev/null .bash_history
fi

if [ -f /home/administrator/.bash_history ]; then
    rm /home/administrator/.bash_history
fi
if [ ! -L /home/administrator/.bash_history ]; then
    ln -s /dev/null /home/administrator/.bash_history
fi
if [ -f /home/engineer/.bash_history ]; then
    rm /home/engineer/.bash_history
fi
if [ ! -L /home/engineer/.bash_history ]; then
    ln -s /dev/null /home/engineer/.bash_history
fi

