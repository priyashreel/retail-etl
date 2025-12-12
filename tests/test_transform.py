import pandas as pd
import sys, os

# Add src folder to Python path
current_dir = os.path.dirname(__file__)
src_path = os.path.abspath(os.path.join(current_dir, "..", "src"))
sys.path.append(src_path)

from transform import transform_data

def test_transform_basic():
    df = pd.DataFrame({
        'order_id': [1, 2],
        'product': ['shirt', 'pant'],
        'quantity': [2, 1],
        'price': [500, 800],
        'order_date': ['2024-01-01', '2024-01-01']
    })

    clean_df, summary = transform_data(df)

    # Check column exists
    assert 'total_amount' in clean_df.columns

    # Check calculation
    assert clean_df['total_amount'].iloc[0] == 1000  # 2 × 500

    # Check summary
    assert summary['total_amount'].iloc[0] == 1800  # 1000 + 800