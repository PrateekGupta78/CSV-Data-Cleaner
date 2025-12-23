import pandas as pd
from cleaner import clean_headers, remove_duplicates


def test_clean_headers():
    df = pd.DataFrame(columns=[" Name ", "Date Of Birth"])
    df = clean_headers(df)

    assert "name" in df.columns
    assert "date_of_birth" in df.columns


def test_remove_duplicates():
    data = {
        "name": ["Rahul", "Rahul", "Ankit"],
        "city": ["Delhi", "Delhi", "Mumbai"]
    }
    df = pd.DataFrame(data)

    df = remove_duplicates(df)

    assert len(df) == 2


def test_dataframe_not_empty():
    df = pd.read_csv("messy_data.csv")
    assert not df.empty