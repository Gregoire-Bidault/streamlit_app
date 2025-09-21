import pandas as pd

from utils import (
    _merge_external_data,
    _column_rename,
    _add_construction_work,
    _confinement_and_couvre_feu,
    _process_datetime_features
)



def get_and_process_data():
    data = pd.read_parquet("data/train.parquet")
    data = _merge_external_data(data)
    data = _column_rename(data)
    data = _process_datetime_features(data)

    data = _add_construction_work(data)
    data = _confinement_and_couvre_feu(data)

    X = data.drop(columns=["log_bike_count", "bike_count"])
    y = data["log_bike_count"]

    return data, X, y

if __name__ == "__main__":
    data, X, y = get_and_process_data()
    data.to_parquet("data/processed_data.parquet")