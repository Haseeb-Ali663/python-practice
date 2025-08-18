# # # hamad = input("what is your age? ")
# # # required_age = 18
# # # if int(hamad) == required_age:
# # #     print("Hamad can go to school.")
# # # else:
# # #     print("Hamad cannot go to school.")


# # days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# # for d in days:
# #     # if d == "Fri":      # Break can stop the loop
# #     #     break

# #     # if d == "Fri":      # continue can skip the current index
# #     #     continue
# #     print(d)



import pandas as pd

# Load the CSV file into a DataFrame
file_name = 'C:/Users/DELL/OneDrive/Desktop/python/Data/sub-division_population_of_pakistan.csv'  # Replace with your actual file name
df = pd.read_csv(file_name)

# Prompt user for the column name
column_name = ("ALL SEXES (RURAL)")


# Check if the column exists in the DataFrame
if column_name in df.columns:
    # Find the maximum value in the specified column
    max_value = df[column_name].max()

    # Find the index of the maximum value
    max_index = df[df[column_name] == max_value].index[0]

    # Print the results
    print(f'Max value in column "{column_name}": {max_value}')
    print(f'Index of max value: {max_index + 2}')
else:
    print(f'Column "{column_name}" does not exist in the DataFrame.')
