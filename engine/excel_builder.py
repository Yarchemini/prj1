from typing import Dict
import pandas as pd


class ReportBuilder:
    """Сборщик сводной аналитики и мультивалютного Excel-отчета."""

    def build_analytics(self, df: pd.DataFrame, rates: Dict[str, float]) -> pd.DataFrame:
        spent = df[df["amount"] < 0].copy()
        spent["abs_rub"] = spent["amount"].abs()
        spent["period"] = spent["date"].dt.day_of_week.apply(
            lambda d: "Выходные" if d >= 5 else "Будни"
        )

        summary = spent.groupby("period", as_index=False)["abs_rub"].agg(
            Средние_траты_RUB="mean",
            Общие_траты_RUB="sum",
            Операций="count"
        )
        summary["Общие_траты_USD"] = (summary["Общие_траты_RUB"] / rates["USD"]).round(2)
        return pd.DataFrame(summary).round(2)

    def save_excel(
        self,
        filepath: str,
        analytics: pd.DataFrame,
        audit_df: pd.DataFrame,
        rates: Dict[str, float]
    ) -> None:
        fx_table = pd.DataFrame(list(rates.items()), columns=["Код валюты", "Курс ЦБ"])
        with pd.ExcelWriter(filepath, engine="openpyxl") as writer:
            analytics.to_excel(writer, sheet_name="Финансовый срез", index=False)
            audit_df.to_excel(writer, sheet_name="Аудит переводов", index=False)
            fx_table.to_excel(writer, sheet_name="Валютные котировки", index=False)
