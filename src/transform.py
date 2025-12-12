import pandas as pd

# expected columns for validation
EXPECTED_COLS = {'order_id','product','quantity','price','order_date'}

def validate_schema(df):
    missing = EXPECTED_COLS - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    return True

def transform_data(df):
    # validate schema first
    validate_schema(df)

    # Remove any missing rows
    df = df.dropna()

    # Convert date column (ensure YYYY-MM-DD format in CSV)
    df['order_date'] = pd.to_datetime(df['order_date'])

    # Add total amount column
    df['total_amount'] = df['quantity'] * df['price']

    # Create daily summary
    daily_summary = df.groupby(df['order_date'].dt.date)['total_amount'].sum().reset_index()
    daily_summary.columns = ['order_date', 'total_amount']

    print("Transformation complete!")
    print(daily_summary)

    return df, daily_summary