import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import csv
import os
import pymysql
from dotenv import load_dotenv
from config.settings import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

# .env 파일 로드
load_dotenv()

# DB 연결 설정
DB_CONFIG = {
    "host": DB_HOST,
    "user": DB_USER,
    "password": DB_PASSWORD,
    "database": DB_NAME,
    "charset": "utf8mb4"
}

# CSV 파일 경로
CSV_PATH = os.path.join(os.path.dirname(__file__), "../script/kospi_data.csv")

def insert_kospi_data():
    connection = pymysql.connect(**DB_CONFIG)
    cursor = connection.cursor()

    # CSV 읽고 삽입
    with open(CSV_PATH, newline='', encoding='cp949') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            stock_code = row.get("단축코드")
            stock_name = row.get("한글 종목약명")

            if stock_code and stock_name:
                cursor.execute(
                    """
                    INSERT INTO kospi (stock_code, stock_name)
                    VALUES (%s, %s)
                    ON DUPLICATE KEY UPDATE stock_name = VALUES(stock_name);
                    """,
                    (stock_code, stock_name)
                )

    connection.commit()
    cursor.close()
    connection.close()
    print("KOSPI 데이터 삽입 완료!")

if __name__ == "__main__":
    insert_kospi_data()
