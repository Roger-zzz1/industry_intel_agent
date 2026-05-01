
from crawler import fetch_data
from cleaner import clean_data
from analyzer import analyze
from reporter import generate_report

def run_pipeline():
    raw = fetch_data()
    clean = clean_data(raw)
    insights = analyze(clean)
    report = generate_report(insights, raw)
    print(f"Report generated: {report}")

if __name__ == "__main__":
    run_pipeline()
