from dotenv import load_dotenv
import os
import argparse
import requests

load_dotenv()
api_key = os.getenv("API_KEY")

def get_exchange_rates(api_key, base_currency):
    url = f'https://v6.exchangerate-api.com/v6/{api_key}/latest/{base_currency}'
    try:
        response = requests.get(url)
        response.raise_for_status()
        conversion_rates = response.json()["conversion_rates"]
        return conversion_rates
    except requests.exceptions.HTTPError as e:
        print(f"Ошибка HTTP: {e}")
        print("Проверьте правильность кода валюты или API-ключа.")
        exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: {e}")
        exit(1)

def convert_amount(amount, rates, target_currency):
    try:
        target_rate = rates[target_currency]
        return amount * target_rate
    except KeyError:
        print(f"Ошибка: валюта '{target_currency}' не найдена в списке курсов.")
        exit(1)
def main():
    parser = argparse.ArgumentParser(description="Конвертер валют")
    parser.add_argument("--base", default="RUB", help="Базовая валюта (по умолчанию RUB)")
    parser.add_argument("--target", default="USD", help="Целевая валюта (по умолчанию USD)")
    parser.add_argument("--amount", type=float, default=1000, help="Сумма (по умолчанию 1000)")

    args = parser.parse_args()
    base_currency = args.base.upper()
    target_currency = args.target.upper()
    amount = args.amount

    rates = get_exchange_rates(api_key, base_currency)
    converted = convert_amount(amount, rates, target_currency)

    print(rates[target_currency])
    print(f"Конвертированная сумма: {converted} {target_currency}")

if __name__ == "__main__":
    main()