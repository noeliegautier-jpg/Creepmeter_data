# -*- coding: utf-8 -*-
"""
Created on Wed May 13 12:18:11 2026

@author: Noélie
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def graph_time_series(time_cut, slip_cut, pick_start=None, pick_end=None):
    """Plot the creepmeter measurements and include picks if they exist."""
    if len(time_cut) == 0 or len(slip_cut) == 0:
        return

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.scatter(time_cut, slip_cut, s=5, color='blue', label='Creepmeter')

    
    if pick_start and pick_end and pick_start != "" and pick_end != "":
        p_start = pd.to_datetime(pick_start)
        p_end = pd.to_datetime(pick_end)
        mask_pick = (time_cut >= p_start) & (time_cut <= p_end)
        ax.plot(time_cut[mask_pick], slip_cut[mask_pick], color='red', linewidth=2)
        ax.axvline(x=p_start, color='red', linestyle='--', label="Duration pick")
        ax.axvline(x=p_end, color='red', linestyle='--')

    """Configure the plot axes and format time locators dynamically."""
    duration = time_cut.max() - time_cut.min()
    
    if duration.days < 2:
        major_locator = mdates.HourLocator(interval=3)
        major_formatter = mdates.DateFormatter('%H:%M\n%d/%m')
    elif duration.days < 30:
        major_locator = mdates.DayLocator(interval=2)
        major_formatter = mdates.DateFormatter('%d/%m/%y')
    else:
        major_locator = mdates.DayLocator(interval=15)
        major_formatter = mdates.DateFormatter('%d/%m/%y')
    
    ax.xaxis.set_major_locator(major_locator)
    ax.xaxis.set_major_formatter(major_formatter)
    
    
    ax.set_xlim(time_cut.min(), time_cut.max())
    ax.set_ylabel("Slip (mm)")
    ax.set_xlabel("Time")
    ax.legend()
    
    plt.xticks(rotation=45, ha='right')
    ax.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.xticks(rotation=45)
    
    return plt.show()