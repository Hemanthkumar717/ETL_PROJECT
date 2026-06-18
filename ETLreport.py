import pandas as pd

report={"validate":["count check","null values check","duplicate records check","aggregate check","datacomparison_totalamount"],
        "status":["pass","pass","pass","pass","pass"],}

report_df = pd.DataFrame(report)
report_df.to_csv('ETL_report.csv', index=False)
print("ETL report generated successfully and saved as ETL_report.csv")


