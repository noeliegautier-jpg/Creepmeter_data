# -*- coding: utf-8 -*-
"""
Created on Wed May 13 12:21:50 2026

@author: Noélie
"""
import configure_data
import compute_cut
import output_graph
import os 


#C:\Users\Noélie\OneDrive\Bureau\Données\DATA\Ross Road Creepmeter\RossRoad_2010_2026.txt
#C:\Users\Noélie\OneDrive\Bureau\Données\DATA\.h5\RR45_standardised.h5

config = {
    "path": r"C:\Users\Noélie\OneDrive\Bureau\Données\DATA\Ross Road Creepmeter\RossRoad_2010_2026.txt",
    "time_start": "04/13/26",
    "time_end": "",
    "pick_start": "",
    "pick_end": ""
}

path = config["path"]
time_start = config["time_start"]
time_end = config["time_end"]
pick_start = config["pick_start"]
pick_end = config["pick_end"]
#type of file

extension = os.path.splitext(path)[1].lower() 

if extension == '.h5':
    creepmeter = configure_data.read_hdf5(path)
elif extension == '.txt':
    creepmeter = configure_data.read_txt(path)
     
print('Data read, ok')

    
time_cut, slip_cut = compute_cut.time_series_cut(creepmeter, time_start, time_end)

print('Filtered data, ok')


output_graph.graph_time_series(time_cut, slip_cut, pick_start, pick_end)

print('Graph, ok')
