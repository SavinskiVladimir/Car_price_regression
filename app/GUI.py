import app.names
import tkinter as tk
from tkinter import scrolledtext
from tkinter import ttk
from model.make_predict import get_predicted_price
from datetime import datetime

# создание основного окна
window = tk.Tk()
window.configure(bg="#090909")
window.title("Определитель стоимости автомобиля")

# создание текстового поля для вывода
output_text = scrolledtext.ScrolledText(window, width=100, height=15, state='disabled', bg="#1B0909", fg="white")
output_text.pack(pady=5)
output_text.tag_config('cyan', foreground="cyan")

output_text.configure(state='normal')
output_text.insert(tk.END, "Интеллектуальная система определения стоимости автомобиля готова к работе. Выберите команду:\nhelp - информация по порядку и принципу ввода данных\nenter - переход к вводу данных\nexit - завершение работы системы\n\n")
output_text.see(tk.END)
output_text.configure(state='disabled')

def get_price():
    global cb, cm, cci, cf, ct, cd, cmi, cec, chp, ca
    order_dict = {'car_brand': cb, 'car_model': cm, 'car_city': cci, 'car_fuel': cf,
                               'car_transmission': ct, 'car_drive': cd, 'car_mileage': cmi,
                               'car_engine_capacity': cec, 'car_engine_hp': chp, 'car_age': ca}
    result = get_predicted_price(order_dict)
    output_text.configure(state='normal')
    output_text.insert(tk.END, result, "cyan")
    output_text.see(tk.END)
    output_text.configure(state='disabled')

    number_entry.delete(0, tk.END)
    number_entry.destroy()
def parse_year(event):
    global ca
    current_year = int(datetime.now().year)
    try:
        ca = current_year - int(number_entry.get())
    except ValueError:
        output_text.configure(state='normal')
        output_text.insert(tk.END, "Некорректный ввод, введите год производства снова\n")
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        number_entry.delete(0, tk.END)
        number_entry.bind('<Return>', parse_year)
    else:
        if ca < 0 or ca > 140:
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Некорректный ввод, введите год производства снова\n")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.delete(0, tk.END)
            number_entry.bind('<Return>', parse_year)
        else:
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введённый год производства: ")
            output_text.insert(tk.END, str(current_year - ca) + "\n", "cyan")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            get_price()

def parse_horse_power_error(event):
    global chp
    try:
        chp = int(number_entry.get())
    except ValueError:
        output_text.configure(state='normal')
        output_text.insert(tk.END, "Некорректный ввод, введите количество лошадиных сил снова\n")
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        number_entry.delete(0, tk.END)
        number_entry.bind('<Return>', parse_horse_power_error)
    else:
        if chp <= 0 or chp >= 2100:
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Некорректный ввод, введите количество лошадиных сил снова\n")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.delete(0, tk.END)
            number_entry.bind('<Return>', parse_horse_power_error)
        else:
            number_entry.delete(0, tk.END)
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введённое количество лошадиных сил: ")
            output_text.insert(tk.END, str(chp) + "\n", "cyan")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введите год производства. ")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.bind('<Return>', parse_year)

def parse_horse_power(event):
    global chp
    try:
        chp = int(number_entry.get())
    except ValueError:
        output_text.configure(state='normal')
        output_text.insert(tk.END, "Некорректный ввод, введите количество лошадиных сил снова\n")
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        number_entry.delete(0, tk.END)
        number_entry.bind('<Return>', parse_horse_power_error)
    else:
        if chp <= 0 or chp >= 2100:
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Некорректный ввод, введите количество лошадиных сил снова\n")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.delete(0, tk.END)
            number_entry.bind('<Return>', parse_horse_power_error)
        else:
            number_entry.delete(0, tk.END)
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введённое количество лошадиных сил: ")
            output_text.insert(tk.END, str(chp) + "\n", "cyan")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введите год производства. ")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.bind('<Return>', parse_year)

def parse_engine_capacity_error(event):
    global cec
    try:
        cec = float(number_entry.get())
    except ValueError:
        output_text.configure(state='normal')
        output_text.insert(tk.END, "Некорректный ввод, введите объём двигателя снова\n")
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        number_entry.delete(0, tk.END)
        number_entry.bind('<Return>', parse_engine_capacity_error)
    else:
        if cec < 0 or cec > 8:
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Некорректный ввод, введите объём двигателя снова\n")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.delete(0, tk.END)
            number_entry.bind('<Return>', parse_engine_capacity_error)
        else:
            number_entry.delete(0, tk.END)
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введённый объём двигателя: ")
            output_text.insert(tk.END, str(cec) + "  л\n", "cyan")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введите количество лошадиных сил. ")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.bind('<Return>', parse_horse_power)
