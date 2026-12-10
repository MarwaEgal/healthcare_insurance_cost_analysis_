import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

required_columns = ["age", "sex", "bmi", "children", "smoker", "region", "charges"]

age_labels = ["18-29", "30-39", "40-49", "50-59", "60+"]

age_bins = [18, 30, 40, 50, 60, 100, float("inf")]

numeric_columns = ["age", "bmi", "children", "charges"]

valid_categories = {
    "sex" : ["female", "male"],
    "smoker" : ["no", "yes"],
    "region" : ["northeast", "northwest", "southeast", "southwest"]
}
bmi_bins = [0, 18.5, 25, 30, 100]

bmi_labels = ["Underweight", "Healthy", "Overweight", "Obese"]

#Extract data - read csv into a DataFrame
def load_csv(path):
# Read csv file into a DataFrame
    return pd.read_csv(path)

raw_df = load_csv("data/raw/insurance.csv")

#Inspect - display sample data, shape, dtypes, nulls, duplicates and categories
def inspect_data(df):
    print(f"Number of rows:\n{df.shape[0]}\n")
    print(f"Number of columns:\n{df.shape[1]}\n")
    print(f"First 5 rows:\n{df.head()}\n")
    print(f"Last 5 rows:\n{df.tail()}\n")
    print(f"Data types:\n{df.dtypes}\n")
    print(f"Missing values:\n{df.isna().sum()}\n")
    print(f"Summary statistics:\n{df.describe()}:.2f\n")
    print(f"Duplicate count: {df.duplicated().sum()}\n")
    print(f"Duplicates:\n{df[df.duplicated(keep=False)]}\n")
    for col in ["sex", "smoker", "region"]:
        print(col, df[col].unique())

inspect_data(raw_df)


#Transform - on a copy, check for duplicates, standardise and convert to numeric
def clean_data(df):
    #create a deep copy
    clean = df.copy(deep=True)
    #standardise column names
    clean.columns = clean.columns.str.strip().str.lower()
    #standardise categorical columns
    for col in valid_categories:
        clean[col] = clean[col].str.strip().str.lower()
    #standardise numerical columns
    for col in numeric_columns:
        clean[col] = pd.to_numeric(clean[col], errors="coerce")
    #drop duplicates    
    clean = clean.drop_duplicates() #state reason for dropping duplicates
    
    return clean

cleaned_df = clean_data(raw_df)

print(cleaned_df)

print(f"remaining duplicates: {cleaned_df.duplicated().sum()}")


#Create a DataFrame of Boolean flags
def validate_data(df): 
    df = cleaned_df.copy(deep=True)

    flags = pd.DataFrame(index=df.index)
    #age must be int, between 18 and 100 not 0
    flags["invalid_age"] = ~df.age.between(18,100) | (df.age % 1 != 0)

    #bmi must be > 0 | large numbers reviewed rather than rejected
    flags["invalid_bmi"] = ~(df.bmi > 0)

    #children must be int, greater than 0
    flags["invalid_children"] = ~(df.children >= 0) | (df.children % 1 != 0)

    #charges must be >= 0, not missing
    flags["invalid_charges"] = ~(df.charges >= 0)

    #sex must be either male of female
    flags["invalid_sex"] = ~df.sex.isin(valid_categories["sex"])

    #smoker must be either yes or no
    flags["invalid_smoker"] = ~df.smoker.isin(valid_categories["smoker"])

    #region must be in 1 of the 4 regions
    flags["invalid_region"] = ~df.region.isin(valid_categories["region"])

    return flags

flags = validate_data(cleaned_df)
flags


#Feature Engineering - create new features, e.g. age group, bmi category, smoker status.
def create_features(df):
    df = df.copy(deep=True)

    df["age_band"] = pd.cut(df["age"],
                            bins = age_bins,
                            labels = age_labels,
                            right = False #eg 29 belongs 18-29, 30 belongs 30-39
    )

    df["bmi_category"] = pd.cut(df["bmi"],
                                bins = bmi_bins,
                                labels = bmi_labels,
                                right = False
    )
    df["smoker_status"] = df["smoker"].map({
                        "yes": "smoker",
                        "no": "non-smoker"
    })
    if df["age_band"].isna().any():
        raise ValueError("Age band contains NaN values. Check age bins and age labels.")
    if df["bmi_category"].isna().any():
        raise ValueError("BMI category contains NaN values. Check BMI bins and BMI labels.")
    if df["smoker_status"].isna().any():
        raise ValueError("Smoker status contains NaN values. Check smoker values.")
    
    #reset row numbering
    df = df.reset_index(drop=True)
    
    return df

featured_df = create_features(cleaned_df)
featured_df.head() 

#Save cleaned CSV to a new file and reload it into a DataFrame and verify integrity - load stage of etl
def save_and_reload(df, output_path):

    #establish storage location
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    #save DataFrame to CSV - save processed dataset to csv for future use
    df.to_csv(output_path, index=False) # index=False prevents pandas index becoming an additional CSV column
    #reload saved dataset
    reloaded_df = pd.read_csv(output_path)

    #validate that the reloaded DataFrame is identical to the original DataFrame
    if df.shape != reloaded_df.shape:
        raise ValueError("DataFram shape does not match")

    #verify data values
    pd.testing.assert_frame_equal(
        df.reset_index(drop=True),
        reloaded_df,
        check_dtype=False,
        check_categorical=False
)

    print("Dataset sucessfully saved and verified")

    return reloaded_df

final_df = save_and_reload(
    featured_df, 
    "data/cleaned/insurance_cleaned.csv"
)

print(final_df.shape)
print(final_df.dtypes)
final_df.head()




#calculate summary statistics for the entire dataset and return a DataFrame - descriptive analysis
def summarise_values(df):



#calculate statistics and record counts by categorical group, return DataFrame - comparitive analysis
def summarise_by_group(df, group_col):
    
    
    return  

#select records based on specified criteria, return a DataFrame - filtering and subsetting - Data selection
def filter_data(df, criteria):


#Histogram of charges - visualisation
def plot_distribution(df):

#compare charge distributions across groups - visualisation
def plot_group_box(df, group_col):


#ccompare mean or median charges across groups - visualisation
def plot_group_bar():


#Scatter plot showing age or BMI against charges, colour by smoking status - visualisation
def plot_relationship():




