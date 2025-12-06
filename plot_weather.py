import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def plot_weather():
    # Read the CSV file
    try:
        df = pd.read_csv("weather_bremen_oct_nov_2025.csv")
    except FileNotFoundError:
        print("Error: 'weather_bremen_oct_nov_2025.csv' not found. Please run fetch_weather.py first.")
        return

    # Convert Date column to datetime objects
    df['Date'] = pd.to_datetime(df['Date'])

    # Create the figure and axis
    fig, ax1 = plt.subplots(figsize=(12, 6))

    # Plot Temperature (Min and Max) on the left y-axis
    ax1.set_xlabel('Datum')
    ax1.set_ylabel('Temperatur (°C)', color='#555555')
    
    # Add 0°C line
    ax1.axhline(0, color='gray', linestyle=':', linewidth=1, alpha=0.7)
    
    # More subtle colors
    color_max = '#d65f5f' # Soft red
    color_min = '#5f8dd6' # Soft blue
    
    ax1.plot(df['Date'], df['Max Temp (°C)'], color=color_max, label='Max. Temp.', linestyle='-', linewidth=2)
    ax1.plot(df['Date'], df['Min Temp (°C)'], color=color_min, label='Min. Temp.', linestyle='-', linewidth=2)
    ax1.tick_params(axis='y', labelcolor='#555555')
    
    # Fill between min and max
    ax1.fill_between(df['Date'], df['Min Temp (°C)'], df['Max Temp (°C)'], color=color_max, alpha=0.1)

    # Create a second y-axis for Precipitation
    ax2 = ax1.twinx()
    ax2.set_ylabel('Niederschlag (mm)', color='#555555')
    ax2.bar(df['Date'], df['Precipitation (mm)'], color='#aaccff', alpha=0.5, label='Niederschlag', width=0.8)
    ax2.tick_params(axis='y', labelcolor='#555555')

    # Formatting the x-axis to show dates nicely
    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%d.%m.'))
    ax1.xaxis.set_major_locator(mdates.DayLocator(interval=5)) # Show every 5th day
    plt.gcf().autofmt_xdate() # Rotate date labels

    # Add month boundaries
    # Find dates that are the 1st of a month
    month_starts = df[df['Date'].dt.day == 1]['Date']
    for date in month_starts:
        ax1.axvline(date, color='gray', linestyle='--', linewidth=1, alpha=0.5)

    # Add Fieldwork Annotations
    try:
        fw_df = pd.read_csv("fieldwork_data.csv")
        fw_df['Date'] = pd.to_datetime(fw_df['Date'])
        
        first_fw = True
        for _, row in fw_df.iterrows():
            date = row['Date']
            plots = row['Plots']
            
            # Vertical line for fieldwork
            label = 'Pilzkartierung' if first_fw else None
            ax1.axvline(date, color='green', linestyle='-', linewidth=1.5, alpha=0.6, label=label)
            first_fw = False
            
            # Annotation
            # Place text near the top, slightly offset
            ax1.text(date, ax1.get_ylim()[1], f" Plots: {plots}", 
                     rotation=90, verticalalignment='top', horizontalalignment='right', 
                     fontsize=8, color='green', fontweight='bold')
            
    except FileNotFoundError:
        print("Warning: 'fieldwork_data.csv' not found. Skipping annotations.")

    # Add Totholzkartierung Dates
    deadwood_dates = ['2025-11-11', '2025-11-18', '2025-11-19', '2025-11-23', '2025-11-24', '2025-11-27']
    # Convert to datetime
    deadwood_dates = pd.to_datetime(deadwood_dates)
    
    # Plot lines
    # We plot the first one with a label for the legend, others without
    first_dw = True
    for date in deadwood_dates:
        label = 'Totholzkartierung' if first_dw else None
        ax1.axvline(date, color='purple', linestyle='-', linewidth=1.5, alpha=0.7, label=label)
        first_dw = False

    # Title and Layout
    plt.title('Wetter in Bremen, Obervieland (Okt-Nov 2025)')
    fig.tight_layout()
    
    # Combine legends
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    # framealpha steuert die Transparenz des Hintergrunds (0.0 = voll transparent, 1.0 = voll deckend)
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper right', framealpha=.95)

    # Add data source
    plt.figtext(1, 0.00, 'Wetterdaten von Open-Meteo.com', verticalalignment='bottom', horizontalalignment='right', fontsize=8, color='gray')

    # Save as PNG
    # Width 20 cm = 7.87 inches. Height e.g. 12 cm = 4.72 inches.
    fig.set_size_inches(7.87, 4.72) 
    output_filename = 'wetter_bremen_2025.png'
    plt.savefig(output_filename, dpi=300, bbox_inches='tight')
    print(f"Plot saved as {output_filename}")

    # Show the plot
    print("Displaying plot...")
    plt.show()

if __name__ == "__main__":
    plot_weather()
