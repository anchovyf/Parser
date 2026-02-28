import requests
print('Напиши exit для выхода \n=======================\n')
while True:
    base = input(' Введите Базовую Валюту: ').upper()
    target = input('  Введите Целевую Валюту: ').upper()
    if base == 'EXIT' or target == 'EXIT':
        break
    elif not base or not target:
        print('Оба поля нужно заполнить \n=======================\n')
        continue

    url = f'https://api.exchangerate-api.com/v4/latest/{base}'
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            rate = data['rates'].get(target)
            if rate:
                print(f'   Курс {target} к {base}: {rate}')
                from datetime import datetime

                now = datetime.now().strftime("%Y-%m-%d %H:%M")
                with open("history.txt", "a", encoding="utf-8") as f:
                    f.write(f"{now} | {base} -> {target} = {rate}\n")
                print('    История сохранена \n=======================\n')
            else:
                print('Валюта не найдена \n=======================\n')
        else:
            print('Ошибка Запроса \n=======================\n')
    except requests.exceptions.RequestException:
        print('Ошибка Подключения К Серверу \n=======================\n')
    except KeyError:
        print('Ошибка Данных От Сервера \n=======================\n')