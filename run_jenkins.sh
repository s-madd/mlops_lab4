#!/bin/bash
# Скрипт автоматического запуска Jenkins с разрешением локального чекаута репозиториев
echo "Запуск Jenkins сервера..."
java -Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true -jar jenkins.war
