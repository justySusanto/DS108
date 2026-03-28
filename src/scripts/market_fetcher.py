import yfinance as yf
import pandas as pd
import logging
import os

class MarketFetcher:
    def __init__(self, ticker, start_date, end_date):
        self.ticker = ticker
        self.start_date = start_date
        self.end_date = end_date
        logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

    def fetch_data(self):
        logging.info(f"Đang tải dữ liệu chứng khoán cho mã {self.ticker}...")
        try:
            # yf.download trả về pandas DataFrame
            df = yf.download(self.ticker, start=self.start_date, end=self.end_date, progress=False)
            
            if df.empty:
                logging.error("Không có dữ liệu. Hãy kiểm tra lại mã Ticker hoặc ngày tháng.")
                return None
            
            # Đưa cột Date (đang là index) thành một cột bình thường
            df.reset_index(inplace=True)
            logging.info(f"Thành công! Lấy được {len(df)} dòng dữ liệu.")
            return df
            
        except Exception as e:
            logging.error(f"Lỗi khi gọi yfinance: {e}")
            return None

    def save_raw_data(self, df, output_path):
        if df is not None:
            # Đảm bảo thư mục tồn tại trước khi lưu
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            df.to_parquet(output_path, engine='pyarrow')
            logging.info(f"Đã lưu file Market raw tại: {output_path}")