import pandas as pd
import numpy as np
#creating data for this
data = {
    'age': [25, 28, np.nan, 35, 42, 30, np.nan],
    'salary': [50000, 60000, 55000, np.nan, 120000, 70000, 80000],
    'department': ['HR', 'Eng', 'Eng', 'HR', np.nan, 'Mktg', 'Eng']
}
df = pd.DataFrame(data)
#for mean imputation
df_mean_imputed = manual_mean_imputer(df, 'age')
#meadian imputation
df_median_imputed = manual_median_imputer(df_mean_imputed, 'salary')
#mode imputation
df_fully_imputed = manual_mode_imputer(df_median_imputed, 'department')