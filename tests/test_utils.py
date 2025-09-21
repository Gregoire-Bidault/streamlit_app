import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent)) 

import pandas as pd
import numpy as np
import pytest
from unittest.mock import patch

from utils import (
    fill_closest_value_all_columns,
    _column_rename,
    _process_datetime_features,
    _add_construction_work,
    _confinement_and_couvre_feu
)


def test_fill_closest_value_all_columns():
    df = pd.DataFrame({
        "a": [1, np.nan, 3, np.nan],
        "b": [10.0, 20.0, np.nan, 40.0],
        "c": ["x", "y", None, "z"]
    })

    filled_df = fill_closest_value_all_columns(df)

    assert filled_df["c"].equals(df["c"])

    assert not filled_df["a"].isna().any()
    assert not filled_df["b"].isna().any()

    assert pd.api.types.is_numeric_dtype(filled_df["a"])
    assert pd.api.types.is_numeric_dtype(filled_df["b"])


def test_column_rename():
    df = pd.DataFrame({
        "numer_sta": [1, 2],
        "t": [15.0, 20.0],
        "ff": [3.5, 4.0],
        "other_col": [100, 200]
    })

    renamed = _column_rename(df)

    assert "Station_Number" in renamed.columns
    assert "Air_Temperature_(°C)" in renamed.columns
    assert "Wind_Speed_(m/s)" in renamed.columns

    assert "other_col" in renamed.columns

    assert renamed["Station_Number"].tolist() == [1, 2]
    assert renamed["Air_Temperature_(°C)"].tolist() == [15.0, 20.0]
    assert renamed["Wind_Speed_(m/s)"].tolist() == [3.5, 4.0]


def test_process_datetime_features_basic():
    df = pd.DataFrame({
        "date": ["2020-01-01 00:00:00", "2020-01-04 15:30:00"]
    })

    with patch("utils.SchoolHolidayDates") as mock_school, \
        patch("utils.JoursFeries") as mock_public:

        instance_school = mock_school.return_value
        instance_school.is_holiday_for_zone.return_value = False

        instance_public = mock_public.return_value
        instance_public.is_bank_holiday.return_value = False

        processed = _process_datetime_features(df)

    for col in ["year", "month", "weekday", "day", "hour", "is_weekend", 
                "is_school_holiday", "is_public_holiday"]:
        assert col in processed.columns

    assert processed.loc[0, "year"] == 2020
    assert processed.loc[0, "month"] == 1
    assert processed.loc[0, "weekday"] == 2
    assert processed.loc[0, "is_weekend"] == 0

    assert processed.loc[1, "is_weekend"] == 1


def test_add_construction_work_basic():
    df = pd.DataFrame({
        "date": pd.to_datetime([
            "2021-01-26",
            "2021-04-10",
            "2021-03-14",
            "2021-05-01"
        ]),
        "counter_name": [
            "152 boulevard du Montparnasse O-E",
            "20 Avenue de Clichy NO-SE",
            "Voie Georges Pompidou NE-SO",
            "20 Avenue de Clichy SE-NO"
        ],
        "log_bike_count": [5, 10, 15, 20]
    })

    processed = _add_construction_work(df.copy())

    assert "road_work" in processed.columns

    assert processed.loc[0, "road_work"] == 1
    assert processed.loc[1, "road_work"] == 1
    assert processed.loc[2, "road_work"] == 1
    assert processed.loc[3, "road_work"] == 1

    assert all(processed.loc[:, "log_bike_count"] == 0)


def test_confinement_and_couvre_feu_basic():
    df = pd.DataFrame({
        "date": pd.to_datetime([
            "2020-10-16 20:00:00",
            "2020-10-18 21:30:00",
            "2020-11-01 10:00:00",
            "2021-04-10 12:00:00",
            "2021-06-10 23:30:00",
            "2021-07-01 12:00:00" 
        ])
    })

    processed = _confinement_and_couvre_feu(df.copy())

    assert "confinement" in processed.columns
    assert "couvre_feu" in processed.columns

    assert processed.loc[0, "confinement"] == 0
    assert processed.loc[2, "confinement"] == 1
    assert processed.loc[3, "confinement"] == 1

    assert processed.loc[0, "couvre_feu"] == 0
    assert processed.loc[1, "couvre_feu"] == 1
    assert processed.loc[5, "couvre_feu"] == 0
    assert processed.loc[4, "couvre_feu"] == 1
