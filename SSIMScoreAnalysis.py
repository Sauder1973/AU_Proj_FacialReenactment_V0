# -*- coding: utf-8 -*-
"""
SSIM - In Cluster and Between Cluster Analysis

@author: WesSa
"""


import torch
from torch import nn
from tqdm.auto import tqdm

import torchvision
from torchvision import transforms
import torchvision.transforms as T
from torchvision.datasets import MNIST
from torchvision.utils import make_grid
from torchvision.transforms import Resize


from torch.utils.data import Dataset
from torch.utils.data import DataLoader

import matplotlib.pyplot as plt
import random

from PIL import Image
import os

import pandas as pd
import numpy as np



import glob
import cv2
from sys import argv

import sewar as simu
from sewar.full_ref import mse, rmse, psnr, uqi, ssim, ergas, scc, rase, sam, msssim, vifp
from skimage.metrics import structural_similarity as ssim2


import pickle


# Root directory for dataset

    

#dirForPics = "F:/Project_FacialReenactmentOutputs/Actor_12/FacesOut_2022_02_11_HR_01_result_LeftEye/"
#dirForPics = "F:/Project_FacialReenactmentOutputs/Actor_12/FacesOut_2022_02_11_HR_01_result_Mouth/"

# Cluster Result Directories:
    
pathForMouthClusters = 'F:\Project_FacialReenactmentOutputs\Actor_12\FacesOut_2022_02_26_HR_2049_OutFinal\ClusterResults\ClusterResults_2022_03_19_HR_1228_Mouth\SSIM_Measures_Results\ResultDict_Mouth.pkl'


with open(pathForMouthClusters, 'rb') as f:
    dataResult = pickle.load(f)

pathForMouthClusters = 'F:\Project_FacialReenactmentOutputs\Actor_12\FacesOut_2022_02_26_HR_2049_OutFinal\ClusterResults\ClusterResults_2022_03_19_HR_1228_Mouth\SSIM_Measures_Results\SSIM2_ResultMatrixDict_Mouth.pkl'


with open(pathForMouthClusters, 'rb') as f:
    dataSSIM2_Result = pickle.load(f)
    
with open(pathForMouthClusters, 'rb') as f:
    pickle.load(f)
    
with open(pathForMouthClusters, 'rb') as f:
    pickle.load(f)    
    
    
test_img = dataResult[1]
test_img['Images'][1]
    
plt.imshow(test_img['Images'][1], interpolation='nearest')
plt.show()