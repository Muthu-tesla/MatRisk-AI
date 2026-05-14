import os
import pandas as pd
import logging

from src.data_prep.load import DataLoader
from src.data_prep.clean import DataCleaner
from src.data_prep.features import FeatureEngineer

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def run_data_pipeline():
    logger.info("Starting Data Engineering Pipeline...")
    
    loader = DataLoader()
    cleaner = DataCleaner()
    engineer = FeatureEngineer()
    
    # 1. Load Data
    try:
        mat_df = loader.load_material_properties()
        com_df = loader.load_commodity_prices()
        inf_df = loader.load_infrastructure_bridges()
        cross_df = loader.load_crossdomain_features()
        elem_df = loader.load_element_prices()
        fail_df = loader.load_historical_failures()
    except Exception as e:
        logger.error(f"Failed to load data: {e}")
        return
        
    # 2. Clean Data
    logger.info("Cleaning datasets...")
    mat_clean = cleaner.clean_material_properties(mat_df)
    
    # Assuming 'date' is a column, or just basic cleaning for others
    # For now, we apply basic cleaning.
    
    # 3. Feature Engineering
    logger.info("Engineering features...")
    mat_features = engineer.generate_material_features(mat_clean)
    
    # 4. Save Processed Data
    os.makedirs('data/processed', exist_ok=True)
    mat_features.to_csv('data/processed/material_properties_processed.csv', index=False)
    
    logger.info("Data Engineering Pipeline Completed. Processed data saved to 'data/processed/'")

if __name__ == "__main__":
    run_data_pipeline()
