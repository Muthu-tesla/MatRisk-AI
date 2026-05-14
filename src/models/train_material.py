import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import xgboost as xgb
import lightgbm as lgb
import joblib
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class MaterialModelTrainer:
    def __init__(self, data_path: str = 'data/raw/DS1_material_properties_5500.csv'):
        self.data_path = data_path
        self.models = {}
        os.makedirs('data/outputs/models', exist_ok=True)
        
    def load_and_prepare_data(self):
        logger.info(f"Loading data from {self.data_path}")
        df = pd.read_csv(self.data_path)
        
        # Basic preprocessing
        # For simplicity, let's predict 'Bulk modulus' based on other numeric features
        # In a real scenario, features and targets are carefully selected
        
        # Handle missing values
        num_df = df.select_dtypes(include=[np.number]).dropna()
        
        if 'Bulk modulus' not in num_df.columns:
            logger.error("'Bulk modulus' not found in dataset. Using first numeric column as target.")
            target_col = num_df.columns[0]
        else:
            target_col = 'Bulk modulus'
            
        X = num_df.drop(columns=[target_col])
        y = num_df[target_col]
        
        logger.info(f"Features: {list(X.columns)}")
        logger.info(f"Target: {target_col}")
        
        return train_test_split(X, y, test_size=0.2, random_state=42)
        
    def train_xgboost(self, X_train, y_train):
        logger.info("Training XGBoost Regressor...")
        model = xgb.XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
        model.fit(X_train, y_train)
        self.models['xgboost'] = model
        return model
        
    def evaluate(self, model, X_test, y_test, model_name):
        preds = model.predict(X_test)
        mse = mean_squared_error(y_test, preds)
        r2 = r2_score(y_test, preds)
        logger.info(f"{model_name} Performance -> MSE: {mse:.4f}, R2: {r2:.4f}")
        return mse, r2
        
    def save_model(self, model_name):
        model = self.models.get(model_name)
        if model:
            path = f'data/outputs/models/material_{model_name}.pkl'
            joblib.dump(model, path)
            logger.info(f"Model saved to {path}")

def run_material_pipeline():
    trainer = MaterialModelTrainer()
    X_train, X_test, y_train, y_test = trainer.load_and_prepare_data()
    
    xgb_model = trainer.train_xgboost(X_train, y_train)
    trainer.evaluate(xgb_model, X_test, y_test, "XGBoost")
    trainer.save_model("xgboost")

if __name__ == "__main__":
    run_material_pipeline()
