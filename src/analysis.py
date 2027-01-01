import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

required_columns = ["age", "sex", "bmi", "children", "smoker", "region", "charges"]

age_labels = ["Under 18", "18-29", "30-39", "40-49", "50-59", "60+"]

age_bins = [0, 18, 30, 40, 50, 60, float("inf")]

numeric_columns = ["age", "bmi", "children", "charges"]

valid_categories = {
    "sex" : ["female", "male"],
    "smoker" : ["no", "yes"],
    "region" : ["northeast", "northwest", "southeast", "southwest"]
}
bmi_bins = [0, 18.5, 25, 30, float('inf')]

bmi_labels = ["Underweight", "Healthy", "Overweight", "Obese"]


#Extract data - read csv into a DataFrame
def load_csv(path):
# Read csv file into a DataFrame
    return pd.read_csv(path)

raw_df = load_csv("data/raw/insurance.csv")


#Inspect - display sample data, shape, dtypes, nulls, duplicates and categories
def inspect_data(df):
    print(f"Summary of DataFrame:")
    df.info()
    print()
    print(f"Number of rows:\n{df.shape[0]}\n")
    print(f"Number of columns:\n{df.shape[1]}\n")
    print(f"First 5 rows:\n{df.head()}\n")
    print(f"Last 5 rows:\n{df.tail()}\n")
    print(f"Data types:\n{df.dtypes}\n")
    print(f"Missing values:\n{df.isna().sum()}\n")
    print(f"Summary statistics:\n{df.describe().round(2)}\n")
    print(f"Duplicate count: {df.duplicated().sum()}\n")
    print(f"Duplicates:\n{df[df.duplicated(keep=False)]}\n")
    print(f"Display unique categorical values to identify inconsistencies before data cleaning")
    for col in ["sex", "smoker", "region"]:
        print(f"{col}: --> {df[col].unique().tolist()}")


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
    # Retain duplicate rows as there is no unique patient identifier
    # to confirm whether matching records represent the same individual.
    return clean

clean_df = clean_data(raw_df)


#Create a list of Boolean flags
def validate_data_enhanced(df):
    # Deep copy to prevent Side effects
    df_check = df.copy(deep=True)
    flags = pd.DataFrame(index=df_check.index)

    # 1. Null/Missing Check across any required columns
    flags["missing_values"] = df_check[required_columns].isnull().any(axis=1)

    # 2. Age Validation: 
    # Validate age independently of age band boundaries
    # Flag missing, negative or non-whole-number ages
    flags["invalid_age"] = (df_check["age"].isna() | (df_check["age"] < 0) | (df_check["age"] % 1 != 0))

    # 3. BMI Validation: BMI must be numeric and positive
    flags["invalid_bmi"] = ~(df_check["bmi"] > 0) | df_check["bmi"].isnull()

    # 4. Children Validation: Count must be non-negative integer
    flags["invalid_children"] = ~(df_check["children"] >= 0) | (df_check["children"] % 1 != 0) | df_check["children"].isnull()

    # 5. Charges Validation: Must be a non-negative number
    flags["invalid_charges"] = ~(df_check["charges"] >= 0) | df_check["charges"].isnull()

    # 6. Categorical Validations dynamically checking against defined `valid_categories`
    for col, categories in valid_categories.items():
        flags[f"invalid_{col}"] = ~df_check[col].isin(categories)

    return flags

# Run the enhanced validation
enhanced_flags = validate_data_enhanced(clean_df)

# Print a neat summary of anomalies found
print("--- Validation Summary (Number of Anomalies Found) ---")
print(enhanced_flags.sum())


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

featured_df = create_features(clean_df)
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


def identify_outliers(df, numeric_columns):

    outliers = {}

    for col in numeric_columns:

        # Calculate quartiles
        Q1 = np.nanpercentile(df[col], 25)
        Q3 = np.nanpercentile(df[col], 75)

        # Calculate interquartile range
        IQR = Q3 - Q1

        # Calculate lower and upper boundaries
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        # Identify potential outliers
        outlier_rows = df[
            (df[col] < lower) | (df[col] > upper)
        ]

        # Store results for each column
        outliers[col] = {
            "Q1": Q1,
            "Q3": Q3,
            "IQR": IQR,
            "lower_bound": lower,
            "upper_bound": upper,
            "count": len(outlier_rows),
            "rows": outlier_rows
        }

    return outliers


#calculate summary statistics for the entire dataset and return a DataFrame - descriptive analysis
def summarise_values(df):
    descriptive_stats = df.describe()

    return descriptive_stats

summary_stats = summarise_values(final_df)


#calculate statistics and record counts by categorical group, return DataFrame - comparitive analysis
#calculate summary statistics and record counts by categorical group
#calculate summary statistics and record counts by categorical group
def summarise_by_group(df, group_col, value_col):
    return(#return the grouped summary as a new DataFrame
        df.groupby(group_col)[value_col]
        .agg(
            count = "size",
            mean = "mean",
            median = "median",
            std = "std", 
        )
        .reset_index() #convert the grouped index back into a regular column
    )


#select records based on specified criteria, return a DataFrame - filtering and subsetting - Data selection
def filter_data(df, filters):

    filtered = df.copy()

    for col, selected in filters.items():
        filtered = filtered[filtered[col].isin(selected)]

    return filtered


#Histogram of charges - visualisation
def plot_distribution(df, value_col):
    fig, ax = plt.subplots()
    ax.hist(df[value_col], bins=5, edgecolor="black")
    ax.set_title(f"Distribution of {value_col}")
    ax.set_xlabel(value_col)
    ax.set_ylabel("Frequency")
    fig.tight_layout()
    return fig
#notebook call
fig = plot_distribution(clean_df, "charges")
plt.show()


#compare charge distributions across groups - visualisation
def plot_group_box(df, group_col, value_col):
    fig, ax = plt.subplots()
    values, labels = [], []
    
    for name, group in df.groupby(group_col):
        labels.append(name)
        values.append(group[value_col])

    ax.boxplot(values)
    ax.set_xticks(range(1, len(labels) + 1),
                  labels= labels)
    ax.set_title(f"Cost distribution by {group_col}")

    ax.set_xlabel(group_col)    
    ax.set_ylabel("charges (£)")
    fig.tight_layout()
    return fig


#ccompare mean or median charges across groups - visualisation
def plot_group_bar(df, group_col, value_col, statistic="median"):
    summary = df.groupby(group_col)[value_col].agg(statistic)

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(summary.index, summary.values)

    ax.set_title(f"{statistic.title()} {value_col} by {group_col}")

    ax.set_xlabel(group_col)

    ax.set_ylabel(value_col)

    fig.tight_layout()

    return fig


#Scatter plot showing age or BMI against charges, colour by smoking status - visualisation
def plot_relationship(df, x_col, y_col, group_col):

    fig, ax = plt.subplots()

    for name, group in df.groupby(group_col):

        ax.scatter(group[x_col], group[y_col],
                   label=name, alpha=0.65)

    ax.set_title(f"{x_col} vs {y_col} by {group_col}")

    ax.set_xlabel(x_col)

    ax.set_ylabel(y_col)

    ax.legend(title=group_col)

    fig.tight_layout()

    return fig




