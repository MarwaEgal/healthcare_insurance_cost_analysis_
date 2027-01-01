# Healthcare Insurance Cost Analysis

## Introduction and project rationale

This project sets out to explore and understand how the recorded medical insurance charges can be influenced by personal attributes and geographic regions. I will be analysing recorded charges rather than assuming that they represent insurance premiums. This is important as the dataset does not distinguish the nature of the recorded charges. (data interpretation limitation arising from insufficient information about the dataset and its variables.)

The dataset is medical insurance cost dataset from Kaggle https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance. Dataset has 1338 records and each record giving an individual’s age, sex, body mass index, size of family, smoking status and region along with their record medical insurance charges. Data set shows that the medical insurance charges vary considerably between individuals. The goal is to examine raw data and to uncover how the personal attributes can drive the variations in medical insurance charges. We are looking at association of the different relationships of the variables; there is not sufficient data to look at causation.

### Table 1: Healthcare Insurance Dataset – Variables and Descriptions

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

To establish management’s need to understand the variation in charges and to ensure the analysis supports expense planning and identifies areas for further investigation.

### Problem statement

Central business problem is that management require clearer evidence on how personal attributes and geographic region can drive medical insurance charges.  Without this information, it will be difficult to find areas that require further investigation or understand limitation of historical data required for predictive expenditure planning.

The analytical problem is to explore how age, body mass index, smoking status and geographical region can affect recorded medical charges, whilst taking into consideration sex and family size.

### Stakeholders

The main stakeholders are management, data analyst, data governance staff and policy holders.

| Stakeholders | Stakeholder requirements |
| --- | --- |
| Management | Interactive Streamlit dashboard,<br>Short management summary of key findings<br>Actionable insights to support expense planning and further investigation |
| Data analysts | Clean and validated dataset, well-documented code, transparent analytical methodology and reproducible data analysis workflow |
| Data governance staff (change requirements) | Responsible and ethical use of data<br>Documented data quality checks,<br>Transparency regarding assumptions and limitation |

*Taken from summative assessment document.*

### Analytical Objective

The objective is to prepare a reliable and validated dataset using reproducible code. Descriptive statistics, comparative analysis and relationship analysis will be applied to examine how recoded medical insurance charges vary across personal attributes and geographical regions.

### Analytical Questions

1. How do charge distributions differ between smokers and non-smokers?
2. What relationships are visible between age, BMI and recorded charges
3. How do the mean and median charges compare across regions, including when relevant groups are considered separately?

## Researching the applications of Data Analytics

The application of data analytics within the healthcare insurance domain plays an important part in identifying patterns, trends and relationships between demographic characteristics, lifestyle factors and healthcare expenditure. Understanding variation in healthcare costs enables insurers to develop more effective risk management strategies, optimise resource allocation and support long-term financial sustainability (Machireddy, 2022).

### Cost comparison data application

A real-world example of a cost comparison application is Xu et al. (2021), in their study U.S. healthcare spending attribute to cigarette smoking in 2014 estimates how much healthcare spending could be attributed to an individual smoking status, whilst taking into consideration demographic characteristics such as age bands. In this project, charges and smoker variables are used to calculate the median and mean for each group. The outcome allows managers to ascertain whether a small number of outliers may be influencing an average. If there are any differences, this may warrant further investigation by looking at different age bands. As limiting conclusions can be drawn from smoking status itself, looking at different demographic characteristics may further explain the differences between the groups Xu et al. (2021).

In the real world cost comparison will also require more information, smoking intensity, clinical diagnosis, treatment history, in the last year how many times have you sought treatments.

### Population grouping and segmentation data application

A real-world example of how population segmentation helps healthcare organisations identify patterns that an overall average can conceal is demonstrated by Yan et al. (2018) in their study A systematic review of the clinical application of data-driven population segmentation analysis. Yan et al 2018 conducted a systematic review of 216 research studies of how data analytics is used to divide population groups into smaller groups with similar healthcare characteristics to inform healthcare planning, targeted interventions and resource allocations. A simpler application in this project, I would segment population into age bands and smoking categories, to examine whether differences in median charges between smokers and nonsmokers are similar across those age bands. This allows me to examine subgroup sizes, proportions and distributions of charges and helps managers decide which age groups need separate reporting. Benefit is that this reveals patterns that an overall summary may conceal. Limitation is that choice of age boundaries can influence the patterns observed, the analysis should explain how the bands were defined and report the number of records in each subgroup.

