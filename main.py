import yfinance as yf
import requests
import pandas as pd

# Define stock tickers for B3 (Brazil), NYSE (USA), and LSE (UK)
stocks = {
    "B3": ["PETR4.SA", "VALE3.SA", "ITUB4.SA"],  # Petrobras, Vale, Itaú
    "NYSE": ["AAPL", "MSFT", "TSLA"],            # Apple, Microsoft, Tesla
    "LSE": ["HSBA.L", "RIO.L", "BP.L"]           # HSBC, Rio Tinto, BP
}

# Função para buscar dados das ações
def get_stock_data(tickers):
    data = []
    for ticker in tickers:
        stock = yf.Ticker(ticker)
        info = stock.info
        data.append({
            "Ticker": ticker,
            "Price": info.get("currentPrice"),
            "Dividend Yield": info.get("dividendYield"),
            "P/L Ratio": info.get("trailingPE"),
            "ROE": info.get("returnOnEquity"),
            "ROI": info.get("returnOnInvestment")
        })
    return data

# Buscar dados de ações para todos os mercados
all_stock_data = []
for market, tickers in stocks.items():
    stock_data = get_stock_data(tickers)
    for entry in stock_data:
        entry["Market"] = market
    all_stock_data.extend(stock_data)

# Converter para DataFrame e exibir
df = pd.DataFrame(all_stock_data)
print(df)

# Substitua isso pela sua chave da NewsAPI
NEWS_API_KEY = "your_news_api_key_here"

# Função para buscar notícias do mercado financeiro
def get_stock_news():
    url = f"https://newsapi.org/v2/everything?q=stock+market&language=en&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    if response.status_code == 200:
        articles = response.json().get("articles", [])
        return [{"title": a["title"], "source": a["source"]["name"], "url": a["url"]} for a in articles[:5]]
    return []

# Buscar e exibir notícias
news = get_stock_news()
for article in news:
    print(f"{article['title']} - {article['source']} ({article['url']})")
# Salvar os dados das ações em um arquivo CSV
df.to_csv("dados_acoes.csv", index=False)
print("Dados salvos em 'dados_acoes.csv'")