def parse_engine_capacity(event):
    global cec
    try:
        cec = float(number_entry.get())
    except ValueError:
        output_text.configure(state='normal')
        output_text.insert(tk.END, "Некорректный ввод, введите объём двигателя снова\n")
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        number_entry.delete(0, tk.END)
        number_entry.bind('<Return>', parse_engine_capacity_error)
    else:
        if cec < 0 or cec > 8:
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Некорректный ввод, введите объём двигателя снова\n")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.delete(0, tk.END)
            number_entry.bind('<Return>', parse_engine_capacity_error)
        else:
            number_entry.delete(0, tk.END)
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введённый объём двигаетля: ")
            output_text.insert(tk.END, str(cec) + " л\n", "cyan")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введите количество лошадиных сил. ")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.bind('<Return>', parse_horse_power)

def parse_milage_error(event):
    global cmi
    try:
        cmi = int(number_entry.get())
    except ValueError:
        output_text.configure(state='normal')
        output_text.insert(tk.END, "Некорректный ввод, введите пробег снова\n")
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        number_entry.delete(0, tk.END)
        number_entry.bind('<Return>', parse_milage_error)
    else:
        if cmi < 0:
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Некорректный ввод, введите пробег снова\n")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.delete(0, tk.END)
            number_entry.bind('<Return>', parse_milage_error)
        else:
            number_entry.delete(0, tk.END)

            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введённый пробег: ")
            output_text.insert(tk.END, str(cmi) + " км\n", "cyan")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введите объём двигателя. ")
            output_text.see(tk.END)
            output_text.configure(state='disabled')

            number_entry.bind('<Return>', parse_engine_capacity)

def parse_milage(event):
    global cmi
    try:
        cmi = int(number_entry.get())
    except ValueError:
        output_text.configure(state='normal')
        output_text.insert(tk.END, "Некорректный ввод, введите пробег снова\n")
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        number_entry.delete(0, tk.END)
        number_entry.bind('<Return>', parse_milage_error)
    else:
        if cmi < 0:
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Некорректный ввод, введите пробег снова\n")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            number_entry.delete(0, tk.END)
            number_entry.bind('<Return>', parse_milage_error)
        else:
            number_entry.delete(0, tk.END)
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введённый пробег: ")
            output_text.insert(tk.END, str(cmi) + " км\n", "cyan")
            output_text.see(tk.END)
            output_text.configure(state='disabled')
            output_text.configure(state='normal')
            output_text.insert(tk.END, "Введите объём двигателя. ")
            output_text.see(tk.END)
            output_text.configure(state='disabled')

            number_entry.bind('<Return>', parse_engine_capacity)

def parse_drive(event):
    global cd
    s = combobox_drive.get()
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выбранный тип привода: ")
    output_text.insert(tk.END, s + "\n", "cyan")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    cd = app.names.drive_type[s]
    combobox_drive.destroy()
    label_drive.destroy()

    global number_entry
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Введите пробег. ")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    number_entry = tk.Entry(window, bg="#FFFFFF", fg="black")
    number_entry.pack(pady=5)
    number_entry.bind('<Return>', parse_milage)

def parse_transmission(event):
    global ct
    s = combobox_transmission.get()
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выбранный тип кпп: ")
    output_text.insert(tk.END, s + "\n", "cyan")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    ct = app.names.transmission_type[s]
    combobox_transmission.destroy()
    label_transmission.destroy()

    global label_drive, combobox_drive
    label_drive = tk.Label(window, text="Вид привода", bg="#1B0909", fg="white")
    label_drive.pack(pady=5)
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выберите вид привода. ")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    combobox_drive = ttk.Combobox(window, width=40, height=20, values=sorted(list(app.names.drive_type.keys())))
    combobox_drive.pack(pady=5)
    combobox_drive.bind("<<ComboboxSelected>>", parse_drive)

def parse_fuel(event):
    global cf
    s = combobox_fuel.get()
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выбранный тип двигателя: ")
    output_text.insert(tk.END, s + "\n", "cyan")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    cf = app.names.engine_type[s]
    combobox_fuel.destroy()
    label_fuel.destroy()

    global label_transmission, combobox_transmission
    label_transmission = tk.Label(window, text="Вид кпп", bg="#1B0909", fg="white")
    label_transmission.pack(pady=5)
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выберите вид кпп. ")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    combobox_transmission = ttk.Combobox(window, width=40, height=20, values=sorted(list(
        app.names.transmission_type.keys())))
    combobox_transmission.pack(pady=5)
    combobox_transmission.bind("<<ComboboxSelected>>", parse_transmission)
