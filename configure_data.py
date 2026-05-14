# -*- coding: utf-8 -*-
"""
Created on Wed May 13 10:44:29 2026

@author: Noélie

"""

import h5py
import os
import pandas as pd
import numpy as np


class Creepmeter:
    """"Classify the creepmeter data."""
    
    def __init__(self, station_name, slip, time, lon, lat):
        self.station = station_name #station name, str
        self.slip = slip #slip in mm, float
        self.time = time #time in UTM, str or dt
        self.longitude = lon #lon in degrees
        self.latitude = lat #lat in degrees
        
    pass


def read_txt(path):
    """Read the text file and return a Creepmeter class instance."""
    path = os.path.normpath(path)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Le fichier {path} n'existe pas.")
    
    txtfile = pd.read_csv(path, sep=',')

    time_col = None
    mm_col = None

    for col in txtfile.columns:
        if 'time' in col.lower():
            time_col = col
        if 'mm' in col.lower():
            mm_col = col

    if time_col is None or mm_col is None:
        return ValueError("No 'time' and 'mm' in the file.")
    
    time = pd.to_datetime(txtfile[time_col], format='%m/%d/%y %H:%M:%S')


    slip = txtfile[mm_col].values 
    
    creepmeter = Creepmeter(
        station_name = None,
        slip = slip,
        time = time,
        lon = None,
        lat = None
    )
    return creepmeter
    
            




def read_hdf5(path):
    """Read the HDF5 file and return a Creepmeter class instance."""
    path = os.path.normpath(path)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Le fichier {path} n'existe pas.")

    with h5py.File(path, 'r', swmr=True) as hdf5file:
        for key in hdf5file.keys():
            
            if '_combined' in key:
    
                station_name = key.split('_')[0]
                data = hdf5file[key]
                data_keys = list(data.keys())
                
                slip = data[data_keys[0]][:]
                time = pd.to_datetime(data[data_keys[1]][:].astype(str))
                
                obliquity = hdf5file.attrs['obliquity']
                lon = hdf5file.attrs['longitude']
                lat = hdf5file.attrs['latitude']
    
                slip = slip / np.cos(
                    np.radians(obliquity)
                )
    
                creepmeter = Creepmeter(
                    station_name,
                    slip,
                    time,
                    lon,
                    lat
                )
    
                
   
    print('done reading')
    return creepmeter

#print(read_hdf5(os.path.join(r'C:\Users\Noélie\OneDrive\Bureau\Données\DATA\.h5\RR45_standardised.h5')))

#print(read_txt(r"C:\Users\Noélie\OneDrive\Bureau\Données\DATA\Ross Road Creepmeter\RossRoad_2010_2026.txt"))
        
