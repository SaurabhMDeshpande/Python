import requests
API_Key = "UV65GJ16ENJVN0QY" # get api key
api_url = "https://www.alphavantage.co/"  #find base url
symbol = "IBM" #find symbol
query = f"query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_Key}" 
print(f'API URL: {api_url}{query}')


def get_stock_market_data(symbol):
   
   response = requests.get(url=api_url + query)
   print(f'Status Code: {response.status_code}')

   for key, value in response.json().items():
       if key == "Time Series (Daily)":
              print(f'Key: {key} Value: {value}') #to get the value of the key in the dictonary

symbol = input("Enter stock symbol: (AMZN, AAPL, MSFT, GOOGL, TSLA): ")
get_stock_market_data(symbol);