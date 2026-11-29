# Cufflinks is a Python library that connects Pandas with Plotly to create interactive data visualizations from DataFrames.

# advantage:
 # Allows users to zoom in, hover over data, and explore charts.

import pandas as pd
import plotly.express as px

df = pd.DataFrame({
    "Student": ["Ali", "Sara", "Ahmed"],
    "Marks": [85, 90, 75]
})

fig = px.bar(df, x="Student", y="Marks",
             title="Student Marks")

fig.show()