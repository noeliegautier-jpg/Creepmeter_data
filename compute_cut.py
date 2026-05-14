# -*- coding: utf-8 -*-
"""
Created on Wed May 13 11:16:52 2026

@author: Noélie
"""



import pandas as pd

def time_series_cut(creepmeter, time_start, time_end=None):
    """Filter the data between time_start and time_end."""
    time_start = pd.to_datetime(time_start, dayfirst=False, errors='coerce')
    if not time_end:
        time_end = creepmeter.time.max()
    else:
        time_end = pd.to_datetime(time_end, dayfirst=False, errors='coerce')

    mask = (creepmeter.time >= time_start) & (creepmeter.time <= time_end)
    
    slip_cut = creepmeter.slip[mask]
    time_cut = creepmeter.time[mask]
    
    print(f"Time range: {time_start} to {time_end}")
    print(f"Creepmeter time min/max: {creepmeter.time.min()}, {creepmeter.time.max()}")
    print(f"Mask sum: {mask.sum()}")  # Should be > 0
    
    return time_cut, slip_cut



    
    
    