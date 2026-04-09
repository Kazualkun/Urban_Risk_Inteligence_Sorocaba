import pandas as pd


def load_data():
    return pd.read_csv("data/raw/weather.csv")


def create_time_features(df):
    df["datetime"] = pd.to_datetime(df["datetime"])
    df = df.sort_values("datetime")

    df["hour"] = df["datetime"].dt.hour
    df["day"] = df["datetime"].dt.day

    return df


def create_rain_features(df):
    df = df.sort_values("datetime")

    # 🔥 reset por dia
    df["rain_3h"] = (
        df.groupby(df["datetime"].dt.date)["rain"]

        .rolling(window=6, min_periods=1)
        .sum()
        .reset_index(level=0, drop=True)
    )

    return df


def create_label(df):
    def define_risk(row):
        if row["rain_3h"] > 20:
            return 1
        elif row["rain_3h"] > 12 and row["humidity"] > 85:
            return 1
        else:
            return 0

    df["flood_risk"] = df.apply(define_risk, axis=1)
    return df


def save_data(df):
    df.to_csv("data/processed/data.csv", index=False)


if __name__ == "__main__":
    df = load_data()

    df = create_time_features(df)
    df = create_rain_features(df)
    df = create_label(df)
    
    df = df.dropna()

    save_data(df)

    print("Feature engineering concluído!")