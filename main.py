import app.CLI
import app.GUI

print('Выберите режим работы приложения:\n'
      '1 - CLI\n2 - GUI')

while True:
    print("Ввод: ", end='')
    try:
        k = int(input())
        if k not in range(1, 3):
            raise ValueError
        if k == 1:
            app.CLI.main()
            break
        if k == 2:
            app.GUI.main()
            break
    except ValueError as v:
        print("Введено некорректное значение")
        continue
