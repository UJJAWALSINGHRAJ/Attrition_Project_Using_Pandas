import pandas as pd

# CSV read karo
df = pd.read_csv("Attrition - Attrition.csv")

# Data check karo
print("First 5 rows:")
print(df.head())

print("\nColumns:")
print(df.columns)

print("\nInfo:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

import plotly.graph_objects as go
import plotly.io as pio

pio.templates.default = "plotly_white"

print(df.isnull().sum())

# Check percentage of Attrition by department

# Filter the data to show only "Yes" values in the "Attrition" column
attr_df = df[df['Attrition'] == 'Yes']

# Display filtered data
print(attr_df)

import pandas as pd
import plotly.graph_objects as go

# CSV load
df = pd.read_csv("Attrition - Attrition.csv")

# Filter Attrition = Yes
attr_df = df[df['Attrition'] == 'Yes']

# Group by Department
attrition_by_dpt = attr_df.groupby(['Department']).size().reset_index(name='count')

print(attrition_by_dpt)


import plotly.graph_objects as go

fig = go.Figure(data=[go.Pie(
    labels=attrition_by_dpt['Department'],
    values=attrition_by_dpt['count'],
    hole=0.4,
    marker=dict(colors=['red', 'green', 'blue']),  # ✅ 3 colors
    textposition='inside'
)])

# Update layout
fig.update_layout(title='Attrition by Department')

# Show chart
fig.show()

attrition_by = attr_df.groupby(['YearsAtCompany']).size().reset_index(name='Count')
attrition_by

# We can see that most of the employees leave the organization after completing a year.

attrition_by = attr_df.groupby(['YearsSinceLastPromotion']).size().reset_index(name='Count')
attrition_by

# Group by Gender
attrition_by = attr_df.groupby(['Gender']).size().reset_index(name='count')
attrition_by

# We can see that the employees who don’t get promotions leave the organization more compared to the employees who got promotions.
# Now let’s have a look at the percentage of attrition by gender:
# Create a donut chart
fig = go.Figure(data=[go.Pie(
    labels=attrition_by['Gender'],
    values=attrition_by['count'],
    hole=0.4,
    marker=dict(colors=['#3CAEA3', '#F6D55C']),
    textposition='inside'
)])

# Update layout
fig.update_layout(title='Attrition by Gender')

# Show the chart
fig.show()

#Men have a higher attrition rate than women. Now we will analyze attrition by studying the relationship between employees' age and their monthly income

import plotly.express as px

fig = px.scatter(df, x="Age", y="MonthlyIncome", color="Attrition",
                 trendline="ols")

fig.update_layout(title="Age vs. Monthly Income by Attrition")
fig.show()