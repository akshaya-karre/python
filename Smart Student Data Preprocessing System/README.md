 Smart Student Data Preprocessing System

Project Overview

A Python-based data preprocessing application that cleans and prepares student datasets for Machine Learning.

Features

- Load student datasets from CSV.
- Identify missing values.
- Remove duplicate records.
- Fill missing numerical values using median.
- Fill missing categorical values using the most frequent value.
- Encode categorical features using One-Hot Encoding.
- Scale numerical features using StandardScaler.
- Split data into training and testing datasets.
- Export processed datasets.
- Generate a preprocessing report.

Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn

Project Structure

├── mini project/
│   ├── data_preprocessor.py
│   └── student_data.csv
├── requirements.txt
├── .gitignore
└── README.md

Installation

python -m pip install -r requirements.txt

Run the Project

python "mini project/data_preprocessor.py"

Concepts Learned

- Data preprocessing
- Missing value handling
- Duplicate removal
- One-Hot Encoding
- StandardScaler
- Feature transformation
- Train-test splitting
- Data leakage prevention
- Scikit-learn pipelines

Project Status

Completed as part 