
import pandas as pd
import cufflinks as cf

cf.go_offline()
cf.set_config_file(theme="pearl")

print("STUDENT PERFORMANCE ANALYSIS")

students = {
    "Name": [
        "Ali", "Ahmed", "Sara", "Usman",
        "Ayesha", "Bilal", "Hamza", "Zara",
        "Asad", "Fatima"
    ],
    "Math": [80, 75, 90, 65, 95, 70, 85, 88, 60, 92],
    "English": [75, 80, 85, 70, 90, 65, 78, 95, 72, 88],
    "Computer": [90, 85, 95, 75, 98, 80, 88, 92, 70, 96]
}

df = pd.DataFrame(students)

print("\nAll Students:")
print(df)

print("\nTotal Students:", len(df))

df["Total"] = df["Math"] + df["English"] + df["Computer"]

df["Average"] = df["Total"] / 3

print("\nStudent Results:")
print(df)

print("\nAverage Marks:")
print(df["Average"].mean())

print("\nHighest Marks:")
print(df["Average"].max())

print("\nLowest Marks:")
print(df["Average"].min())

top_student = df.loc[df["Average"].idxmax()]

print("\nTop Student:")
print(top_student["Name"])

low_student = df.loc[df["Average"].idxmin()]

print("\nLowest Student:")
print(low_student["Name"])

print("\nStudents With Average Above 80:")
print(df[df["Average"] > 80])

df["Result"] = df["Average"].apply(
    lambda marks: "Pass" if marks >= 50 else "Fail"
)

print("\nFinal Results:")
print(df[["Name", "Average", "Result"]])

subject_average = df[["Math", "English", "Computer"]].mean()

print("\nSubject Averages:")
print(subject_average)

subject_average.iplot(
    kind="bar",
    title="Average Marks By Subject",
    xTitle="Subjects",
    yTitle="Average Marks"
)

df.set_index("Name")[["Math", "English", "Computer"]].iplot(
    kind="bar",
    title="Student Subject Comparison",
    xTitle="Students",
    yTitle="Marks"
)

df.set_index("Name")["Average"].iplot(
    kind="line",
    title="Student Average Performance"
)

df.set_index("Name")["Total"].iplot(
    kind="bar",
    title="Total Student Marks"
)

df["Result"].value_counts().iplot(
    kind="pie",
    title="Pass And Fail Percentage"
)

print("\nANALYSIS COMPLETED")
