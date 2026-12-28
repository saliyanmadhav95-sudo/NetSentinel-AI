
import pandas as pd
import numpy as np


class DatasetAnalyzer:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    # ==========================================
    # BASIC DATASET INFORMATION
    # ==========================================

    def get_basic_info(self):

        return {
            "total_rows": int(self.df.shape[0]),
            "total_columns": int(self.df.shape[1]),
            "column_names": self.df.columns.tolist(),
            "dataset_size_kb": round(
                self.df.memory_usage(deep=True).sum() / 1024,
                2
            )
        }

    # ==========================================
    # DATA TYPES
    # ==========================================

    def get_data_types(self):

        result = {}

        for column in self.df.columns:

            result[column] = str(self.df[column].dtype)

        return result

    # ==========================================
    # MISSING VALUES
    # ==========================================

    def get_missing_values(self):

        missing = self.df.isnull().sum()

        result = {}

        for column in self.df.columns:

            missing_count = int(missing[column])

            percentage = (
                missing_count / len(self.df) * 100
                if len(self.df) > 0
                else 0
            )

            result[column] = {
                "missing_count": missing_count,
                "missing_percentage": round(percentage, 2)
            }

        total_missing = int(missing.sum())

        return {
            "columns": result,
            "total_missing_values": total_missing
        }

    # ==========================================
    # DUPLICATE RECORDS
    # ==========================================

    def get_duplicates(self):

        duplicate_count = int(
            self.df.duplicated().sum()
        )

        percentage = (
            duplicate_count / len(self.df) * 100
            if len(self.df) > 0
            else 0
        )

        return {
            "duplicate_rows": duplicate_count,
            "duplicate_percentage": round(
                percentage,
                2
            )
        }

    # ==========================================
    # NUMERIC COLUMNS
    # ==========================================

    def get_numeric_analysis(self):

        numeric_df = self.df.select_dtypes(
            include=np.number
        )

        result = {}

        for column in numeric_df.columns:

            series = numeric_df[column]

            result[column] = {
                "mean": self.safe_number(series.mean()),
                "median": self.safe_number(series.median()),
                "minimum": self.safe_number(series.min()),
                "maximum": self.safe_number(series.max()),
                "standard_deviation": self.safe_number(
                    series.std()
                ),
                "unique_values": int(series.nunique())
            }

        return result

    # ==========================================
    # CATEGORICAL COLUMNS
    # ==========================================

    def get_categorical_analysis(self):

        categorical_df = self.df.select_dtypes(
            exclude=np.number
        )

        result = {}

        for column in categorical_df.columns:

            series = categorical_df[column]

            result[column] = {
                "unique_values": int(series.nunique()),
                "top_categories": (
                    series.value_counts()
                    .head(5)
                    .to_dict()
                )
            }

        return result

    # ==========================================
    # POTENTIAL LABEL COLUMN DETECTION
    # ==========================================

    def detect_label_columns(self):

        possible_labels = [
            "label",
            "class",
            "attack",
            "target",
            "category",
            "is_anomaly",
            "anomaly",
            "is_attack",
            "attack_type"
        ]

        detected = []

        for column in self.df.columns:

            normalized_column = (
                str(column)
                .strip()
                .lower()
                .replace(" ", "_")
            )

            if normalized_column in possible_labels:

                detected.append(column)

        return detected

    # ==========================================
    # DATASET QUALITY SCORE
    # ==========================================

    def calculate_quality_score(self):

        if self.df.empty:

            return {
                "score": 0,
                "rating": "Invalid dataset"
            }

        total_cells = self.df.shape[0] * self.df.shape[1]

        missing_cells = int(
            self.df.isnull().sum().sum()
        )

        duplicate_rows = int(
            self.df.duplicated().sum()
        )

        missing_percentage = (
            missing_cells / total_cells * 100
            if total_cells > 0
            else 0
        )

        duplicate_percentage = (
            duplicate_rows / len(self.df) * 100
            if len(self.df) > 0
            else 0
        )

        score = 100

        score -= missing_percentage * 0.5

        score -= duplicate_percentage * 0.5

        score = max(0, min(100, round(score, 2)))

        if score >= 90:
            rating = "Excellent"

        elif score >= 75:
            rating = "Good"

        elif score >= 50:
            rating = "Moderate"

        else:
            rating = "Poor"

        return {
            "score": score,
            "rating": rating
        }

    # ==========================================
    # DATASET SUITABILITY
    # ==========================================

    def check_suitability(self):

        issues = []
        recommendations = []

        # Check empty dataset
        if self.df.empty:

            issues.append("Dataset contains no records.")

        # Check row count
        if len(self.df) < 10:

            issues.append(
                "Dataset contains very few records."
            )

            recommendations.append(
                "Use a larger dataset for meaningful anomaly detection."
            )

        # Check numeric columns
        numeric_columns = self.df.select_dtypes(
            include=np.number
        ).columns.tolist()

        if len(numeric_columns) == 0:

            issues.append(
                "No numeric columns were detected."
            )

            recommendations.append(
                "Convert relevant network measurements into numeric features."
            )

        # Check constant columns
        constant_columns = []

        for column in self.df.columns:

            if self.df[column].nunique(dropna=False) <= 1:

                constant_columns.append(column)

        if constant_columns:

            issues.append(
                "Some columns contain only one unique value."
            )

            recommendations.append(
                "Consider removing constant columns during preprocessing."
            )

        # Check missing values
        missing_total = int(
            self.df.isnull().sum().sum()
        )

        if missing_total > 0:

            recommendations.append(
                "Missing values should be handled during preprocessing."
            )

        # Check duplicate records
        duplicate_total = int(
            self.df.duplicated().sum()
        )

        if duplicate_total > 0:

            recommendations.append(
                "Duplicate records should be reviewed."
            )

        suitable = (
            not self.df.empty
            and len(numeric_columns) > 0
            and len(self.df) >= 10
        )

        if suitable:

            status = "Potentially suitable"

        else:

            status = "Needs improvement"

        return {
            "suitable_for_anomaly_detection": suitable,
            "status": status,
            "issues": issues,
            "recommendations": recommendations
        }

    # ==========================================
    # SAFE NUMBER CONVERSION
    # ==========================================

    @staticmethod
    def safe_number(value):

        if pd.isna(value):

            return None

        if np.isinf(value):

            return None

        return float(value)

    # ==========================================
    # COMPLETE ANALYSIS
    # ==========================================

    def analyze(self):

        return {
            "basic_information": self.get_basic_info(),

            "data_types": self.get_data_types(),

            "missing_values": self.get_missing_values(),

            "duplicates": self.get_duplicates(),

            "numeric_analysis": self.get_numeric_analysis(),

            "categorical_analysis": self.get_categorical_analysis(),

            "potential_label_columns": self.detect_label_columns(),

            "quality_score": self.calculate_quality_score(),

            "suitability": self.check_suitability()
        }


