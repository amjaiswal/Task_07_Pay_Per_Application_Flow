import joblib

def save_model(model_data, path):
    joblib.dump(model_data, path)

def load_model(path):
    return joblib.load(path)