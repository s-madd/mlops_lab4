import pandas as pd

def prep_data():
    # Загружаем новый датасет (Wine Quality) напрямую из интернета
    url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv'
    df = pd.read_csv(url, sep=';')
    
    # Очистка данных
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)
    
    # Сохраняем подготовленный датасет
    df.to_csv('cleaned_wine.csv', index=False)
    print("Данные успешно скачаны и очищены!")

if __name__ == '__main__':
    prep_data()
