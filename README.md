# Timezone Converter

A simple Python script to display current time across major world timezones and search for specific timezone information.

## Features

- 📅 Display current time in major world timezones
- 🔍 Search for specific timezones 
- 🕐 Calculate time offset differences from your local time
- 🌍 Support for major cities and regions worldwide
- 💻 Simple command-line interface

## Requirements

- Python 3.9+ (uses `zoneinfo` module)
- For Python < 3.9: `pytz` package (automatically handled as fallback)

## Installation

1. Clone or download the script:
   ```bash
   wget https://your-repo/timezone_converter.py
   # or
   git clone https://your-repo.git
   ```

2. Make it executable (optional):
   ```bash
   chmod +x timezone_converter.py
   ```

3. For system-wide access, you can create an alias or symlink:
   ```bash
   # Add to your ~/.bashrc or ~/.zshrc
   alias tz='python3 /path/to/timezone_converter.py'
   ```

## Usage

### Basic Usage - Show All Major Timezones

```bash
python3 timezone_converter.py
```

This displays a formatted table showing:
- Your local time
- UTC time
- Current time in major world timezones
- Time offset difference from your local time

Example output:
```
============================================================
TIMEZONE CONVERTER
============================================================
Your local time: 2024-09-04 05:45:32 PM EDT
UTC time: 2024-09-04 09:45:32 PM UTC
============================================================

TIMEZONE                  LOCAL TIME                OFFSET    
------------------------------------------------------------
UTC                       2024-09-04 09:45:32 PM   +4h       
US/Eastern                2024-09-04 05:45:32 PM   0h        
US/Central                2024-09-04 04:45:32 PM   -1h       
US/Mountain               2024-09-04 03:45:32 PM   -2h       
US/Pacific                2024-09-04 02:45:32 PM   -3h       
...
```

### Search for Specific Timezones

```bash
python3 timezone_converter.py --search TERM
```

Examples:
```bash
# Search for European timezones
python3 timezone_converter.py --search europe

# Search for US timezones
python3 timezone_converter.py --search us

# Search for Asian timezones
python3 timezone_converter.py --search asia
```

### Help

```bash
python3 timezone_converter.py --help
```

## Supported Timezones

The script includes major timezones from around the world:

### Americas
- US/Eastern, US/Central, US/Mountain, US/Pacific
- US/Alaska, US/Hawaii
- America/Toronto, America/Vancouver
- America/Mexico_City, America/Sao_Paulo
- America/Buenos_Aires

### Europe
- Europe/London, Europe/Paris, Europe/Berlin
- Europe/Moscow

### Asia-Pacific  
- Asia/Tokyo, Asia/Shanghai, Asia/Kolkata
- Asia/Dubai
- Australia/Sydney, Australia/Melbourne
- Pacific/Auckland

### Africa
- Africa/Cairo, Africa/Johannesburg

## Code Structure

The script consists of four main functions:

- `get_major_timezones()`: Returns a curated list of major world timezones
- `get_display_name()`: Provides friendly display names for certain timezones
- `display_timezone_conversions()`: Shows formatted table of all major timezones
- `search_timezones()`: Searches and displays matching timezones
- `main()`: Handles command-line arguments and program flow

## Python Version Compatibility

The script is designed to work with:
- **Python 3.9+**: Uses the built-in `zoneinfo` module
- **Python < 3.9**: Automatically falls back to `pytz` package

For older Python versions, install pytz:
```bash
pip install pytz
```

## Examples

### Daily Standup Times
Quickly check what time your 9 AM EST standup is in other locations:
```bash
python3 timezone_converter.py --search us
```

### International Meeting Planning
See current time across major business centers:
```bash
python3 timezone_converter.py
```

### Travel Planning
Check time in your destination:
```bash
python3 timezone_converter.py --search tokyo
```

## Contributing

Feel free to:
- Add more timezones to the major_timezones list
- Improve the display formatting
- Add new features like specific time conversion
- Submit bug reports or feature requests

## License

This project is open source. Feel free to use, modify, and distribute as needed.

## Troubleshooting

### "No timezones found" message
- Check your search term spelling
- Try broader search terms (e.g., "us" instead of "eastern")

### Import errors
- Ensure Python 3.9+ or install `pytz` for older versions
- Check that your Python installation includes the `zoneinfo` module

### Timezone display errors
- Some timezones may not be available on all systems
- The script gracefully handles missing timezones with error messages
