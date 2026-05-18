import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import SGDRegressor
from sklearn.preprocessing import StandardScaler
import joblib
import mlflow

# 1. Загрузка данных
df = pd.read_csv('cleaned_wine.csv')
X = df.drop('quality', axis=1)
y = df['quality']

# 2. Разделение и масштабирование
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 3. Обучение и логирование в MLflow
mlflow.set_experiment("wine_quality_model")
with mlflow.start_run():
    model = SGDRegressor(random_state=42)
    model.fit(X_train_scaled, y_train)
    
    score = model.score(X_test_scaled, y_test)
    mlflow.log_metric("r2_score", score)
    
    # Сохраняем скалер и модель для дальнейшего использования
    joblib.dump(scaler, 'scaler.pkl')
    joblib.dump(model, 'model.pkl')
    print(f"Модель обучена! R2 Score: {score}")
