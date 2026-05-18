from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__)

# Загружаем сохраненные артефакты
model = joblib.load('model.pkl')
scaler = joblib.load('scaler.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    # Получаем данные из POST запроса
    data = request.json
    df = pd.DataFrame(data)
    
    # Масштабируем данные и делаем предсказание
    scaled_data = scaler.transform(df)
    prediction = model.predict(scaled_data)
    
    return jsonify({'prediction': prediction.tolist()})

if __name__ == '__main__':
    # Запускаем сервис на 5000 порту
    app.run(host='0.0.0.0', port=5000)
