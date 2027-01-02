# Healthcare Insurance Cost Analysis

## Project links ‡

| Resource | URL |
| --- | --- |
| **GitHub repository** | **https://github.com/MarwaEgal/healthcare_insurance_cost_analysis_** |
| **Live Streamlit dashboard** | **PASTE DEPLOYED STREAMLIT URL HERE** |

[Findings](#findings) · [Business questions](#analytical-questions) · [Setup](#setup) · [Assessment guide](#assessment-guide) · [References](#references)

## Findings

*‡ Calculated from `data/cleaned/insurance_cleaned.csv` using all 1,338 records. The source does not specify a currency. Figures refer to recorded charges.*

The overall mean was **13,270.42** and the median was **9,382.03**. For planning, the mean helps quantify the effect of high charges, while the median describes the midpoint of the distribution.

### 1. How charges differ by smoking status ‡

| Smoking status | Records | Mean | Median | Middle 50% of charges |
| --- | ---: | ---: | ---: | ---: |
| Smoker | 274 | 32,050.23 | 34,456.35 | 20,826.24 – 41,019.21 |
| Non-smoker | 1,064 | 8,434.27 | 7,345.41 | 3,986.44 – 11,362.89 |

The lower quartile for smokers exceeded the upper quartile for non-smokers. The difference therefore extends into the middle of both distributions. These figures alone cannot establish how much of the difference is attributable to smoking.

### 2. Age, BMI and charges ‡

Across all records, charges showed a stronger positive linear association with age (Pearson’s r = 0.30) than with BMI (r = 0.20). Both correlations are unadjusted. Comparing scatter plots by smoking status helps assess how much variation the overall figures conceal.

### 3. Regional comparisons ‡

| Region | Records | Mean | Median |
| --- | ---: | ---: | ---: |
| Northeast | 324 | 13,406.38 | 10,057.65 |
| Northwest | 325 | 12,417.58 | 8,965.80 |
| Southeast | 364 | 14,735.41 | 9,294.13 |
| Southwest | 325 | 12,346.94 | 8,798.59 |

The Southeast had the highest mean, while the Northeast had the highest median. The regional ranking also changed within subgroups.

- **Smoking status.** The highest mean among smokers was in the Southeast (34,845.00, 91 records). Among non-smokers it was in the Northeast (9,165.53, 257 records).
- **Age.** In the Southeast, the median ranked lowest among the four regions for ages 18–29 (2,867.12) and highest for ages 60 and over (14,474.68).

**Planning implication.** Compare regional results within age and smoking groups before deciding which differences warrant further investigation. The dataset cannot explain whether the differences reflect treatment needs, service use or prices.

### Impact of High Charges ‡

The Interquartile Range (IQR) method identified 139 potential
outliers above the upper boundary of 34,489.35, representing
approximately 10.39% of the dataset.

These observations were retained because unusually high medical
insurance charges may represent legitimate expenditure.

The mean and median are reported together because the mean is
more sensitive to extreme values, whilst the median provides
a more robust measure of typical recorded charges.

## Assessment guide

*‡ Use this guide to locate the evidence for each task.*

| Criteria | Where to look |
| --- | --- |
| 1.1 | [Applications of data analytics](#researching-the-applications-of-data-analytics) |
| 1.2 | [Business understanding](#business-understanding), [data challenges](#data-challenges) and [AI opportunities](#realistic-ai-opportunities) |
| 2.1–2.3 | [Notebook](healthcare_analysis.ipynb) for preparation, validation, code review and charts. Dashboard entry point is `app.py`. |
| 3.1–3.3 | Task 3 in the notebook for the AI log. Use the [findings](#findings) and limitations below to check the management narrative. |
| 4.1–4.2 | [Data sources and limitations](#data-sources-and-limitations), [data dictionary](docs/data_dictionary.xlsx) and [setup](#setup) |

## Introduction and project rationale

This project sets out to explore and understand how recorded medical insurance charges are associated with personal attributes and geographical regions. I will be analysing recorded charges rather than assuming that they represent insurance premiums. This is important as the dataset does not clearly distinguish the nature of the recorded charges. This presents a data interpretation limitation arising from insufficient information about the dataset and its variables.

The dataset used in this project is the [Medical Insurance Cost Dataset](https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance) from Kaggle. The dataset contains 1,338 records, with each record providing information about an individual’s age, sex, body mass index (BMI), number of children, smoking status and geographical region, alongside their recorded medical insurance charges.

The dataset shows that medical insurance charges vary considerably between individuals. The goal is to examine the raw data and uncover how personal attributes and geographical regions are associated with variations in recorded medical insurance charges. The analysis focuses on identifying patterns and associations between variables, as there is insufficient evidence to establish causation. †

**Table 1: Healthcare Insurance Dataset – Variables and Descriptions**

| Variable | Variable Description |
| --- | --- |
| age | The age of the insured individual, expressed in years, representing a demographic characteristic used to examine variations in medical insurance charges across age groups |
| sex | The recorded sex of the insured individual, categorised as male or female, enabling comparative analysis of medical insurance charges between demographic groups. |
| bmi | Body Mass Index (BMI), a standardised measure calculated from an individual's weight relative to their height (kg/m²), used to examine associations between BMI and recorded medical insurance charges. |
| children | The number of children or dependants covered under the individual's health insurance policy, providing a measure of dependant coverage. |
| smoker | The recorded smoking status of the insured individual, categorised as yes or no, representing a lifestyle characteristic relevant to the comparative analysis of medical insurance charges. |
| region | The geographical region associated with the insured individual's residence, categorised into northeast, northwest, southeast and southwest, enabling regional comparisons of recorded charges. |
| charges | The recorded monetary amount associated with an individual's medical insurance, representing the principal outcome variable against which variations, patterns and associations with other variables are examined. |

*AI acknowledgement: OpenAI ChatGPT was used to assist with drafting and refining the variable descriptions to improve clarity, consistency and readability*

## Business Understanding

Management requires a clearer understanding of the variations in recorded medical insurance charges to support expenditure planning and identify areas for further investigation.

### Problem Statement

The central business problem is that management requires clearer evidence of how personal attributes and geographical regions are associated with variations in recorded medical insurance charges. Without this information, it will be difficult to identify areas that require further investigation or understand the limitations of using historical data to support future expenditure planning.

The analytical problem is to explore the relationships between age, body mass index (BMI), smoking status, geographical region and recorded medical insurance charges, whilst taking into consideration sex and the number of children. †

### Stakeholders

The main stakeholders identified for this project are management, data analysts, data governance staff and policyholders. Each stakeholder has different requirements that need to be considered throughout the analytical process.

**Table 2: Key Stakeholders, Their Requirements and Proposed Analytical Approach**

| Stakeholders | Stakeholder requirements | How Analysis will meet stakeholder requirements |
| --- | --- | --- |
| Management | Interactive Streamlit dashboard, concise management summary and actionable insights to support expenditure planning and further investigation. | Provide interactive filters, summary statistics and visualisations to identify variations in recorded charges across different demographic and geographical groups. |
| Data Analysts | Clean and validated dataset, well-documented code, transparent analytical methodology and a reproducible data analysis workflow. | Implement reusable Python functions, documented data cleaning and validation procedures, version control through GitHub and a reproducible analytical workflow. |
| Data Governance Staff | Responsible and ethical use of data, documented data quality checks, data provenance, appropriate data protection measures and transparency regarding assumptions and limitations. | Maintain source metadata, a data dictionary and documented validation checks. Explain data limitations, licensing permissions and data handling decisions. |
| Policyholders | Responsible use of personal information, protection of privacy and fair interpretation of findings to minimise the risk of discriminatory conclusions. | Present aggregated findings, avoid identifying individuals, acknowledge potential bias and distinguish statistical associations from causal relationships. |

*‡ Source: Adapted from the Unit 1 Healthcare Insurance Summative Assessment Brief, with additional stakeholder requirements and proposed analytical approaches developed with AI assistance.*

### Analytical Objective

The objective is to prepare a clean, reliable and validated dataset using reproducible Python code. Descriptive statistics, comparative analysis and analysis of relationships between variables will be applied to examine how recorded medical insurance charges vary across personal attributes and geographical regions. The findings will support management in expenditure planning and identifying areas for further investigation.

### Analytical Questions

1. How do recorded medical insurance charge distributions differ between smokers and non-smokers?

2. What relationships are visible between age, body mass index (BMI) and recorded medical insurance charges?

3. How do mean and median medical insurance charges compare across geographical regions, including when smoking status and age groups are considered separately? †

**Table 3: Analytical Questions, Methods and Visualisation Techniques**

| Analytical Question | Analytical Method | Visualisation |
| --- | --- | --- |
| Question 1 | Descriptive statistics and distribution analysis | Histogram and boxplot |
| Question 2 | Relationship analysis | Scatter plots coloured by smoking status |
| Question 3 | Grouped statistical comparisons | Bar charts comparing mean and median charges |

*‡ OpenAI ChatGPT was used to assist with aligning the analytical questions with appropriate statistical methods and visualisation techniques.*

## Researching the Applications of Data Analytics

The application of data analytics within the healthcare insurance sector plays an important role in identifying patterns, trends and relationships between demographic characteristics, lifestyle factors and healthcare expenditure. Understanding variations in healthcare costs enables insurers to develop more effective risk management strategies, optimise resource allocation and support long-term financial sustainability (Machireddy, 2022). †

### Application 1 – Cost Comparison

A real-world example of cost comparison is demonstrated by Xu et al. (2021) in their study U.S. healthcare spending attributable to cigarette smoking in 2014. The study estimated the proportion of healthcare expenditure attributable to cigarette smoking, whilst taking into consideration socio-demographic characteristics and health-related behaviours. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/33771566/)

In this project, the charges and smoker variables will be used to calculate the mean and median recorded medical insurance charges for smokers and non-smokers. Comparing these measures will allow management to assess whether unusually high charges may be influencing the mean. This can be investigated further through outlier analysis and visualisation.

Where differences are identified, further investigation across different age bands may help establish whether these patterns are consistent across demographic groups.

A benefit of cost comparison is that it enables management to identify variations in recorded charges and determine which areas warrant further investigation. However, limited conclusions can be drawn from smoking status alone, as other factors may contribute to the differences observed between groups.

In a real-world healthcare setting, a more comprehensive cost comparison would benefit from additional information, including smoking intensity, clinical diagnoses, treatment history and the frequency of healthcare service utilisation over a specified period. ‡

### Application 2 – Population Grouping and Segmentation

A real-world example of population segmentation is demonstrated by Yan et al. (2018) in their study A systematic review of the clinical application of data-driven population segmentation analysis.

Yan et al. (2018) conducted a systematic review of 216 studies examining how data-driven segmentation techniques were applied to divide populations into smaller groups with similar healthcare characteristics. This approach can support healthcare planning, targeted interventions and resource allocation.

A simpler application of population segmentation within this project involves grouping individuals into predefined age bands and smoking categories. This will allow me to examine whether differences in median recorded charges between smokers and non-smokers are consistent across different age groups.

The analysis will also consider subgroup sizes, proportions and distributions of recorded charges. This will help management determine which age groups may require separate reporting or further investigation.

A benefit of population segmentation is that it can reveal patterns that an overall statistical summary may conceal. However, a limitation is that the choice of age boundaries can influence the patterns observed. Therefore, the analysis should explain how the age bands were defined and report the number of records within each subgroup. Smaller subgroups may also produce less reliable comparisons.

Population segmentation can be applied using different approaches, depending on the available data and analytical objectives. These include rule-based segmentation, data-driven segmentation and clinical segmentation. ‡

Rule-based grouping makes the age and smoking categories easy to reproduce. Clinical segmentation would also require information such as diagnoses, treatment history and healthcare use, which the CSV does not contain. ‡

### Application 3 – Expense Estimation and Planning

Expense estimation and planning is an application of predictive analytics that allows health insurers to use historical data to estimate future expenditure. This information enables management to make informed decisions regarding budgeting, resource allocation and long-term financial planning.

A real-world example of this application is demonstrated by the Centers for Medicare & Medicaid Services (2026) in their report Projections of National Health Expenditures and Health Insurance Enrollment: Methodology and Model Specification. The report explains how historical healthcare expenditure, health insurance enrolment and economic factors are used to project US healthcare expenditure over a ten-year period. [cms.gov](https://www.cms.gov/research-statistics-data-and-systems/statistics-trends-and-reports/nationalhealthexpenddata/downloads/projectionsmethodology.pdf)

Relating this application to the current project, the dataset contains recorded medical insurance charges but does not contain dates or information about the period in which these charges were incurred. Consequently, it is not possible to establish expenditure trends over time or produce reliable time-series forecasts using the available dataset alone.

However, descriptive statistics, including mean and median charges across different demographic groups, can provide management with an understanding of existing expenditure patterns and identify areas requiring further investigation.

A benefit of expense forecasting is that it enables management to anticipate future financial requirements and allocate resources accordingly. A limitation is that forecasts become increasingly uncertain over longer periods due to changes in economic conditions, healthcare costs, population demographics and healthcare utilisation.

To undertake expense forecasting in a real-world setting, additional information would be required, including dated expenditure records, historical claims, healthcare inflation rates and insurance enrolment figures.

Expense forecasting will therefore remain a researched application within this project, whilst the practical analysis will focus on descriptive and exploratory data analysis. ‡

## AI Contribution and Output Verification

I could use an AI assistant to help debug the Pandas code used to calculate the mean and median medical insurance charges for smokers and non-smokers. I could then independently verify the accuracy of the output by manually calculating the mean and median using a small sample of records and comparing the results with the Python output for the same sample. †

## Data Challenges

One of the challenges with this dataset is the absence of unique customer identifiers. This makes it difficult to establish whether duplicate records belong to the same individual or represent different individuals with identical characteristics.

Another challenge is that the dataset does not specify when the information was collected and contains limited clinical information. There may also be differences in the number of individuals within each subgroup, which could influence comparisons.

Unusually high medical insurance charges may be genuine observations. Therefore, I will investigate these records before deciding whether they should be excluded. I will also compare the results with and without outliers to establish how much they influence the analysis.

The findings will be interpreted with caution, as the relationships identified between variables do not necessarily establish causation. ‡

## Opportunities for Improved Planning

By comparing recorded medical insurance charges across different population groups and geographical regions, management can identify where charges are higher and which areas require further investigation.

Looking at the mean, median and distribution of charges will give management a better understanding of how expenditure varies between groups. Relying solely on the overall average could conceal these differences.

This information could support preliminary expenditure planning and help management identify what additional information needs to be collected to make more informed financial decisions. ‡

## Realistic AI Opportunities

A potential future application of AI within healthcare insurance would be to estimate medical expenditure using historical data.

A regression model, which is a form of supervised machine learning, could be used to examine the relationship between personal attributes, clinical information and recorded medical insurance charges to estimate expected costs.

To establish how accurate the model is, its predictions would need to be compared against actual charges using data that the model had not previously seen. Its performance could also be compared against a simple prediction, such as using the average charge from the training dataset. Mean Absolute Error (MAE) could be used to measure how far the predictions differ from actual charges on average.

However, additional information, including dated expenditure records and clinical history, would be required before the model could reliably support future expenditure planning.

Within the current project, generative AI will be used to assist with code reviews, debugging and drafting management summaries. I will independently verify the outputs against my Python calculations before accepting them. ‡

## Data sources and limitations

*‡ Source details from [source_metadata.json](data/raw/source_metadata.json) and checks on the raw and cleaned files.*

- **Source.** [Healthcare Insurance on Kaggle](https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance), downloaded on 23 November 2026 as `insurance.csv`.
- **Permissions.** The project metadata records the MIT License and marks permission as confirmed. Check the dataset page for the applicable notice before redistributing the CSV.
- **Data flow.** The notebook reads the original CSV, checks data types, missing values and categories, then creates `age_band`, `bmi_category` and `smoker_status`. It saves and reloads the cleaned CSV for analysis and dashboard use.
- **Quality checks.** All seven source columns matched across both files. The cleaned file contains 1,338 rows and ten columns with no missing values. One pair of rows matches across all seven original fields. Both records were retained because there is no unique identifier to establish whether they represent the same individual.
- **Scope.** The records contain no collection dates or clinical histories. They cannot establish a spending trend, explain individual treatment costs or demonstrate causation. The source does not establish that charges represent premiums.

## Setup

### Repository structure ‡

Paths are relative to the project root. The table describes the expected layout for running the full project.

| Path | Purpose |
| --- | --- |
| `README.md` | Business case, findings, instructions and submission links |
| `data/raw/insurance.csv` | Original, unmodified download |
| `data/raw/source_metadata.json` | Source, acquisition date and permissions |
| `data/cleaned/insurance_cleaned.csv` | Processed records with the three derived fields |
| `docs/data_dictionary.xlsx` | Definitions and validation rules for all ten fields |
| `src/__init__.py` and `src/analysis.py` | Python package and reusable analysis functions |
| `healthcare_analysis.ipynb` | Executable analysis, tests and explanations |
| `app.py` | Streamlit dashboard entry point |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes local files such as the virtual environment |

### Install the project on Windows ‡

1. Install Python 3 and download the repository ZIP using the GitHub link above. Extract it and open the folder containing `README.md` in VS Code.
2. If the raw CSV is absent, download the dataset from Kaggle, extract it and place `insurance.csv` in `data/raw/`. Keep this file unchanged.
3. Open a PowerShell terminal in the project root. Create a virtual environment and install the packages listed in `requirements.txt`.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The analysis uses pandas, NumPy and Matplotlib. Streamlit runs the dashboard. For notebook execution in VS Code, install the Python and Jupyter extensions. If the environment lacks a kernel, run `.\.venv\Scripts\python.exe -m pip install ipykernel`.

### Run and check the notebook ‡

1. Open `healthcare_analysis.ipynb` and select the Python kernel from `.venv`.
2. Restart the kernel and run every cell in order. Check the validation output and the age boundary tests.
3. Confirm that `data/cleaned/insurance_cleaned.csv` contains 1,338 rows and ten columns. Save the notebook with the outputs visible.

### Run the dashboard ‡

With the cleaned file and `app.py` in place, run the following command from the project root.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local URL printed in the terminal. With all filters selected, compare the record count, mean and median with the findings above. Select smokers only and check for 274 records and a median of 34,456.35. Confirm that clearing a filter produces a helpful message if no records remain.

## AI Acknowledgement

The majority of this project was researched, developed and written by the author. The business problem and assessment requirements were provided within the summative assessment brief. The author researched the applications of data analytics in healthcare insurance, interpreted the business requirements, developed the analytical workflow and made decisions regarding data preparation, validation, analysis and visualisation.

OpenAI ChatGPT was used as a supporting tool throughout the project to assist with proofreading, code debugging, technical understanding, document formatting and the refinement of selected content. AI also assisted with completing sections of this README and calculating summary statistics from the supplied dataset.

The following symbols identify the extent of AI assistance throughout the documentation.


| Symbol | Meaning |
| --- | --- |
| † | AI-assisted proofreading and grammar corrections |
| ‡ | AI-assisted drafting and content refinement |
| § | AI-assisted code development, debugging and optimisation |

## References

1. Machireddy, J. (2022) Data Analytics in Health Insurance: Transforming Risk, Fraud, and Personalized Care. SSRN. Available at: [https://doi.org/10.2139/ssrn.5159635](https://doi.org/10.2139/ssrn.5159635)

2. Centers for Medicare & Medicaid Services (2026) Projections of National Health Expenditures and Health Insurance Enrolment: Methodology and Model Specification. Updated 24 June 2026. [CMS methodology report](https://www.cms.gov/research-statistics-data-and-systems/statistics-trends-and-reports/nationalhealthexpenddata/downloads/projectionsmethodology.pdf). ‡

3. Xu, X., Shrestha, S.S., Trivers, K.F., Neff, L., Armour, B.S. and King, B.A. (2021) ‘U.S. healthcare spending attributable to cigarette smoking in 2014’, Preventive Medicine, 150, article 106529. [https://doi.org/10.1016/j.ypmed.2021.106529](https://doi.org/10.1016/j.ypmed.2021.106529).

4. Yan, S., Kwan, Y.H., Tan, C.S., Thumboo, J. and Low, L.L. (2018) ‘A systematic review of the clinical application of data-driven population segmentation analysis’, BMC Medical Research Methodology, 18(1), article 121. [https://doi.org/10.1186/s12874-018-0584-9](https://doi.org/10.1186/s12874-018-0584-9).

5. Shaikh, A. (2026) [Project methodology guidance]. Internal teaching material for the Level 4 Diploma in Data Analytics with Artificial Intelligence. New City College.

6. willianoliveiragibin. [Healthcare Insurance](https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance). Kaggle dataset. Downloaded 23 November 2026. ‡
