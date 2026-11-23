"""Clase 01 HubIA — regresión lineal con sklearn (talla -> peso).

X debe ser 2D: (n_muestras, n_features). Con una sola feature: X.reshape(-1, 1) o df[["col"]].
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
import pandas as pd

# X, y ya cargados; asegurar X 2D
X = np.array(X).reshape(-1, 1)  # noqa: F821

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, shuffle=True, random_state=42  # noqa: F821
)

modelo = LinearRegression()  # solución cerrada (OLS), no gradient descent
modelo.fit(X_train, y_train)
print("w:", modelo.coef_)
print("b:", modelo.intercept_)

y_pred = modelo.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
print("MSE:", mse)
print("RMSE:", np.sqrt(mse))
print("R2 test:", r2_score(y_test, y_pred))
print("R2 train:", modelo.score(X_train, y_train))  # >> test => overfitting

comparacion = pd.DataFrame({"real": np.ravel(y_test), "predicho": np.ravel(y_pred)})
print(comparacion.head(10))

lo, hi = comparacion["real"].min(), comparacion["real"].max()
plt.scatter(comparacion["real"], comparacion["predicho"], alpha=0.6)
plt.plot([lo, hi], [lo, hi], "r--")
plt.xlabel("real")
plt.ylabel("predicho")
plt.title("Real vs predicho")
plt.show()
