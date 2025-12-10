import app.names
from model.make_predict import get_predicted_price


#функция вывода большого списка на экран
def out(a):
      count = 0
      for i in sorted(a):
            if count != 5:
                  print(i, end=', ')
                  count += 1
            else:
                  print()
                  count = 0
                  print(i, end=', ')
      print()

def main():

      # запуск системы
      print("Интеллектуальная система определения \n"
                  "стоимости автомобиля готова к работе\n"
                  "Введите команду:\n"
                  "help - информация по порядку и принципу ввода данных\n"
                  "enter - переход к вводу данных\n"
                  "exit - завершение работы системы")
      while True:
            flag_start = True
            while flag_start:
                  print("Команда: ", end='')
                  command = input()
                  if command != "help" and command != "enter" and command != "exit":
                        print("Ввод некорректен, повторите его")
                  else:
                        flag_start = False
            if command == "help":
                  print("Для оценки стоимости автомобиля используются следующие параметры:\n"
                        "1) Производитель: предлагается выбрать один вариант из предложенного списка, например, Volkswagen\n"
                        "2) Модель: предлагается выбрать один вариант из предложенного списка, например, Polo\n"
                        "3) Город продажи: предлагается выбрать один вариант из предложенного списка, например, Москва\n"
                        "4) Вид топлива: предлагается выбрать один вариант из предложенного списка, например, бензин\n"
                        "5) Вид трансмиссии: предлагается выбрать один вариант из предложенного списка, например, автоматическая\n"
                        "6) Вид привода: предлагается выбрать один вариант из предложенного списка, например, передний\n"
                        "7) Пробег: необходимо ввести целое число километров, например, 75000\n"
                        "8) Рабочий объём двигателя: необходимо ввести дробное число литров, разделяя разряды точкой, например, 1.5\n"
                        "9) Мощность двигателя: необходимо ввести целое число лошадиных сил, например, 110\n"
                        "10) Год производства автомобиля: необоходимо ввести целое число, например, 2018\n")
            elif command == "enter":
                  flag_glob = True
                  while flag_glob:
                        # сбор данных пользователя
                        flag = False
                        out(app.names.brands)
                        while (flag != True):
                              print('выберите марку автомобиля: ', end='')
                              cb = input()
                              if cb in app.names.brands:
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        flag = False
                        if isinstance(app.names.models_by_brand[cb], str):
                              print(app.names.models_by_brand[cb])
                        else:
                              out(app.names.models_by_brand[cb])
                        while (flag != True):
                              print('выберите модель автомобиля: ', end='')
                              cm = input()
                              if cm in app.names.models_by_brand[cb]:
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        flag = False
                        out(app.names.cities.keys())
                        while (flag != True):
                              print('выберите город продажи: ', end='')
                              s = input()
                              if s in app.names.cities.keys():
                                    cci = app.names.cities[s]
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        flag = False
                        out(app.names.engine_type.keys())
                        while (flag != True):
                              print('выберите вид топлива: ', end='')
                              s = input()
                              if s in app.names.engine_type.keys():
                                    cf = app.names.engine_type[s]
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        flag = False
                        out(app.names.transmission_type.keys())
                        while (flag != True):
                              print('выберите вид кпп: ', end='')
                              s = input()
                              if s in app.names.transmission_type.keys():
                                    ct = app.names.transmission_type[s]
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        flag = False
                        out(app.names.drive_type.keys())
                        while (flag != True):
                              print('выберите вид привода: ', end='')
                              s = input()
                              if s in app.names.drive_type.keys():
                                    cd = app.names.drive_type[s]
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        flag = False
                        while (flag != True):
                              print('введите пробег: ', end='')
                              cmi = int(input())
                              if (cmi >= 0):
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        flag = False
                        while (flag != True):
                              print('введите объем двигателя: ', end='')
                              cec = float(input())
                              if cec > 0 and cec < 8:
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        flag = False
                        while (flag != True):
                              print('введите количество лошадиных сил: ', end='')
                              chp = int(input())
                              if chp > 0 and chp < 2100:
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        flag = False
                        while (flag != True):
                              print('введите год производства автомобиля: ', end='')
                              ca = 2024 - int(input())
                              if ca >= 0 and ca < 140:
                                    flag = True
                              else:
                                    print('данные введены некорректно, \nповторите ввод')
                        print()

                        # словарь для данных пользователя
                        order_dict = {'car_brand': cb, 'car_model': cm, 'car_city': cci, 'car_fuel': cf,
                                      'car_transmission': ct, 'car_drive': cd, 'car_mileage': cmi,
                                      'car_engine_capacity': cec, 'car_engine_hp': chp, 'car_age': ca}

                        # проверка введённых данных
                        print('Ваши данные:')
                        for i in order_dict.values():
                              print(i, sep=', ', end=' ')
                        print()
                        print('Данные коректны: да/нет?')
                        key = input()
                        if (key == 'да'):
                              flag_glob = False

                  print(get_predicted_price(order_dict))
            else:
                  print("Завершение работы")
                  break