import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

df = pd.read_csv("data/processed/cleaned_supply_chain.csv")

features = [
    'disruption_type',
    'industry',
    'supplier_tier',
    'supplier_region',
    'supplier_size',
    'has_backup_supplier',
    'disruption_severity',
    'production_impact_pct',
    'revenue_loss_usd'
]

X = df[features]
y = df['full_recovery_days']

categorical_features = X.select_dtypes(
    include=['object', 'str']
).columns.tolist()

preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown='ignore'),
         categorical_features)
    ],
    remainder='passthrough'
)

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=20,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('model', model)
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training Early Recovery Prediction Model...")

pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\nEARLY MODEL RESULTS")
print("-------------------")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))

joblib.dump(
    pipeline,
    "models/early_recovery_prediction_model.pkl"
)

print("\nEarly Recovery Model Saved Successfully!")
