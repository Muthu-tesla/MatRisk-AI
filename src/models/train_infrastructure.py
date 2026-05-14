import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class InfrastructureModelTrainer:
    def __init__(self, data_path: str = 'data/raw/DS3_infrastructure_bridges_5000.csv'):
        self.data_path = data_path
        self.model = None
        os.makedirs('data/outputs/models', exist_ok=True)
        
    def load_and_prepare_data(self):
        logger.info(f"Loading data from {self.data_path}")
        df = pd.read_csv(self.data_path)
        
        # Simplified preprocessing
        # Let's assume we want to predict "Condition" or simulate a "Failure Risk" flag
        
        # Check if Condition column exists
        cond_cols = [c for c in df.columns if 'condition' in c.lower()]
        
        if cond_cols:
            target_col = cond_cols[0]
        else:
            # Create a mock target for demonstration if not found
            df['Failure_Risk'] = np.random.choice([0, 1], size=len(df), p=[0.8, 0.2])
            target_col = 'Failure_Risk'
            
        # Convert target to string/categories if it's not numeric classification
        # For simplicity, just use numeric columns as features
        num_df = df.select_dtypes(include=[np.number]).dropna()
        
        if target_col in num_df.columns:
            y = num_df[target_col]
            X = num_df.drop(columns=[target_col])
        else:
            # if target is categorical
            y = df[target_col]
            X = num_df
            # Align rows
            y = y.loc[X.index]
            
        logger.info(f"Features: {list(X.columns)}")
        logger.info(f"Target: {target_col}")
        
        return train_test_split(X, y, test_size=0.2, random_state=42)
        
    def train_random_forest(self, X_train, y_train):
        logger.info("Training Random Forest Classifier...")
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model.fit(X_train, y_train)
        return self.model
        
    def evaluate(self, X_test, y_test):
        if not self.model:
            logger.error("Model not trained yet.")
            return
            
        preds = self.model.predict(X_test)
        acc = accuracy_score(y_test, preds)
        logger.info(f"Accuracy: {acc:.4f}")
        logger.info(f"Classification Report:\n{classification_report(y_test, preds)}")
        
    def save_model(self):
        if self.model:
            path = 'data/outputs/models/infrastructure_rf.pkl'
            joblib.dump(self.model, path)
            logger.info(f"Model saved to {path}")

def run_infrastructure_pipeline():
    trainer = InfrastructureModelTrainer()
    X_train, X_test, y_train, y_test = trainer.load_and_prepare_data()
    
    trainer.train_random_forest(X_train, y_train)
    trainer.evaluate(X_test, y_test)
    trainer.save_model()

if __name__ == "__main__":
    run_infrastructure_pipeline()
