import os
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DataLoader:
    def __init__(self, raw_data_dir: str = 'data/raw'):
        self.raw_data_dir = raw_data_dir
        
    def load_material_properties(self) -> pd.DataFrame:
        """Load material properties dataset."""
        path = os.path.join(self.raw_data_dir, 'DS1_material_properties_5500.csv')
        logger.info(f"Loading material properties from {path}")
        return pd.read_csv(path)
        
    def load_commodity_prices(self) -> pd.DataFrame:
        """Load commodity prices dataset."""
        path = os.path.join(self.raw_data_dir, 'DS2_commodity_prices_10yr.csv')
        logger.info(f"Loading commodity prices from {path}")
        return pd.read_csv(path)
        
    def load_infrastructure_bridges(self) -> pd.DataFrame:
        """Load infrastructure bridges dataset."""
        path = os.path.join(self.raw_data_dir, 'DS3_infrastructure_bridges_5000.csv')
        logger.info(f"Loading infrastructure bridges from {path}")
        return pd.read_csv(path)
        
    def load_crossdomain_features(self) -> pd.DataFrame:
        """Load cross-domain features dataset."""
        path = os.path.join(self.raw_data_dir, 'DS4_crossdomain_features_daily.csv')
        logger.info(f"Loading cross-domain features from {path}")
        return pd.read_csv(path)
        
    def load_element_prices(self) -> pd.DataFrame:
        """Load element prices dataset."""
        path = os.path.join(self.raw_data_dir, 'DS5_element_prices_monthly.csv')
        logger.info(f"Loading element prices from {path}")
        return pd.read_csv(path)
        
    def load_historical_failures(self) -> pd.DataFrame:
        """Load historical failures dataset."""
        path = os.path.join(self.raw_data_dir, 'DS6_historical_failures_2000.csv')
        logger.info(f"Loading historical failures from {path}")
        return pd.read_csv(path)

if __name__ == "__main__":
    # Test loading
    loader = DataLoader()
    try:
        df1 = loader.load_material_properties()
        print(f"Material properties loaded: {df1.shape}")
    except Exception as e:
        logger.error(f"Error loading datasets: {e}")
