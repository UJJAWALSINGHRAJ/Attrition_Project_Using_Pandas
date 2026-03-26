# 📊 Employee Attrition Analysis using Python

This project analyzes employee attrition using Python and data visualization. The goal is to understand why employees leave the organization by exploring factors like department, gender, experience, promotions, age, and salary.

---

## 📁 Dataset

* File: `Attrition - Attrition.csv`
* Features include:

  * Age
  * Gender
  * Department
  * Monthly Income
  * Years at Company
  * Years Since Last Promotion
  * Attrition (Yes/No)

---

## 🛠️ Technologies Used

* Python
* Pandas
* Plotly

---

## 🔍 Analysis Performed

### 1. Data Exploration

* Checked dataset structure using:

  * `head()`
  * `columns`
  * `info()`
  * Missing values

---

### 2. Attrition Filtering

* Filtered employees where:

  ```
  Attrition == "Yes"
  ```
* Created a separate dataset for analysis

---

### 3. Attrition by Department

* Grouped data by department
* Visualized using a donut chart

📌 Insight: Some departments have higher attrition than others

---

### 4. Attrition by Experience

* Analyzed:

  * Years at Company
  * Years Since Last Promotion

📌 Insights:

* Employees without promotions leave more
* Many employees leave in early years

---

### 5. Attrition by Gender

* Grouped by gender
* Visualized using donut chart

📌 Insight: Male employees show higher attrition

---

### 6. Age vs Monthly Income

* Scatter plot with trendline (OLS)
* Shows relationship between age and salary

📌 Insight: Helps understand salary patterns and attrition behavior

---

## 📊 Visualizations

* Donut Chart: Attrition by Department
* Donut Chart: Attrition by Gender
* Scatter Plot: Age vs Monthly Income

---

## 🚀 Key Insights

* High attrition observed in specific departments
* Employees without promotions are more likely to leave
* Early-career employees leave more frequently
* Gender-based attrition differences exist
* Age and income influence employee retention

---

## 📁 Project Structure

Attrition_Project/
│-- main.py
│-- Attrition - Attrition.csv
│-- README.md

---

## 👨‍💻 Author

Ujjawal Kumar

---

## ⭐ Conclusion

This project helps identify key factors affecting employee attrition and provides insights that can help organizations improve employee retention using data-driven decisions.
