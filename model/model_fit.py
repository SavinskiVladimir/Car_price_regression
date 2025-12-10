import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.metrics import mean_absolute_percentage_error, r2_score
import joblib

def main():
    print("Загрузка данных")
    # получаем данные для обучения регрессора из файла car_data.csv
    data = pd.read_csv("model/data/car_data.csv")
    print("\nЗагружены данные из model/data/car_data.csv")

    # приводим строковые данные к численному формату (обучающие)
    brand_encoder = LabelEncoder()
    model_encoder = LabelEncoder()
    city_encoder = LabelEncoder()
    fuel_encoder = LabelEncoder()
    transmission_encoder = LabelEncoder()
    drive_encoder = LabelEncoder()

    data['car_brand'] = brand_encoder.fit_transform(data['car_brand'])
    data['car_model'] = model_encoder.fit_transform(data['car_model'])
    data['car_city'] = city_encoder.fit_transform(data['car_city'])
    data['car_fuel'] = fuel_encoder.fit_transform(data['car_fuel'])
    data['car_transmission'] = transmission_encoder.fit_transform(data['car_transmission'])
    data['car_drive'] = drive_encoder.fit_transform(data['car_drive'])

    print("\nКатегориальные признаки закодированы")

    # разделяем данные на факторы и отклики
    factors = data[['car_brand', 'car_model', 'car_city', 'car_fuel', 'car_transmission', 'car_drive', 'car_mileage',
                    'car_engine_capacity', 'car_engine_hp', 'car_age']]
    response = data['car_price']

    # производим нормализацию данных (обучающих)
    scaler = MinMaxScaler()
    factors = scaler.fit_transform(factors)

    print("\nДанные нормализованы")

    # разделяем на обучающую и тестовую выборки
    f_train, f_test, r_train, r_test = train_test_split(factors, response, test_size=0.19999998, random_state=0)

    print("\nМодель обучается")

    # регрессия случайным лесом
    regressor = RandomForestRegressor()
    regressor.fit(f_train, r_train)

    r_predict = regressor.predict(f_test)
    mape = mean_absolute_percentage_error(r_test, r_predict)
    r2 = r2_score(r_test, r_predict)
    print(f"\nРезультаты обучения:\nMAPE: {mape}\nR2: {r2}")

    # сохранение модели
    joblib.dump(regressor, 'model/regressor.joblib')
    joblib.dump(brand_encoder, 'model/encoders/brand_encoder.joblib')
    joblib.dump(model_encoder, 'model/encoders/model_encoder.joblib')
    joblib.dump(city_encoder, 'model/encoders/city_encoder.joblib')
    joblib.dump(fuel_encoder, 'model/encoders/fuel_encoder.joblib')
    joblib.dump(transmission_encoder, 'model/encoders/transmission_encoder.joblib')
    joblib.dump(drive_encoder, 'model/encoders/drive_encoder.joblib')
    joblib.dump(scaler, 'model/scalers/scaler.joblib')

    print("\nОбученная модель сохранена в model")
