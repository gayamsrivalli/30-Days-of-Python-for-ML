import pandas as pd
data = pd.DataFrame({
    "Marks":[90,56,98,34,97,43,32]
})
def check(marks):
    if marks>50:
        return "Pass"
    else:
        return "Fail"
data["Result"] = data["Marks"].apply(check)
print(data)