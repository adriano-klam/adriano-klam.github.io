import pandas as pd

coasters = pd.read_csv("data.csv")
pd.set_option("display.max_columns", None)

def calculate_score(row):
    return (4 * row['speed']) + (3 * row['length']) + (5 * row['drop']) + (4 * row['duration'])

coasters['ranking'] = coasters.apply(calculate_score, axis=1)

display_table = coasters[['name', 'ranking']]

max_rank = coasters['ranking'].max()

best_coaster_row = coasters[coasters['ranking'] == max_rank]

print(best_coaster_row)