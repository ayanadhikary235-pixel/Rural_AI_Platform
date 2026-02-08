import tensorflow as tf
import pandas as pd

df = pd.read_csv("data/weather.csv")
X = df[["temp","rainfall"]]
y = df["irrigation_need"]

model = tf.keras.Sequential([
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(1, activation="linear")
])

model.compile(optimizer="adam", loss="mse")
model.fit(X, y, epochs=10)
model.save("models/irrigation_model")
