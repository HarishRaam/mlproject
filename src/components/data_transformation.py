import sys
import os
import numpy as np
import pandas as pd

from dataclasses import dataclass
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.exception import CustomException
from src.logger import logging
from src.utils import save_object

@dataclass
class DataTransformationConfig:
    preprocessor_obj_file_path = os.path.join('artifacts', 'preprocessor.pkl')
    

class DataTransformation:
    
    def __init__(self):
        self.data_transformation_config = DataTransformationConfig()
        
    def get_data_transformer_obj(self):
        
        '''
        Docstring for get_data_transformer_obj
        
        :param self: This function is responsible for data transformation
        '''
        try:
            numerical_columns = ['reading_score', 'writing_score']
            categorical_columns = ['gender', 'race_ethnicity', 'parental_level_of_education', 'lunch', 'test_preparation_course']
            
            num_pipeline = Pipeline(
                steps = [
                    ("imputer", SimpleImputer(strategy='median')),
                    ("scaler", StandardScaler())
                ]
            )
            
            cat_pipeline = Pipeline(
                steps = [
                    ('imputer', SimpleImputer(strategy='most_frequent')),
                    ('encoder', OneHotEncoder())
                ]
            )
            
            logging.info(f'Numerical columns - {numerical_columns}')
            logging.info(f'Categorical columns - {categorical_columns}')
            
            preprocessor = ColumnTransformer([
                ("num_pipeline", num_pipeline, numerical_columns),
                ("cat_pipeline", cat_pipeline, categorical_columns)  
            ])
            
            return preprocessor
            
        except Exception as e:
            raise CustomException(e, sys)
        
    def initiate_data_transformation(self, train_path, test_path):
        
        try:
            train_data = pd.read_csv(train_path)
            test_data = pd.read_csv(test_path)
            
            logging.info('Read train and test data complete')
            
            logging.info('Fetching preprocessor object')
            
            preprocessor_obj = self.get_data_transformer_obj()
            
            target_column_name = 'math_score'

            
            input_feature_train_df = train_data.drop(columns = [target_column_name])
            target_feature_train_df = train_data[target_column_name]
            
            input_feature_test_df = test_data.drop(columns = [target_column_name])
            target_feature_test_df = test_data[target_column_name]
            
            logging.info(f'Applying preprocessor object on train and test datasets')
            
            input_feature_train_arr = preprocessor_obj.fit_transform(input_feature_train_df)
            input_feature_test_arr = preprocessor_obj.transform(input_feature_test_df)
            
            train_arr = np.c_[input_feature_train_arr, np.array(target_feature_train_df)]
            test_arr = np.c_[input_feature_test_arr, np.array(target_feature_test_df)]
            
            save_object(
                file_path = self.data_transformation_config.preprocessor_obj_file_path, 
                obj = preprocessor_obj
                )
            logging.info(f"Saved Preprocessor object")
            
            return train_arr, test_arr, self.data_transformation_config.preprocessor_obj_file_path
            
        except Exception as e:
            raise CustomException(e, sys)
        