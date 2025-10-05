import pymysql

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from config.settings import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

class Database:
    """MySQL 데이터베이스 핸들러 클래스"""

    def __init__(self):
        self.conn = pymysql.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor
        )
        self.cursor = self.conn.cursor()

    # --- SELECT ---
    def get_all_stock_codes(self):
        """KOSPI 테이블에서 모든 종목코드 조회"""
        sql = "SELECT stock_code FROM kospi;"
        self.cursor.execute(sql)
        result = self.cursor.fetchall()
        return [row["stock_code"] for row in result]

    # --- INSERT ---
    def insert_stock_prices(self, records):
        """
        주가 데이터(daily_stock_prices)에 여러 행 삽입
        records: [(stock_code, stck_bsop_date, stck_oprc, stck_hgpr, stck_lwpr,
                   stck_clpr, acml_vol, acml_tr_pbmn, prdy_vrss), ...]
        """
        if not records:
            return

        sql = """
            INSERT INTO daily_stock_prices (
                stock_code, stck_bsop_date, stck_oprc, stck_hgpr, stck_lwpr,
                stck_clpr, acml_vol, acml_tr_pbmn, prdy_vrss
            ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            ON DUPLICATE KEY UPDATE
                stck_oprc=VALUES(stck_oprc),
                stck_hgpr=VALUES(stck_hgpr),
                stck_lwpr=VALUES(stck_lwpr),
                stck_clpr=VALUES(stck_clpr),
                acml_vol=VALUES(acml_vol),
                acml_tr_pbmn=VALUES(acml_tr_pbmn),
                prdy_vrss=VALUES(prdy_vrss)
        """
        self.cursor.executemany(sql, records)
        self.conn.commit()

    # --- 종료 ---
    def close(self):
        """DB 연결 닫기"""
        self.cursor.close()
        self.conn.close()
