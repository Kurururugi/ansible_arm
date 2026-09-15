#!/bin/bash

# Функция восстановления при выходе
cleanup() {
    echo "Восстановление состояния системы..."
    sudo astra-interpreters-lock enable
    sudo astra-bash-lock enable
    sudo astra-nochmodx-lock enable
    echo "Восстановление завершено"
}

# Перехватываем сигналы завершения
trap cleanup EXIT INT TERM

# Отключаем блокировки для работы Docker
echo "Подготовка к работе WINE..."
sudo astra-interpreters-lock disable
sudo astra-bash-lock disable
sudo astra-nochmodx-lock disable

# Разрешаем доступ к X-серверу
xhost +local:docker > /dev/null 2>&1

# Запуск контейнера
echo "Запуск ExModules..."
docker run -it \
    --name exmodules \
    --net=host \
    --privileged \
    -e DISPLAY=$DISPLAY \
    -e LIBGL_ALWAYS_SOFTWARE=1 \
    -e WINEDLLOVERRIDES="d3d11,d3d10,d3d9=" \
    -v /tmp/.X11-unix:/tmp/.X11-unix \
    -v /usr/local/Project/ExModules:/home/astra/ExModules \
    --rm \
    exmodules:latest \
    /home/dev/start-exmodules.sh
