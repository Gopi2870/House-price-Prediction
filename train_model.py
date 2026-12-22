import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

from training_config import (
    DEFAULT_RANDOM_STATE,
    DEFAULT_TEST_SIZE,
    TARGET_COLUMN,
    TRAINING_FEATURES,
    validate_training_config,
)

df = pd.read_csv("AmesHousing.csv")

validate_training_config(DEFAULT_TEST_SIZE, DEFAULT_RANDOM_STATE)

X = df[TRAINING_FEATURES]
y = df[TARGET_COLUMN]

X = X.fillna(0)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=DEFAULT_TEST_SIZE, random_state=DEFAULT_RANDOM_STATE
)

model = LinearRegression()
model.fit(X_train, y_train)

print(model.score(X_test, y_test))

with open("house_price_model.pkl", "wb") as f:
    pickle.dump(model, f)