def parse_city(event):
    global cci
    s = combobox_cities.get()
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выбранный город: ")
    output_text.insert(tk.END, s + "\n", "cyan")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    cci = app.names.cities[s]
    combobox_cities.destroy()
    label_cities.destroy()

    global label_fuel, combobox_fuel
    label_fuel = tk.Label(window, text="Тип двигателя", bg="#1B0909", fg="white")
    label_fuel.pack(pady=5)
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выберите тип двигателя. ")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    combobox_fuel = ttk.Combobox(window, width=40, height=20, values=sorted(list(app.names.engine_type.keys())))
    combobox_fuel.pack(pady=5)
    combobox_fuel.bind("<<ComboboxSelected>>", parse_fuel)

def parse_model(event):
    global cm
    cm = combobox_models.get()
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выбранная модель: ")
    output_text.insert(tk.END, cm + "\n", "cyan")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    combobox_models.destroy()
    label_models.destroy()

    global label_cities, combobox_cities
    label_cities = tk.Label(window, text="Город продажи", bg="#1B0909", fg="white")
    label_cities.pack(pady=5)
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выберите город продажи. ")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    combobox_cities = ttk.Combobox(window, width=40, height=20, values=sorted(list(app.names.cities.keys())))
    combobox_cities.pack(pady=5)
    combobox_cities.bind("<<ComboboxSelected>>", parse_city)

def parse_brand(event):
    global cb
    cb = combobox_brands.get()
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выбранная марка: ")
    output_text.insert(tk.END, cb + "\n", "cyan")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    combobox_brands.destroy()
    label_brands.destroy()

    global label_models, combobox_models
    label_models = tk.Label(window, text="Модель автомобиля", bg="#1B0909", fg="white")
    label_models.pack(pady=5)
    output_text.configure(state='normal')
    output_text.insert(tk.END, "Выберите модель автомобиля. ")
    output_text.see(tk.END)
    output_text.configure(state='disabled')
    if not isinstance(app.names.models_by_brand[cb], str):
        combobox_models = ttk.Combobox(window, width=40, height=20, values=sorted(app.names.models_by_brand[cb]))
    else:
        combobox_models = ttk.Combobox(window, width=40, height=20, values=[app.names.models_by_brand[cb]])
    combobox_models.pack(pady=5)
    combobox_models.bind("<<ComboboxSelected>>", parse_model)

def parse_command(event):
    command = combobox.get() # получение команды из выпадающего меню
    if command == "help":
        help_text = ("\nДля оценки стоимости автомобиля используются следующие параметры:\n"
                     "1) Производитель: предлагается выбрать один вариант из предложенного списка, например, Volkswagen\n"
                     "2) Модель: предлагается выбрать один вариант из предложенного списка, например, Polo\n"
                     "3) Город продажи: предлагается выбрать один вариант из предложенного списка, например, Москва\n"
                     "4) Вид топлива: предлагается выбрать один вариант из предложенного списка, например, бензин\n"
                     "5) Вид трансмиссии: предлагается выбрать один вариант из предложенного списка, например, автоматическая\n"
                     "6) Вид привода: предлагается выбрать один вариант из предложенного списка, например, передний\n"
                     "7) Пробег: необходимо ввести целое число километров, например, 75000\n"
                     "8) Рабочий объём двигателя: необходимо ввести дробное число литров, разделяя разряды точкой, например, 1.5\n"
                     "9) Мощность двигателя: необходимо ввести целое число лошадиных сил, например, 110\n"
                     "10) Год производства автомобиля: необоходимо ввести целое число, например, 2018\n\n")
        output_text.configure(state='normal')
        output_text.insert(tk.END, help_text)
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        output_text.pack(pady=5)
    elif command == 'exit':
        output_text.configure(state='normal')
        output_text.insert(tk.END, "Завершение работы")
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        output_text.pack(pady=5)
        window.quit()
    else:
        # сбор данных пользователя

        global label_brands, combobox_brands
        label_brands = tk.Label(window, text="Марка автомобиля", bg="#1B0909", fg="white")
        label_brands.pack(pady=5)
        output_text.configure(state='normal')
        output_text.insert(tk.END, "Выберите марку автомобиля. ")
        output_text.see(tk.END)
        output_text.configure(state='disabled')
        combobox_brands = ttk.Combobox(window, width=40, height=20, values=sorted(app.names.brands))
        combobox_brands.pack(pady=5)
        combobox_brands.bind("<<ComboboxSelected>>", parse_brand)


label = tk.Label(window, text="Команда", bg="#1B0909", fg="white")
label.pack(pady=5)

style = ttk.Style()
style.configure("TCombobox", fieldbackground="orange", foreground="black")

# создание выпадающего меню для выбора команды
combobox = ttk.Combobox(window, width=40, height=20, values=['help', 'enter', 'exit'])
combobox.pack(pady=5)
combobox.bind("<<ComboboxSelected>>", parse_command)

def main():
    window.mainloop()