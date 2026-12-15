from typing import Dict
import requests


class CurrencyService:
    """Клиент для получения курсов валют и пересчета сумм."""

    API_ENDPOINT = "https://cbr-xml-daily.ru/daily_json.js"

    def fetch_rates(self) -> Dict[str, float]:
        try:
            resp = requests.get(self.API_ENDPOINT, timeout=5)
            resp.raise_for_status()
            valutes = resp.json().get("Valute", {})
            return {
                "USD": float(valutes["USD"]["Value"]),
                "EUR": float(valutes["EUR"]["Value"]),
                "CNY": float(valutes["CNY"]["Value"]),
            }
        except Exception:
            return {"USD": 95.0, "EUR": 102.0, "CNY": 13.0}
