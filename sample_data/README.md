** The Sample Data

The sample data is the data for the Velib Counter Station 'Totem 73 boulevard de Sébastopol S-N'

To reproduce this sample data run :
```bash
data = pd.read_parquet(Path("data") / "train.parquet")
mask = (data["counter_name"] == "Totem 73 boulevard de Sébastopol S-N")
sample_data = data[mask]
```