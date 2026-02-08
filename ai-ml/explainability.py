import shap

def explain(model, X):
    explainer = shap.KernelExplainer(model.predict, X)
    return explainer.shap_values(X)
