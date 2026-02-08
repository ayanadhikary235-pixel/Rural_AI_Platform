import pandas as pd
import tensorflow as tf

df = pd.read_csv("data/soil.csv")
X = df[["ph","moisture","nitrogen","rainfall"]]
y = df["recommended_crop_id"]

model = tf.keras.Sequential([
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(len(y.unique()), activation="softmax")
])

model.compile(optimizer="adam",
              loss="sparse_categorical_crossentropy",
              metrics=["accuracy"])

model.fit(X, y, epochs=10)
model.save("models/crop_model")