# ==========================================
# MODULE TEST
# ==========================================

if __name__ == "__main__":

    sample_data = {
        "login_hour": [9, 10, 11, 2, 3, 14, 15, 22, 12, 13],
        "data_usage_mb": [100, 200, 150, 20, 15, 300, 250, 1800, 120, 160],
        "failed_auth_count": [0, 0, 1, 8, 12, 0, 1, 5, 0, 0],
        "device_type": [
            "Laptop",
            "Laptop",
            "Mobile",
            "Laptop",
            "Mobile",
            "Laptop",
            "Mobile",
            "Laptop",
            "Laptop",
            "Mobile"
        ]
    }

    sample_df = pd.DataFrame(sample_data)

    analyzer = DatasetAnalyzer(sample_df)

    results = analyzer.analyze()

    print("\n" + "=" * 50)
    print("NETSENTINEL AI - DATASET ANALYZER TEST")
    print("=" * 50)

    print("\nBASIC INFORMATION:")
    print(results["basic_information"])

    print("\nDATA TYPES:")
    print(results["data_types"])

    print("\nMISSING VALUES:")
    print(results["missing_values"])

    print("\nDUPLICATES:")
    print(results["duplicates"])

    print("\nNUMERIC ANALYSIS:")
    print(results["numeric_analysis"])

    print("\nCATEGORICAL ANALYSIS:")
    print(results["categorical_analysis"])

    print("\nQUALITY SCORE:")
    print(results["quality_score"])

    print("\nSUITABILITY:")
    print(results["suitability"])

    print("\n" + "=" * 50)
    print("DATASET ANALYZER TEST COMPLETED")
    print("=" * 50)
