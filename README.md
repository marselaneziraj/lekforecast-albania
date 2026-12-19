<div align="center">

# LekForecast

### Albanian Exchange Rate Forecasting & Financial Analytics Platform

An end-to-end financial data science project combining statistical modelling, machine learning and deep learning to investigate the predictability of Albanian exchange rates.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep_Learning-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-00897B?style=for-the-badge)

[Overview](#overview) •
[Dataset](#dataset) •
[Methodology](#methodology) •
[Results](#experimental-results) •
[Installation](#installation) •
[License](#license)

</div>

---

## Overview

LekForecast is a financial analytics and time series forecasting platform developed to investigate exchange rate dynamics between the Albanian Lek (ALL) and four major international currencies.

The project uses historical exchange rate data published by the Bank of Albania to compare traditional statistical techniques with machine learning and deep learning approaches.

The central research question is:

> **Can advanced forecasting models consistently outperform a simple Random Walk baseline when predicting exchange rates?**

The platform integrates data acquisition, preprocessing, exploratory analysis, predictive modelling, chronological backtesting and interactive visualization into a reproducible analytical workflow.

![Historical Exchange Rates](docs/history.png)

<div align="center">

| Historical Coverage | Exchange Rates | Forecasting Models | Held-out Predictions |
|:---:|:---:|:---:|:---:|
| **6 Years** | **5,888** | **5** | **4,800** |

</div>

---

## Project Objectives

- Investigate historical exchange rate movements in the Albanian financial market.
- Identify volatility patterns, seasonal behaviour and unusual market movements.
- Compare statistical, machine learning and deep learning forecasting approaches.
- Evaluate predictive performance across multiple forecasting horizons.
- Minimize temporal data leakage through chronological validation.
- Quantify forecasting uncertainty using historical prediction errors.
- Provide an interactive environment for exploring financial data and model performance.

---

## Key Features

| Feature | Description |
|---|---|
| Historical Analysis | Interactive exploration of exchange rate movements and long-term trends |
| Multi-Currency Support | EUR/ALL, USD/ALL, GBP/ALL and CHF/ALL |
| Volatility Analysis | Rolling annualized volatility calculations |
| Anomaly Detection | Statistical identification of unusual exchange rate movements |
| Seasonality Analysis | Exploration of calendar-month return patterns |
| Predictive Modelling | Five forecasting approaches across two forecast horizons |
| Model Benchmarking | Comparative evaluation against a Random Walk baseline |
| Uncertainty Estimation | Empirical forecast bands derived from historical errors |
| Interactive Dashboard | Dynamic financial visualizations using Streamlit and Plotly |
| Data Export | Downloadable historical data, forecasts and evaluation results |

---

## Dataset

### Official Exchange Rate Archive

The project uses historical exchange rate data obtained from the **Bank of Albania**, Albania's central bank.

**Official source:** [Bank of Albania — Exchange Rate Archive](https://www.bankofalbania.org/Markets/Official_exchange_rate/Exchage_rate_archive/)

| Attribute | Details |
|---|---|
| Data provider | Bank of Albania |
| Observation period | January 2020 – December 2025 |
| Frequency | Published daily exchange rate fixings |
| Observation dates | 1,472 |
| Currency pairs | 4 |
| Individual exchange rates | 5,888 |
| Original format | Excel workbooks |
| Processed format | CSV |
| Query engine | SQLite |

### Supported Currency Pairs

| Currency Pair | Currency | Quotation |
|---|---|---|
| EUR/ALL | Euro | Albanian Lek per Euro |
| USD/ALL | US Dollar | Albanian Lek per US Dollar |
| GBP/ALL | British Pound Sterling | Albanian Lek per British Pound |
| CHF/ALL | Swiss Franc | Albanian Lek per Swiss Franc |

An increase in an exchange rate indicates depreciation of the Albanian Lek relative to the corresponding foreign currency.

### Data Preparation

The preprocessing pipeline performs:

- Automated retrieval of annual exchange rate workbooks.
- Extraction of daily observations from monthly worksheets.
- Currency identification and date standardization.
- Exclusion of monthly averages and unrelated currency cross-rates.
- Duplicate date detection and value validation.
- Chronological ordering of historical observations.
- Conversion into a structured analytical dataset.

Three inconsistent date labels were resolved using worksheet context and neighbouring observations. These assumptions are documented to ensure transparency and reproducibility.

**Data resources**

- [Processed Dataset](data/rates.csv)
- [Original Source Files](data/sources.txt)
- [Data Documentation](docs/data.md)
- [Data Processing Pipeline](rebuild.py)

---

## System Architecture

The platform follows a modular architecture that separates data preparation, predictive modelling, evaluation and visualization.

```mermaid
flowchart TD
    A[Bank of Albania Archive] --> B[Data Extraction]
    B --> C[Cleaning and Validation]
    C --> D[Structured Historical Dataset]

    D --> E[Exploratory Data Analysis]
    D --> F[Forecasting Pipeline]

    E --> G[Volatility and Seasonality]
    E --> H[Anomaly Detection]

    F --> I[Random Walk]
    F --> J[ARIMA and Prophet]
    F --> K[XGBoost and LSTM]

    I --> L[Chronological Backtesting]
    J --> L
    K --> L

    L --> M[Performance Evaluation]
    L --> N[Uncertainty Estimation]

    G --> O[Streamlit Dashboard]
    H --> O
    M --> O
    N --> O
```

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Database Management | SQLite, SQL |
| Statistical Modelling | Statsmodels, ARIMA |
| Time Series Forecasting | Prophet |
| Machine Learning | Scikit-learn, XGBoost |
| Deep Learning | TensorFlow, Keras, LSTM |
| Data Visualization | Plotly |
| Web Application | Streamlit |
| Testing | Pytest |
| Continuous Integration | GitHub Actions |
| Version Control | Git, GitHub |

---

## Methodology

### 1. Exploratory Data Analysis

Historical exchange rates are analysed to investigate:

- Long-term currency appreciation and depreciation.
- Short-term exchange rate fluctuations.
- Rolling moving averages.
- Historical volatility.
- Unusual price movements.
- Calendar-based seasonal patterns.

Daily percentage returns are calculated as:

$$
r_t = \frac{P_t-P_{t-1}}{P_{t-1}} \times 100
$$

Where:

- $P_t$ represents the current exchange rate.
- $P_{t-1}$ represents the previous observed exchange rate.
- $r_t$ represents the percentage return.

### 2. Volatility Estimation

Annualized volatility is estimated using a rolling window of 20 observed returns.

$$
\sigma_{annualized} = \sigma_{20} \times \sqrt{252}
$$

The annualization assumes approximately 252 trading sessions per year.

### 3. Anomaly Detection

Unusual exchange rate movements are identified using a rolling statistical threshold.

An observation is flagged when:

$$
|r_t-\mu_{t-1}|>3\sigma_{t-1}
$$

The mean and standard deviation are calculated using the preceding 20 returns, excluding the current observation.

These flags identify statistically unusual movements for further investigation.

---

## Forecasting Models

Five forecasting approaches are implemented to evaluate the relationship between model complexity and predictive performance.

| Model | Category | Main Characteristics |
|---|---|---|
| Random Walk | Baseline | Persistence-based forecasting |
| ARIMA | Statistical | Autoregressive and moving-average dependencies |
| Prophet | Time Series | Trend and seasonal decomposition |
| XGBoost | Machine Learning | Nonlinear relationships between lagged returns |
| LSTM | Deep Learning | Sequential learning and temporal dependencies |

### Random Walk

The Random Walk model assumes that the most recently observed exchange rate is the best estimate of its future value.

$$
\hat{P}_{t+h}=P_t
$$

It serves as the primary benchmark for determining whether additional model complexity provides measurable forecasting improvements.

### ARIMA

An Autoregressive Integrated Moving Average model is implemented using the following specification:

```text
ARIMA(1,1,1)
```

The model applies first-order differencing and incorporates autoregressive and moving-average components.

### Prophet

Prophet is used to investigate additive trends and recurring temporal patterns.

Configuration:

- Weekly seasonality.
- Yearly seasonality.
- Additive trend modelling.

### XGBoost

XGBoost is implemented as a supervised regression model using historical log returns.

| Hyperparameter | Value |
|---|---:|
| Number of estimators | 60 |
| Maximum tree depth | 3 |
| Learning rate | 0.05 |
| Historical window | 20 returns |
| Random seed | 42 |

Multi-step predictions are generated recursively.

### LSTM

A Long Short-Term Memory neural network is implemented using TensorFlow and Keras to investigate sequential dependencies in historical exchange rate returns.

| Hyperparameter | Value |
|---|---:|
| Input sequence length | 20 |
| LSTM units | 16 |
| Output neurons | 1 |
| Optimizer | Adam |
| Loss function | Mean Squared Error |
| Training epochs | 5 |
| Batch size | 64 |
| Random seed | 42 |

The network is trained on standardized log returns and generates recursive multi-step forecasts.

---

## Experimental Design

### Chronological Backtesting

Financial time series require validation strategies that preserve the temporal ordering of observations.

LekForecast uses an **expanding-window backtesting strategy**. Each model is trained exclusively on observations available at its forecast origin.

```mermaid
flowchart TD
    A[Initial Training Set] --> B[Train Forecasting Models]
    B --> C[Generate 30-Session Forecasts]
    C --> D[Compare with Actual Observations]
    D --> E[Calculate Evaluation Metrics]
    E --> F{Additional Test Windows?}
    F -->|Yes| G[Expand Training Window]
    G --> B
    F -->|No| H[Aggregate Model Performance]
```

### Experimental Configuration

| Parameter | Value |
|---|---:|
| Initial training observations | 1,232 |
| Historical test observations | 240 |
| Backtesting windows | 8 |
| Forecasting horizons | 7 and 30 sessions |
| Forecasting models | 5 |
| Currency pairs | 4 |
| Model-pair-horizon combinations | 40 |
| Held-out predictions | 4,800 |

The seven-session evaluation uses the first seven predictions of each 30-session forecast path.

### Data Leakage Prevention

The forecasting pipeline incorporates the following safeguards:

- Chronological train-test separation.
- Training-only feature standardization.
- Independent model fitting at each forecast origin.
- Recursive forecasting without access to future observed returns.
- Separation of historical evaluation and final projections.

---

## Evaluation Metrics

Model performance is evaluated using four complementary metrics.

### Mean Absolute Error — MAE

Measures the average absolute difference between actual and predicted exchange rates.

$$
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat{y}_i|
$$

### Root Mean Squared Error — RMSE

Places greater emphasis on large prediction errors.

$$
RMSE=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2}
$$

### Mean Absolute Percentage Error — MAPE

Measures forecasting errors relative to actual exchange rate values.

$$
MAPE=\frac{100}{n}\sum_{i=1}^{n}\left|\frac{y_i-\hat{y}_i}{y_i}\right|
$$

### Directional Accuracy — DA

Measures the percentage of forecasts that correctly identify the direction of exchange rate movement relative to the forecast origin.

$$
DA=\frac{100}{n}\sum_{i=1}^{n}\mathbb{1}[\operatorname{sign}(y_i-b_i)=\operatorname{sign}(\hat{y}_i-b_i)]
$$

Where $b_i$ represents the last observed exchange rate at the corresponding forecast origin.

Flat, upward and downward movements are treated as separate outcomes.

### Baseline Improvement

Relative performance is measured against the Random Walk baseline.

$$
Improvement=\left(1-\frac{MAE_{model}}{MAE_{baseline}}\right)\times100
$$

Positive values indicate lower forecasting errors than the baseline.

---

## Experimental Results

The following results were obtained from chronological backtesting using historical Bank of Albania exchange rates.

Models are ranked according to their Mean Absolute Error across all evaluated steps within each forecasting horizon.

### 7-Session Forecasting

| Currency Pair | Best Model | Model MAE | Baseline MAE | Improvement |
|---|---|---:|---:|---:|
| EUR/ALL | **ARIMA** | 0.1043 | 0.1066 | 2.18% |
| USD/ALL | **ARIMA** | 0.5155 | 0.5296 | 2.66% |
| GBP/ALL | **LSTM** | 0.6778 | 0.6927 | 2.15% |
| CHF/ALL | **Random Walk** | 0.4632 | 0.4632 | 0.00% |

### 30-Session Forecasting

| Currency Pair | Best Model | Model MAE | Baseline MAE | Improvement |
|---|---|---:|---:|---:|
| EUR/ALL | **LSTM** | 0.2802 | 0.3167 | **11.52%** |
| USD/ALL | **LSTM** | 1.3007 | 1.3162 | 1.18% |
| GBP/ALL | **LSTM** | 0.9016 | 0.9867 | **8.63%** |
| CHF/ALL | **LSTM** | 0.6288 | 0.6532 | 3.73% |

All MAE values are expressed in Albanian Lek per unit of foreign currency.

### Key Findings

- **LSTM achieved the lowest MAE across all four currency pairs at the 30-session horizon.**
- EUR/ALL recorded the largest improvement, with an 11.52% reduction in MAE relative to Random Walk.
- GBP/ALL achieved an 8.63% reduction in MAE at the 30-session horizon.
- ARIMA achieved the lowest short-term forecasting errors for EUR/ALL and USD/ALL.
- Random Walk remained the strongest seven-session model for CHF/ALL.
- Forecasting performance varied across currencies and prediction horizons.

The results highlight the importance of evaluating advanced forecasting methods against simple financial benchmarks.

The experiment covers eight forecast origins during 2025. Further evaluation across additional market conditions is required to establish whether these improvements generalize.

### Complete Experimental Outputs

| File | Contents |
|---|---|
| [metrics.csv](data/metrics.csv) | Complete model performance metrics |
| [paths.csv](data/paths.csv) | Individual historical predictions and final projections |
| [rates.csv](data/rates.csv) | Processed historical exchange rates |

---

## Forecast Uncertainty

LekForecast provides empirical uncertainty bands based on historical out-of-sample forecasting errors.

For each forecast step, the 80th percentile of historical absolute prediction errors is calculated.

$$
q_h=Q_{0.80}(|y_{t+h}-\hat{y}_{t+h}|)
$$

The corresponding lower and upper bounds are:

$$
Lower_h=\hat{y}_{t+h}-q_h
$$

$$
Upper_h=\hat{y}_{t+h}+q_h
$$

These intervals provide an indication of historical forecasting uncertainty.

Since the estimates are derived from eight backtesting windows per forecast step, their empirical coverage remains subject to sampling uncertainty. Independent coverage validation is required before interpreting them as calibrated prediction intervals.

---

## Interactive Dashboard

The Streamlit application provides four analytical sections.

### Market History

- Historical exchange rate visualization.
- Interactive time-range selection.
- Rolling moving averages.
- Historical minimum and maximum values.
- Exchange rate percentage changes.
- Anomaly indicators.

### Forecast

- Currency and model selection.
- Seven-session and thirty-session projections.
- Historical and predicted exchange rate comparisons.
- Empirical uncertainty bands.
- Downloadable forecast results.

### Model Comparison

- Comparative performance tables.
- MAE, RMSE, MAPE and directional accuracy.
- Relative improvement against Random Walk.
- Performance visualization across backtesting windows.

### Risk & Seasonality

- Rolling annualized volatility.
- Monthly return analysis.
- Statistical anomaly detection.
- Inspection of unusual historical movements.

> [!NOTE]
> The dashboard includes precomputed model outputs. Users can explore the complete analysis without retraining the models or installing TensorFlow.

---

## Repository Structure

```text
lekforecast-albania/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   ├── rates.csv
│   ├── metrics.csv
│   ├── paths.csv
│   └── sources.txt
│
├── docs/
│   ├── data.md
│   └── history.png
│
├── lekforecast/
│   ├── __init__.py
│   ├── analysis.py
│   └── models.py
│
├── tests/
│   └── test_project.py
│
├── app.py
├── benchmark.py
├── rebuild.py
├── report.py
├── requirements.txt
├── requirements-train.txt
├── START_WINDOWS.bat
├── .gitignore
├── LICENSE
└── README.md
```

### Core Components

| Component | Responsibility |
|---|---|
| `app.py` | Interactive Streamlit application |
| `rebuild.py` | Data acquisition and preprocessing |
| `benchmark.py` | Model training and chronological backtesting |
| `report.py` | Performance reporting and result generation |
| `models.py` | Forecasting model implementations |
| `analysis.py` | SQL queries, evaluation metrics and financial analytics |
| `test_project.py` | Automated testing and validation |

---

## Installation

### Prerequisites

- Python 3.12
- pip
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/lekforecast-albania.git
cd lekforecast-albania
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

**Windows — PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Launch the Dashboard

```bash
python -m streamlit run app.py
```

The application will be available at:

**http://localhost:8501**

### Quick Start for Windows

Windows users can launch the application by double-clicking:

```text
START_WINDOWS.bat
```

The launcher creates a virtual environment, installs dashboard dependencies on the first run and starts the Streamlit application.

Python 3.12 and the Python launcher must be installed.

---

## Reproducing the Experiments

The repository includes the complete training and evaluation pipeline.

### Install Training Dependencies

```bash
python -m pip install -r requirements-train.txt
```

### Rebuild the Dataset

```bash
python rebuild.py
```

This command downloads the historical Bank of Albania workbooks and regenerates the processed dataset.

This step is optional when using the included historical dataset.

### Train and Evaluate Models

```bash
python benchmark.py
```

The benchmarking pipeline:

1. Loads the historical exchange rate dataset.
2. Creates expanding chronological training windows.
3. Trains the five forecasting models.
4. Generates recursive and model-specific forecasts.
5. Produces historical predictions and final projections.
6. Exports the results to `data/paths.csv`.

### Generate Performance Reports

```bash
python report.py
```

This command calculates evaluation metrics and regenerates `data/metrics.csv`.

Fixed random seeds are used where applicable. Numerical results may vary slightly across hardware configurations and library versions.

---

## Testing & Continuous Integration

The project includes automated tests using Pytest and a GitHub Actions workflow.

### Run Tests

```bash
python -m pip install pytest
python -m pytest -q
```

### Validation Coverage

- Dataset integrity and chronological ordering.
- Exchange rate value validation.
- Forecast origin and target date separation.
- Random Walk baseline correctness.
- Evaluation metric calculations.
- Forecast uncertainty bounds.
- Statistical anomaly detection.
- Streamlit application functionality.

**Bundled project validation:** 8 tests passed.

The continuous integration workflow automatically runs the test suite on pushes and pull requests.

---

## Research Limitations

The following limitations should be considered when interpreting the experimental findings:

- The historical dataset covers a six-year observation period.
- Out-of-sample evaluation is concentrated in 2025.
- The forecasting models rely exclusively on historical exchange rate information.
- Macroeconomic indicators and external financial variables are excluded.
- Hyperparameter configurations are fixed for the reported experiment.
- Forecast dates approximate weekdays and may include public holidays.
- Empirical uncertainty bands are estimated from a limited number of forecast origins.
- Statistical significance testing of model performance differences has not been conducted.
- Historical predictive performance does not guarantee future forecasting accuracy.

The application represents a historical research snapshot ending on 31 December 2025.

---

## Future Development

Potential extensions include:

- [ ] Automated exchange rate updates.
- [ ] Integration of inflation and interest rate indicators.
- [ ] Integration of European Central Bank financial data.
- [ ] Multivariate time series forecasting.
- [ ] GRU and Transformer-based forecasting architectures.
- [ ] Automated hyperparameter optimization using Optuna.
- [ ] SHAP-based feature importance analysis.
- [ ] Diebold–Mariano statistical significance testing.
- [ ] Independent prediction interval calibration.
- [ ] REST API development using FastAPI.
- [ ] Docker containerization.
- [ ] Cloud deployment and scheduled model retraining.

---

## Technical Competencies Demonstrated

| Domain | Applied Competencies |
|---|---|
| Data Engineering | Data acquisition, ETL pipelines, validation and transformation |
| Data Science | Exploratory analysis, feature engineering and statistical interpretation |
| Machine Learning | Supervised regression, recursive forecasting and benchmarking |
| Deep Learning | LSTM architecture, sequence modelling and neural network training |
| Statistics | Time series analysis, volatility estimation and uncertainty quantification |
| Database Management | SQL queries and structured financial data management |
| Data Visualization | Interactive dashboards and financial reporting |
| Software Engineering | Modular architecture, automated testing and continuous integration |
| Research Methodology | Experimental design, reproducibility and critical evaluation |

---

## References

### Data Sources

- [Bank of Albania — Official Exchange Rate Archive](https://www.bankofalbania.org/Markets/Official_exchange_rate/Exchage_rate_archive/)

### Technical Documentation

- [Statsmodels](https://www.statsmodels.org/)
- [Prophet](https://facebook.github.io/prophet/)
- [XGBoost](https://xgboost.readthedocs.io/)
- [TensorFlow](https://www.tensorflow.org/)
- [Scikit-learn](https://scikit-learn.org/)
- [Streamlit](https://streamlit.io/)
- [Plotly](https://plotly.com/python/)

---

## License

This project is distributed under the [MIT License](LICENSE).

The license applies to the project source code. Historical exchange rate data remains subject to the applicable terms of the Bank of Albania.

## Disclaimer

LekForecast is an independent research and educational project.

All forecasts represent computational model outputs derived from historical observations. They do not constitute financial advice, investment recommendations or official projections issued by the Bank of Albania.

---

<div align="center">

**LekForecast**

Financial Analytics · Time Series Forecasting · Machine Learning · Deep Learning

Built with Python and official Albanian economic data.

</div>#   l e k f o r e c a s t - a l b a n i a  
 