import pandas as pd
from sqlalchemy import text
from config import engine, config
import os
import sys

def load_csv_to_staging(csv_path: str, task_id: str = "manual"):
    print(f"[1/5] Загрузка CSV в staging: {csv_path}")
    
    # Читаем CSV без указания типов (pandas сам определит)
    df = pd.read_csv(csv_path, encoding='utf-8')
    print(f"  - Прочитано {len(df)} строк")
    print(f"  - Колонки: {list(df.columns)}")
    
    # Добавляем служебные колонки
    df['task_id'] = task_id
    df['load_timestamp'] = pd.Timestamp.now()
    
    # Приводим типы для числовых колонок
    if 'birth_year' in df.columns:
        df['birth_year'] = pd.to_numeric(df['birth_year'], errors='coerce')
    if 'graduation_year' in df.columns:
        df['graduation_year'] = pd.to_numeric(df['graduation_year'], errors='coerce')
    if 'salary' in df.columns:
        df['salary'] = pd.to_numeric(df['salary'], errors='coerce')
    
    # Для булевых колонок: True/False, пустые значения → NULL
    bool_columns = ['is_employed', 'works_by_specialty']
    for col in bool_columns:
        if col in df.columns:
            # Преобразуем строковые True/False в булевы, пустые → None
            df[col] = df[col].map(lambda x: 
                True if str(x).lower() == 'true' 
                else False if str(x).lower() == 'false' 
                else None)
    
    # Загружаем в staging
    with engine.begin() as conn:
        # Очищаем старые данные с таким же task_id
        conn.execute(text("DELETE FROM staging.stg_graduates WHERE task_id = :task_id"), {"task_id": task_id})
        
        # Загружаем новые данные
        df.to_sql('stg_graduates', conn, schema='staging', if_exists='append', index=False)
    
    print(f"  - Загружено {len(df)} строк в staging.stg_graduates")
    return len(df)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
    else:
        csv_path = os.path.join(config.TEST_DATA_DIR, "sample_graduates.csv")
    
    load_csv_to_staging(csv_path)