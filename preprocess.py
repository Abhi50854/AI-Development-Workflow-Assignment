# preprocess.py
# Handles cleaning, encoding, and scaling.

import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def preprocess_data(df: pd.DataFrame, target_column: str):
    # 1. Drop duplicates
    df = df.drop_duplicates()

    # 2. Separate features and target
    y = df[target_column]
    X = df.drop(columns=[target_column])

    # 3. Handle missing values
    X = X.fillna(X.mean(numeric_only=True))

    # 4. Split numeric and categorical
    numeric_cols = X.select_dtypes(include=['int64', 'float64']).columns
    cat_cols = X.select_dtypes(include=['object']).columns

    # 5. Scale numeric data
    scaler = StandardScaler()
    X[numeric_cols] = scaler.fit_transform(X[numeric_cols])

    # 6. Encode categorical data
    if len(cat_cols) > 0:
        encoder = OneHotEncoder(handle_unknown='ignore', sparse_output=False)
        encoded_df = pd.DataFrame(
            encoder.fit_transform(X[cat_cols])
        )
        encoded_df.index = X.index
        X = pd.concat([X[numeric_cols], encoded_df], axis=1)

    return X, y
