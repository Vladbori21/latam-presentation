#!/usr/bin/env bash
# Запуск: ./run.sh [dev|remote [пароль]|build|export]
#   remote — управление с телефона (см. адреса в выводе)
set -e
cd "$(dirname "$0")"

[ -d node_modules ] || npm install

case "${1:-dev}" in
  dev)    npx slidev --open ;;
  remote)
    echo "Телефон и компьютер — в одной Wi-Fi сети."
    echo "На телефоне открой адрес из строки «remote control» ниже (вида http://IP:ПОРТ/#/entry/)."
    if [ -n "$2" ]; then npx slidev --remote="$2"; else npx slidev --remote; fi ;;
  build)  npx slidev build ;;
  export) npx slidev export ;;
  *) echo "Usage: $0 [dev|remote [пароль]|build|export]"; exit 1 ;;
esac
