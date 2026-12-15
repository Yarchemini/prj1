import os
from pathlib import Path
import pandas as pd


class DataSanitizer:
    """Модуль импорта и очистки сырых финансовых реестров."""

    @staticmethod
    def generate_mock_registry(path: str = "data/bank_registry.csv") -> None:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        if os.path.exists(path):
            return

        records = [
            {
                "date": "2026-12-01 09:30:00",
                "amount": -2500.0,
                "type": "Переводы",
                "details": "СБП +7(916)555-44-33 Олег К.",
            },
            {
                "date": "2026-12-02 19:15:00",
                "amount": -18500.0,
                "type": "Переводы",
                "details": "Крупный перевод 89031112233",
            },
            {
                "date": "2026-12-04 13:10:00",
                "amount": -1200.0,
                "type": "Кафе",
                "details": "Бизнес-ланч",
            },
            {
                "date": "2026-12-06 15:40:00",
                "amount": -8900.0,
                "type": "Одежда",
                "details": "Торговый центр",
            },
            {
                "date": "2026-12-07 20:05:00",
                "amount": -3400.0,
                "type": "Развлечения",
                "details": "Кинотеатр",
            },
            {
                "date": "2026-12-10 11:00:00",
                "amount": 120000.0,
                "type": "Зачисление",
                "details": "Аванс по договору",
            },
        ]
        pd.DataFrame(records).to_csv(path, index=False)

    def load_and_clean(self, path: str) -> pd.DataFrame:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Реестр не найден: {path}")

        df = pd.read_csv(path) if path.endswith(".csv") else pd.read_excel(path)
        df = df.dropna(subset=["date", "amount"]).copy()
        df["date"] = pd.to_datetime(df["date"])
        df["amount"] = pd.to_numeric(df["amount"])
        return df
