import requests
import pandas as pd
import time
import logging
import os

class WeatherFetcher:
    def __init__(self, lat, lon, start_date, end_date):
        self.lat = lat
        self.lon = lon
        self.start_date = start_date
        self.end_date = end_date
        self.base_url = "https://archive-api.open-meteo.com/v1/archive"
        logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

    def fetch_data(self, retries=3, delay=2):
        params = {
            "latitude": self.lat,
            "longitude": self.lon,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"],
            "timezone": "UTC"
        }

        for attempt in range(retries):
            try:
                logging.info(f"Đang gọi Open-Meteo API (Lần thử {attempt + 1}/{retries})...")
                response = requests.get(self.base_url, params=params, timeout=15)
                response.raise_for_status() # Phát hiện ngay nếu server báo lỗi 4xx, 5xx
                
                data = response.json()
                daily_data = data['daily']
                
                # Gom JSON thành Pandas DataFrame
                df = pd.DataFrame({
                    'Date': pd.to_datetime(daily_data['time']),
                    'Temp_Max_C': daily_data['temperature_2m_max'],
                    'Temp_Min_C': daily_data['temperature_2m_min'],
                    'Precipitation_mm': daily_data['precipitation_sum']
                })
                
                logging.info(f"Thành công! Lấy được {len(df)} dòng dữ liệu thời tiết.")
                return df

            except requests.exceptions.RequestException as e:
                logging.warning(f"Lỗi mạng: {e}. Đang thử lại sau {delay}s...")
                time.sleep(delay)
                
        logging.error("Thất bại sau nhiều lần thử kết nối.")
        return None

    def save_raw_data(self, df, output_path):
        if df is not None:
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            df.to_parquet(output_path, engine='pyarrow')
            logging.info(f"Đã lưu file Weather raw tại: {output_path}")