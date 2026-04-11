#!/usr/bin/env python
import sys
import os
import glob
import logging
from datetime import datetime

# ============================================
# 1. Создаём папку для логов (если её нет)
# ============================================
LOGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs')
os.makedirs(LOGS_DIR, exist_ok=True)

# ============================================
# 2. Настройка логирования
# ============================================
log_filename = f"etl_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
log_filepath = os.path.join(LOGS_DIR, log_filename)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_filepath, encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ============================================
# 3. Импортируем модули ETL
# ============================================
from scripts import (
    load_staging,
    clean_deduplicate,
    pseudonymize,
    load_dwh,
    refresh_mart
)

def find_csv_file(path: str) -> str | None:
    """Ищет CSV-файл в указанной папке, если передан только путь к папке"""
    if os.path.isfile(path):
        return path
    if os.path.isdir(path):
        csv_files = glob.glob(os.path.join(path, "*.csv"))
        if csv_files:
            return csv_files[0]
    return None

def run_etl(csv_path: str):
    logger.info("=" * 50)
    logger.info("НАЧАЛО ETL-ПРОЦЕССА")
    logger.info(f"CSV файл: {csv_path}")
    logger.info("=" * 50)
    
    try:
        rows_loaded = load_staging.load_csv_to_staging(csv_path)
        logger.info(f"✓ Этап 1 завершён: загружено {rows_loaded} строк")
        
        rows_after_clean = clean_deduplicate.clean_and_deduplicate()
        logger.info(f"✓ Этап 2 завершён: осталось {rows_after_clean} строк")
        
        pseudonymize_count = pseudonymize.pseudonymize_students()
        logger.info(f"✓ Этап 3 завершён: обработано {pseudonymize_count} студентов")
        
        facts_loaded = load_dwh.load_dwh()
        logger.info(f"✓ Этап 4 завершён: загружено {facts_loaded} фактов")
        
        refresh_mart.refresh_mart()
        logger.info("✓ Этап 5 завершён: витрины обновлены")
        
        logger.info("=" * 50)
        logger.info("ETL-ПРОЦЕСС УСПЕШНО ЗАВЕРШЁН")
        logger.info("=" * 50)
        
        return True
        
    except Exception as e:
        logger.error(f"❌ ОШИБКА в ETL: {str(e)}")
        raise

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python run_etl.py <путь_к_csv_или_папке>")
        print("Пример: python run_etl.py test_data/sample_graduates.csv")
        print("Или: python run_etl.py test_data")
        sys.exit(1)
    
    input_path = sys.argv[1]
    csv_path = find_csv_file(input_path)
    
    if not csv_path:
        logger.error(f"CSV файл не найден: {input_path}")
        print(f"\nСоздайте файл {input_path} или укажите правильный путь")
        sys.exit(1)
    
    run_etl(csv_path)