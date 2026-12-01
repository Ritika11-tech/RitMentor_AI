import pandas as pd


# Load dataset
df = pd.read_csv("data/StudentPerformanceFactors.csv")

# Display first 5 rows
print(df.head())

# Check dataset dimensions
print("Shape:", df.shape)

# Display column names
print("Columns:", df.columns.tolist())

# Dataset information
print(df.info())

# Statistical summary
print(df.describe())

# Check missing values
print(df.isnull().sum())

# Separate numerical and categorical columns

numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns

categorical_cols = df.select_dtypes(include=['object', 'str']).columns

print("Numerical Columns:")
print(numerical_cols.tolist())

print("\nCategorical Columns:")
print(categorical_cols.tolist())

# Check unique values in categorical columns

for col in categorical_cols:
    print(f"\n{col}:")
    print(df[col].unique())

for col in categorical_cols:
    print(f"\n{col}:")
    print(df[col].value_counts())

# Fill missing categorical values with mode

for col in categorical_cols:

    mode_value = df[col].mode()[0]

    df[col] = df[col].fillna(mode_value)

# Check missing values again

print(df.isnull().sum())

print(df[numerical_cols].isnull().sum())

print(df[numerical_cols].isnull().sum())
print(df['Exam_Score'].describe())

X = df.drop(columns=[
    'Exam_Score',
    'Distance_from_Home',
    'Gender',
    'Parental_Education_Level',
    'Family_Income',
    'School_Type'
])

y = df['Exam_Score']

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)

numerical_cols = X_train.select_dtypes(
    include=['int64', 'float64']
).columns

categorical_cols = X_train.select_dtypes(
    include=['object', 'str']
).columns

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

numerical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

categorical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore'))
])

preprocessor = ColumnTransformer(
    transformers=[
        ('num', numerical_transformer, numerical_cols),
        ('cat', categorical_transformer, categorical_cols)
    ]
)

X_train_processed = preprocessor.fit_transform(X_train)

X_test_processed = preprocessor.transform(X_test)

print("Training shape:", X_train_processed.shape)
print("Testing shape:", X_test_processed.shape)

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

# 1. Create both models
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )
}

# 2. Train and evaluate both models
for name, model in models.items():

    model.fit(X_train_processed, y_train)

    predictions = model.predict(X_test_processed)

    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    print(f"\n{name}")
    print("MAE:", mae)
    print("RMSE:", rmse)
    print("R2 Score:", r2)

    import joblib
from sklearn.pipeline import Pipeline

# Combine preprocessing and model into one pipeline
final_model = Pipeline([
    ('preprocessor', preprocessor),
    ('model', models['Linear Regression'])
])

# Train the complete pipeline
final_model.fit(X_train, y_train)

# Save the complete pipeline
joblib.dump(final_model, 'models/score_prediction_model.pkl')

print("Model saved successfully!")

# Load the saved model
loaded_model = joblib.load('models/score_prediction_model.pkl')

# Select one student from test data
sample_student = X_test.iloc[[0]]

# Predict exam score
predicted_score = loaded_model.predict(sample_student)

# Compare with actual score
actual_score = y_test.iloc[0]

print("\nPrediction Testing")
print("Actual Score:", actual_score)
print("Predicted Score:", round(predicted_score[0], 2))

def predict_exam_score(student_data):

    # Load trained model
    model = joblib.load('models/score_prediction_model.pkl')

    # Convert input into DataFrame
    student_df = pd.DataFrame([student_data])

    # Predict score
    prediction = model.predict(student_df)

    return round(prediction[0], 2)


