# -*- coding: utf-8 -*-
"""
Created on Wed Oct  5 22:22:37 2022

@author: WesSa
"""


# Copy Files From One Directory to Another based on files in a list:

# Get list of files

import pandas as pd
import os, shutil



fileName = '"F:\Project_FacialReenactmentOutputs\Actor_12\FacesOUT_ForColabSession\FaceClusters.csv"'

fileName = 'F:\Project_FacialReenactmentOutputs\Actor_12\FacesOUT_ForColabSession\FaceClusters.csv'


filesOrig = pd.read_csv(fileName)
files = filesOrig['FileName']    
files = files.tolist()

source_Path = "F:\Project_FacialReenactmentOutputs\Actor_12\FacesOUT_ForColabSession\FullFace_2022_02_26_HR_2053\\"
dst_filePath =   "F:\Project_FacialReenactmentOutputs\Actor_12\FacesOUT_ForColabSession\FullFace_InClusters\\"



os.chdir(filePath)

for file in os.listdir(source_Path):
    print("Current File = " + file)
    
    if file in files :
        src_FilePath = source_Path + file
        print("File " + src_FilePath + " is in the list")
        #copy each file from source_filePath to dest_filePath
        
        shutil.copy(src_FilePath, dst_filePath)
    else:
        print("NOT IN LIST")
          
          

      
      
      type(files)