Rule based segmentation using age bands and smoking categories, more advanced data driven segmentation using clustering algorithms, one of the algorithms in machine learning, it will automatically categorise data. Clinical segmentation using diagnosis, and healthcare utilisation

### Expense estimation and planning data application

Expense estimation and planning is an application of predictive analytics that allows health insurers to use historical data to estimate future expenditure. This information is used by management to plan for budgeting and make financial planning decisions. A real world example of this is, the centres for Medicare and Medicaid Services, in the study of Projections of National Health Expenditures and Health Insurance Enrolment: Methodology and Model Specification. The study uses historical expenditure, insurance enrolment and economic conditions to project US healthcare expenditure of a 10 year period. Relating this to our project, we can see in our dataset that there is no historical data and can therefore only support descriptive analysis. As there are no dates from which to estimate a spending trend, this makes expense forecasting only a researched application. A limitation is that forecasting becomes uncertain over time as economic conditions can change.

## AI contribution and output verification

I could use AI assistant to debug the pandas code for calculating mean/median values for comparing charges in the smoking status, I could then check the output by manually calculating it by hand.

## Data challenges

The dataset presents several challenges, including the absence of unique customer identifiers, unknown collection dates, limited clinical information and potential differences in subgroup sizes. Identical records may represent different individuals, while unusually high charges may be legitimate observations. These issues will be investigated using systematic data profiling, validation and sensitivity analysis. The analysis will also avoid interpreting statistical associations as causal relationships. (re-write in own words)

## Opportunities for improved planning

Descriptive and comparative analytics can help management identify population groups associated with higher recorded charges and regions requiring further investigation. Comparing means, medians and distributions provides a more informative basis for preliminary expense planning than relying on a single overall average. These findings can support the prioritisation of further research and data collection. (re-write in words)

## Realistic AI Opportunities

A potential future application of AI is to estimate expected medical expenditure using validated historical records. A regression model could examine relationships between demographic attributes, clinical characteristics and recorded charges. Its performance would need to be evaluated using independent test data, comparison with a simple baseline and an error metric such as mean absolute error (MAE). Additional dated records and clinical information would be necessary before such a model could reliably support future expenditure planning. In the current project, generative AI will support code review, debugging and the preparation of management narratives, with outputs independently validated against actual calculations. (re-write in words)

*I used ChatGPT to turn Criterion 1.1 & 1.2 into a checklist, to identify possible sources for three real world healthcare insurance applications research studies. Used the checklist to create a paragraph linking our dataset to real world examples.*

### Figure 1:Proposed GitHub Repository Structure

<!-- Insert the original repository structure image here. -->

The diagram illustrates the proposed hierarchical organisation of the healthcare insurance analysis project, separating raw and cleaned datasets, Python scripts, project documentation and application files. This structure is intended to support reproducibility, maintainability and version control.

*AI disclosure: This image was generated using OpenAI’s ChatGPT (6 December 2026), based on the proposed repository structure supplied in the prompt.*

## References

1. Machireddy, J. (2022) Data Analytics in Health Insurance: Transforming Risk, Fraud, and Personalized Care. SSRN. Available at: https://doi.org/10.2139/ssrn.5159635
2. Centers for Medicare & Medicaid Services (2026) Projections of National Health Expenditures and Health Insurance Enrolment: Methodology and Model Specification. Updated 24 June 2026.
3. Xu, X., Shrestha, S.S., Trivers, K.F., Neff, L., Armour, B.S. and King, B.A. (2021) ‘U.S. healthcare spending attributable to cigarette smoking in 2014’, Preventive Medicine, 150, article 106529. https://doi.org/10.1016/j.ypmed.2021.106529.
4. Yan, S., Kwan, Y.H., Tan, C.S., Thumboo, J. and Low, L.L. (2018) ‘A systematic review of the clinical application of data-driven population segmentation analysis’, BMC Medical Research Methodology, 18(1), article 121. https://doi.org/10.1186/s12874-018-0584-9.
5. Shaikh, A. (2026) [Project methodology guidance]. Internal teaching material for the Level 4 Diploma in Data Analytics with Artificial Intelligence. New City College.
