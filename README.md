# Machine Learning Based Buyer Segmentation and Investment Profiling for Real Estate Market Intelligence

## 🚀 Live Dashboard

[Open Real Estate Buyer Segmentation Dashboard](https://real-estate-buyer-segmentation-czc5ahvrycrnhqnyayukgk.streamlit.app/)

Note: The public dashboard uses a synthetic demo dataset. The original dataset is kept private.

## Project Overview
This project uses Machine Learning techniques to segment real estate buyers based on their purchasing behaviour, investment patterns, property preferences, and customer characteristics.

The objective is to identify different buyer groups and provide useful insights for real estate businesses to understand their customers and improve marketing strategies.

## Project Objectives
- Analyze real estate customer purchasing behaviour.
- Identify meaningful buyer segments using K-Means clustering.
- Compare K-Means and Hierarchical Clustering.
- Analyze investment patterns and property preferences.
- Explore geographical distribution of buyer segments.
- Develop an interactive dashboard using Streamlit.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Plotly
- Streamlit

## Machine Learning Techniques
- Data Preprocessing
- Feature Engineering
- StandardScaler
- Elbow Method
- Silhouette Score
- K-Means Clustering
- Hierarchical Clustering

## Buyer Segments Identified

1. **Moderate-Value Buyers** – Customers with comparatively moderate recorded property investment.
2. **Premium Property Buyers** – Customers with higher average property purchase values.
3. **Frequent Portfolio Buyers** – Customers with a higher number of recorded property purchases.

## Model Evaluation
Two clustering algorithms were compared using the Silhouette Score.

| Algorithm | Silhouette Score |
|---|---:|
| K-Means | 0.1978 |
| Hierarchical Clustering | 0.1496 |

K-Means was selected as the final clustering approach based on its higher Silhouette Score.

The relatively low scores indicate that the buyer groups have some overlap and should be interpreted as exploratory segments.

## Interactive Dashboard
The Streamlit dashboard includes four sections:

- Buyer Overview
- Investor Behaviour
- Geographic Analysis
- Segment Insights

Features include interactive filters, charts, customer analysis, and CSV export.

## Project Structure

```text
Real_Estate_Buyer_Segmentation/
│
├── app.py
├── requirements.txt
├── .gitignore
└── real_estate_buyer_segments.csv
```

Note: The customer-level CSV dataset is excluded from this public repository. Obtain the authorized dataset separately and place it in the same folder as `app.py`.

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/kamuniudayasree-prog/Real-Estate-Buyer-Segmentation.git
```

### 2. Open the Project Folder

```bash
cd Real-Estate-Buyer-Segmentation
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the Dataset

Place the authorized file `real_estate_buyer_segments.csv` in the project folder.

### 5. Run the Dashboard

```bash
python -m streamlit run app.py
```

## Project Outcome
The project demonstrates how unsupervised Machine Learning can be used to explore real estate buyer behaviour, identify customer segments, and present business insights through an interactive dashboard.

## Author
**Udaya Sree Kamuni**

B.Tech – Electronics and Communication Engineering
