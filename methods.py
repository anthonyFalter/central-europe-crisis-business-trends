import pandas as pd
import os

file_path = './dataset/'

# FUNC for searching a dataset
def findDataset(keyword): 
    keyword_lower = keyword.lower() # convert to lowercase for precise matching
    
    for file in os.listdir(file_path):
        if file.endswith('.csv') and keyword_lower in file.lower():
            return file_path+file    
        
# Search for a dataset using keyword (if you have multiple business trends)
def loadDataset(search_terms):
    for csv in search_terms:
        dataset = findDataset(csv)
        if dataset:
            return pd.read_csv(dataset)
    return None