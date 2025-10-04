-- 데이터베이스 및 테이블 생성 스크립트
CREATE DATABASE IF NOT EXISTS daily_stock;
USE daily_stock;

-- KOSPI 기업 리스트 테이블
CREATE TABLE IF NOT EXISTS kospi (
    stock_code VARCHAR(10) NOT NULL PRIMARY KEY,
    stock_name VARCHAR(50) NOT NULL
);

-- 주가 데이터 테이블
CREATE TABLE IF NOT EXISTS daily_stock_prices (
    stock_code VARCHAR(10) NOT NULL,      -- 종목 단축 코드
    stck_bsop_date DATE NOT NULL,             -- 영업일
    stck_oprc FLOAT,                           -- 시가
    stck_hgpr FLOAT,                           -- 최고가
    stck_lwpr FLOAT,                           -- 최저가
    stck_clpr FLOAT,                           -- 종가
    acml_vol BIGINT,                            -- 누적 거래량
    acml_tr_pbmn BIGINT,                        -- 누적 거래 대금
    prdy_vrss FLOAT,                            -- 전일 대비
    PRIMARY KEY (stock_code, stck_bsop_date)
);