import pandas as pd


def clean_headers(df):
    # Remove extra spaces & make headers lowercase
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


def trim_spaces(df):
    # Remove spaces from all string values
    for col in df.select_dtypes(include="object"):
        df[col] = df[col].str.strip()
    return df


def fix_dates(df, column_name):
    # Convert date column to standard YYYY-MM-DD
    df[column_name] = pd.to_datetime(
        df[column_name],
        errors="coerce",
        dayfirst=True
    )
    return df


def remove_duplicates(df):
    # Remove duplicate rows
    return df.drop_duplicates()


def main():
    # Read messy CSV
    df = pd.read_csv("messy_data.csv")

    # Clean data step by step
    df = clean_headers(df)
    df = trim_spaces(df)
    df = fix_dates(df, "date_of_birth")
    df = remove_duplicates(df)

    # Save cleaned CSV
    df.to_csv("cleaned_data.csv", index=False)

    print("✅ CSV cleaned successfully!")


if __name__ == "__main__":
    main()

