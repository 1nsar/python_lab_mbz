# this is task 3 - main file 

from toolkit_errors import DataToolkitError, InputError, FileFormatError, ConfigError, ComputeError

def run_analysis(data_path, config):
    if config.get("analysis_type") not in ["mean", "sum"]:
        raise ConfigError(
            "Invalid analysis type specified",
            option_name="analysis_type",
            invalid_value=config.get("analysis_type")
        )

    if not data_path.endswith(".csv"):
        raise FileFormatError(
            "Unsupported file format - only '.csv' files are accepted",
            source_path=data_path
        )

    data = [10, 20, "invalid", 40, 0] 
    total = 0
    for value in data:
        if not isinstance(value, (int, float)):
            raise InputError(
                "Data contains non-numeric values",
                source_path=data_path,
                offending_value=value
            )
        total += value

    if config.get("analysis_type") == "mean":
        if len(data) == 0:
            raise ComputeError("Cannot calculate mean of empty list", operation_name="mean")
        return total / len(data)
    return total

config1 = {"analysis_type": "variance"} 
config2 = {"analysis_type": "mean"}

print("--- case 1: Invalid Configuration ---")
try:
    run_analysis("my_data.csv", config1)
except DataToolkitError as e:
    print(f"Caught an error: {e}\n")

print("--- case 2: Incorrect File Format ---")
try:
    run_analysis("my_data.txt", config2)
except FileFormatError as e:
    print(f"Caught a specific file error: {e}\n")
except InputError as e:
    print(f"Caught an input error: {e}\n")

print("--- case 3: Incorrect Data Value ---")
try:
    run_analysis("my_data.csv", config2)
except DataToolkitError as e:
    print(f"Caught a data error: {e}\n")
