import os
import sys
from dataclasses import dataclass

from catboost import CatBoostRegressor
from sklearn.ensemble import (
    RandomForestRegressor, 
    AdaBoostRegressor, 
    GradientBoostingRegressor)

from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor

from sklearn.metrics import r2_score

from src.exception import CustomException
from src.logger import logging
from src.utils import save_object, evaluate_models

@dataclass
class ModelTrainerConfig:
    trained_model_file_path = os.path.join('artifacts', 'model.pkl')

class ModelTrainer:
    
    def __init__(self):
        logging.info("Starting model trainer")
        self.model_trainer_config = ModelTrainerConfig()
        
    def initiate_model_trainer(self, train_arr, test_arr):
        
        try:
            logging.info('Splitting the data into test and train datasets')
            
            X_train, y_train, X_test, y_test = (
                train_arr[:, :-1],
                train_arr[:, -1],
                test_arr[:, :-1],
                test_arr[:, -1]
            )
            
            models = {
                "Random Forest": RandomForestRegressor(),
                "Decision Tree": DecisionTreeRegressor(),
                "Gradient Boosting": GradientBoostingRegressor(),
                "Linear Regression": LinearRegression(),
                "XGBRegressor": XGBRegressor(),
                "CatBoosting Regressor": CatBoostRegressor(verbose=False),
                "AdaBoost Regressor": AdaBoostRegressor(),
            }
            
            model_report:dict = evaluate_models(
                X_train = X_train, 
                y_train = y_train, 
                X_test = X_test, 
                y_test = y_test, 
                models = models
                )
            
            logging.info("Indentified best model")
            #Get the best model score from dictionary
            best_score_model = max(model_report.items(), key=lambda item: item[1])
            
            best_model_name = best_score_model[0]
            best_model_score = best_score_model[1]
            best_model = models[best_model_name]
            
            
            if best_model_score < 0.6:
                raise CustomException("No best model found")
            
            logging.info("Best found model on both training and testing datasets")
            
            save_object(file_path=self.model_trainer_config.trained_model_file_path, obj=best_model)
            logging.info("Saved best model")
            
            prediction = best_model.predict(X_test)
            r_sqaured = r2_score(y_test, prediction)
            
            return best_model_name, r_sqaured
            
        except Exception as e:
            raise CustomException(e, sys)