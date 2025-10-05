import requests
import json
from config.settings import APP_KEY, APP_SECRET


class KoreaInvestmentAPI:
    """한국투자증권 API 핸들러 클래스"""

    def __init__(self):
        self.app_key = APP_KEY
        self.app_secret = APP_SECRET
        self.access_token = None
        self.base_url = "https://openapi.koreainvestment.com:9443"

    # ------------------------
    # 🔹 토큰 발급
    # ------------------------
    def get_access_token(self):
        """OAuth 토큰 발급"""
        url = f"{self.base_url}/oauth2/tokenP"
        headers = {"content-type": "application/json"}
        data = {
            "grant_type": "client_credentials",
            "appkey": self.app_key,
            "appsecret": self.app_secret
        }

        res = requests.post(url, headers=headers, data=json.dumps(data))
        res.raise_for_status()
        self.access_token = res.json()["access_token"]
        return self.access_token

    # ------------------------
    # 🔹 일간 주가 데이터 호출
    # ------------------------
    def get_daily_price(self, stock_code: str, start_date: str, end_date: str):
        """
        특정 종목의 일자별 주가 데이터 조회
        - stock_code: 종목코드 (e.g. "005930")
        - start_date: 조회 시작일자 (YYYYMMDD)
        - end_date: 조회 종료일자 (YYYYMMDD)
        반환: [(stock_code, stck_bsop_date, stck_oprc, stck_hgpr, stck_lwpr,
                stck_clpr, acml_vol, acml_tr_pbmn, prdy_vrss), ...]
        """
        if not self.access_token:
            self.get_access_token()

        url = f"{self.base_url}/uapi/domestic-stock/v1/quotations/inquire-daily-itemchartprice"

        headers = {
            "authorization": f"Bearer {self.access_token}",
            "appkey": self.app_key,
            "appsecret": self.app_secret,
            "tr_id": "FHKST03010100"
        }

        params = {
            "fid_cond_mrkt_div_code": "J",  # 코스피
            "fid_input_iscd": stock_code,   # 종목코드
            "fid_input_date_1": start_date, # 조회 시작일자
            "fid_input_date_2": end_date,   # 조회 종료일자
            "fid_period_div_code": "D",     # 일봉
            "fid_org_adj_prc": "1"          # 수정주가 반영
        }

        res = requests.get(url, headers=headers, params=params)
        res.raise_for_status()
        data = res.json()["output2"]

        records = []
        for d in data:
            records.append((
                stock_code,
                d["stck_bsop_date"],
                d["stck_oprc"],
                d["stck_hgpr"],
                d["stck_lwpr"],
                d["stck_clpr"],
                d["acml_vol"],
                d["acml_tr_pbmn"],
                d["prdy_vrss"]
            ))

        return records
