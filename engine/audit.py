import re
import pandas as pd


class TransactionAuditor:
    """Аудит подозрительных операций и извлечение контактов через RegEx."""

    PHONE_REGEX = re.compile(r"(?:\+7|8)[\s\-]?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}")

    def find_suspicious_transfers(self, df: pd.DataFrame, threshold: float = 10000.0) -> pd.DataFrame:
        transfers = df[df["type"].str.contains("Переводы", case=False, na=False)].copy()
        transfers["phone"] = transfers["details"].astype(str).apply(
            lambda x: m.group(0) if (m := self.PHONE_REGEX.search(x)) else "Не указан"
        )
        transfers["is_large"] = transfers["amount"].abs() >= threshold
        return transfers
