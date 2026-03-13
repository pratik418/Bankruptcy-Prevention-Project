import pandas as pd

def load_data(path):

    # load raw dataset
    df_raw = pd.read_excel(path)

    # split semicolon column
    df = df_raw.iloc[:,0].str.split(";", expand=True)

    df.columns = [
        "industrial_risk",
        "management_risk",
        "financial_flexibility",
        "credibility",
        "competitiveness",
        "operating_risk",
        "class"
    ]

    # convert features to numeric
    for col in df.columns[:-1]:
        df[col] = df[col].astype(float)

    # encode target
    df["class"] = df["class"].str.strip().map({
        "non-bankruptcy":0,
        "bankruptcy":1
    })

    X = df.drop("class",axis=1)
    y = df["class"]

    return X,y