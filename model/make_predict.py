import joblib
import pandas as pd

def get_predicted_price(order_dict):
    # загрузка модели
    regressor = joblib.load('model/regressor.joblib')
    brand_encoder = joblib.load('model/encoders/brand_encoder.joblib')
    model_encoder = joblib.load('model/encoders/model_encoder.joblib')
    city_encoder = joblib.load('model/encoders/city_encoder.joblib')
    fuel_encoder = joblib.load('model/encoders/fuel_encoder.joblib')
    transmission_encoder = joblib.load('model/encoders/transmission_encoder.joblib')
    drive_encoder = joblib.load('model/encoders/drive_encoder.joblib')
    scaler = joblib.load('model/scalers/scaler.joblib')

    # переводим данные в dataframe
    order_data = pd.DataFrame(order_dict, index=[0])

    # приводим строковые данные к численному формату (пользовательские)
    order_data['car_brand'] = brand_encoder.transform(order_data['car_brand'])
    order_data['car_model'] = model_encoder.transform(order_data['car_model'])
    order_data['car_city'] = city_encoder.transform(order_data['car_city'])
    order_data['car_fuel'] = fuel_encoder.transform(order_data['car_fuel'])
    order_data['car_transmission'] = transmission_encoder.transform(order_data['car_transmission'])
    order_data['car_drive'] = drive_encoder.transform(order_data['car_drive'])

    # проводим нормализацию данных (пользовательских)
    order_data = scaler.transform(order_data)

    # делаем прогноз
    order_prediction = regressor.predict(order_data)
    return f"Оценочная стоимость автомобиля с введёнными параметрами:\n{int(round(*order_prediction * 0.78, -2))} - {int(round(*order_prediction * 0.95, -2))} руб."
