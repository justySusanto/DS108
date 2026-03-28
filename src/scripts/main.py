from market_fetcher import MarketFetcher
from weather_fetcher import WeatherFetcher
import os

def main():
    # 1. Định nghĩa các biến số mục tiêu (Cấu hình Pipeline)
    TICKER = "KC=F"       # Mã hợp đồng tương lai Cà phê Arabica
    LAT = -18.5122        # Vĩ độ vùng Minas Gerais, Brazil
    LON = -44.5550        # Kinh độ vùng Minas Gerais, Brazil
    START_DATE = "2018-01-01"
    END_DATE = "2023-12-31"

    # 2. Đường dẫn lưu trữ (Sử dụng đường dẫn tương đối)
    # Vì mình chạy file main.py ở thư mục gốc nên đường dẫn sẽ đi vào data/raw/
    MARKET_OUTPUT = "data/raw/raw_market_arabica.parquet"
    WEATHER_OUTPUT = "data/raw/raw_weather_minas_gerais.parquet"

    print("="*50)
    print("KHỞI ĐỘNG PIPELINE THU THẬP DỮ LIỆU ĐA NGUỒN")
    print("="*50)

    # 3. Kích hoạt thu thập dữ liệu thị trường
    market_bot = MarketFetcher(TICKER, START_DATE, END_DATE)
    market_df = market_bot.fetch_data()
    market_bot.save_raw_data(market_df, MARKET_OUTPUT)

    print("-" * 50)

    # 4. Kích hoạt thu thập dữ liệu thời tiết
    weather_bot = WeatherFetcher(LAT, LON, START_DATE, END_DATE)
    weather_df = weather_bot.fetch_data()
    weather_bot.save_raw_data(weather_df, WEATHER_OUTPUT)

    print("="*50)
    print("HOÀN TẤT GIAI ĐOẠN 2! Hãy kiểm tra thư mục data/raw/")

if __name__ == "__main__":
    main()