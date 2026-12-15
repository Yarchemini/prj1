from engine.audit import TransactionAuditor
from engine.excel_builder import ReportBuilder
from engine.fx_service import CurrencyService
from engine.sanitizer import DataSanitizer


def run_pipeline() -> None:
    raw_file = "data/bank_registry.csv"
    report_file = "data/fintech_core_report.xlsx"

    sanitizer = DataSanitizer()
    sanitizer.generate_mock_registry(raw_file)
    df = sanitizer.load_and_clean(raw_file)

    auditor = TransactionAuditor()
    suspicious = auditor.find_suspicious_transfers(df)

    fx = CurrencyService()
    rates = fx.fetch_rates()

    builder = ReportBuilder()
    analytics = builder.build_analytics(df, rates)
    builder.save_excel(report_file, analytics, suspicious, rates)
    print(f"Успешно! Отчет сформирован: {report_file}")


if __name__ == "__main__":
    run_pipeline()
