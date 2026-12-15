import pandas as pd
from engine.audit import TransactionAuditor
from engine.excel_builder import ReportBuilder


def test_auditor_finds_phone_and_large_transfer() -> None:
    df = pd.DataFrame({
        "amount": [-15000.0, -500.0],
        "type": ["Переводы", "Переводы"],
        "details": ["Перевод +7(999)888-77-66", "Мелкий перевод"]
    })
    auditor = TransactionAuditor()
    res = auditor.find_suspicious_transfers(df, threshold=10000.0)
    assert len(res) == 2
    assert res.iloc[0]["phone"] == "+7(999)888-77-66"
    assert bool(res.iloc[0]["is_large"]) is True


def test_report_builder_usd_conversion() -> None:
    df = pd.DataFrame({
        "date": pd.to_datetime(["2026-12-01", "2026-12-06"]),
        "amount": [-9500.0, -9500.0]
    })
    builder = ReportBuilder()
    res = builder.build_analytics(df, {"USD": 95.0})
    assert "Общие_траты_USD" in res.columns
    assert res["Общие_траты_USD"].sum() == 200.0
