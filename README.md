# Velib bike counter

This was a Kaggle challenge to which I took part during my first year in the DSB MSc&T. The Kaggle challenge is available here : [Kaggle challenge](https://www.kaggle.com/competitions/mdsb-2023/overview).

My goal here is to clean the project, document it properly on Git with tests and the associated Ci process. Then, I have to make it as a Streamlit app and then containerize that app.

### Download the data

Data has been downloaded from Kaggle, and a sample has been put into the `sample_data` folder.

The data is also available for free on the Ville de Paris website (https://opendata.paris.fr/pages/catalogue/?disjunctive.theme&disjunctive.publisher&sort=modified). 

### Requirements

Install the dependencies with the following command-line:

```bash
pip install -r requirements.txt -U
```

### Introduction

The dataset was collected with cyclist counters installed by Paris city council in multiple locations. It contains hourly information about cyclist traffic, as well as the following features,
 - counter name
 - counter site name
 - date
 - counter installation date
 - latitude and longitude
