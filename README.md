# 📊 Breast Cancer Analysis Dashboard

An interactive data visualization dashboard built using **Streamlit** to analyze breast cancer patient data.  
The dashboard presents insights into **demographics, tumor characteristics, and survival outcomes** using multiple visualization techniques.

This project was developed as part of the **Data Visualization and Presentation (DVP) Lab**.

---

## 🚀 Features

- Interactive dashboard with sidebar filters
- Data preprocessing and feature engineering
- Visualizations using:
  - Seaborn
  - Matplotlib
  - Plotly
- Clean, responsive, and user-friendly layout
- No traditional frontend development required

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Pandas**
- **Seaborn**
- **Matplotlib**
- **Plotly**

---


## 🔄 Data Preprocessing

The following preprocessing steps were applied before visualization:

1. Removed duplicate records
2. Handled missing values:
   - Numeric columns filled using **median**
   - Categorical columns filled using **mode**
3. Cleaned column names by removing spaces and standardizing format
4. Created a derived feature: **Tumor_Size_Category**  
   - Small  
   - Medium  
   - Large  
5. Removed invalid or logically incorrect values (e.g., non-positive age values)

These steps ensure clean, consistent, and reliable data for visualization.

---

## 📊 Visualizations Included

- **Age Distribution** (Histogram with KDE)
- **Tumor Size vs Age** (Interactive Scatter Plot)
- **Tumor Size Distribution by Race** (Violin Plot)
- **Survival Months Comparison** (Box Plot)
- **Survival Status Distribution** (Pie Chart)

All visualizations update dynamically based on user-selected filters.

---

## ▶️ How to Run the Project Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/USERNAME/breast-cancer-dashboard.git
   ```

2. Navigate to the project directory:
   ```bash
   cd breast-cancer-dashboard
   ```
3. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```

## 📌 Notes

- The dashboard runs locally using Streamlit
- No deployment or frontend framework is required
- This project focuses on data visualization and presentation, not predictive modeling



