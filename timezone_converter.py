#!/usr/bin/env python3
"""
Timezone Converter Script
Shows a list of timezones and converts the current time to your local time.
"""

from datetime import datetime
from zoneinfo import ZoneInfo
import sys
try:
    import zoneinfo
except ImportError:
    # Fallback for older Python versions
    import pytz as zoneinfo

def get_major_timezones():
    """Return a curated list of major world timezones"""
    major_timezones = [
        'UTC',
        'US/Eastern',
        'US/Central', 
        'US/Mountain',
        'US/Pacific',
        'US/Alaska',
        'US/Hawaii',
        'Europe/London',
        'Europe/Paris',
        'Europe/Berlin',
        'Europe/Moscow',
        'Asia/Tokyo',
        'Asia/Shanghai',
        'Asia/Kolkata',
        'Asia/Dubai',
        'Australia/Sydney',
        'Australia/Melbourne',
        'Pacific/Auckland',
        'America/Toronto',
        'America/Vancouver',
        'America/Mexico_City',
        'America/Sao_Paulo',
        'America/Buenos_Aires',
        'Africa/Cairo',
        'Africa/Johannesburg',
    ]
    return major_timezones

def get_display_name(tz_name):
    names = {
        'Asia/Kolkata': 'India',
    }
    return names.get(tz_name, tz_name)

def display_timezone_conversions():
    """Display current time in various timezones compared to local time"""
    
    # Get current UTC time
    utc_now = datetime.now(ZoneInfo('UTC'))
    
    # Get local time
    local_now = datetime.now()
    
    print("=" * 60)
    print("TIMEZONE CONVERTER")
    print("=" * 60)
    print(f"Your local time: {local_now.strftime('%Y-%m-%d %I:%M:%S %p %Z')}")
    print(f"UTC time: {utc_now.strftime('%Y-%m-%d %I:%M:%S %p %Z')}")
    print("=" * 60)
    print()
    
    # Get major timezones
    major_timezones = get_major_timezones()
    
    print(f"{'TIMEZONE':<25} {'LOCAL TIME':<25} {'OFFSET':<10}")
    print("-" * 60)
    
    for tz_name in major_timezones:
        try:
            tz_time = utc_now.astimezone(ZoneInfo(tz_name))
            
            # Calculate offset from local time
            local_offset = local_now.utcoffset()
            tz_offset = tz_time.utcoffset()
            
            if local_offset is None:
                local_offset_hours = 0
            else:
                local_offset_hours = local_offset.total_seconds() / 3600
            
            if tz_offset is None:
                tz_offset_hours = 0
            else:
                tz_offset_hours = tz_offset.total_seconds() / 3600
            
            offset_diff = tz_offset_hours - local_offset_hours
            offset_str = f"{offset_diff:+.0f}h" if offset_diff != 0 else "0h"
            
            print(f"{get_display_name(tz_name):<25} {tz_time.strftime('%Y-%m-%d %I:%M:%S %p'):<25} {offset_str:<10}")
            
        except Exception as e:
            print(f"{get_display_name(tz_name):<25} {'Error loading timezone':<25} {'N/A':<10}")

def search_timezones(search_term):
    """Search for timezones containing the search term"""
    # Get a list of common timezone names
    common_timezones = [
        'UTC', 'US/Eastern', 'US/Central', 'US/Mountain', 'US/Pacific', 'US/Alaska', 'US/Hawaii',
        'Europe/London', 'Europe/Paris', 'Europe/Berlin', 'Europe/Moscow', 'Europe/Rome', 'Europe/Madrid',
        'Asia/Tokyo', 'Asia/Shanghai', 'Asia/Kolkata', 'Asia/Dubai', 'Asia/Hong_Kong', 'Asia/Seoul',
        'Australia/Sydney', 'Australia/Melbourne', 'Pacific/Auckland', 'America/Toronto', 'America/Vancouver',
        'America/Mexico_City', 'America/Sao_Paulo', 'America/Buenos_Aires', 'Africa/Cairo', 'Africa/Johannesburg',
        'America/New_York', 'America/Chicago', 'America/Denver', 'America/Los_Angeles', 'America/Anchorage',
        'Pacific/Honolulu', 'Europe/Dublin', 'Europe/Amsterdam', 'Europe/Vienna', 'Europe/Stockholm',
        'Asia/Singapore', 'Asia/Bangkok', 'Asia/Jakarta', 'Asia/Manila', 'Australia/Perth', 'Pacific/Fiji'
    ]
    
    matching_timezones = [tz for tz in common_timezones if search_term.lower() in tz.lower()]
    
    if not matching_timezones:
        print(f"No timezones found containing '{search_term}'")
        return
    
    print(f"\nTimezones containing '{search_term}':")
    print("-" * 40)
    
    utc_now = datetime.now(ZoneInfo('UTC'))
    
    for tz_name in sorted(matching_timezones):
        try:
            tz_time = utc_now.astimezone(ZoneInfo(tz_name))
            print(f"{get_display_name(tz_name):<30} {tz_time.strftime('%I:%M:%S %p')}")
        except:
            print(f"{get_display_name(tz_name):<30} {'Error'}")

def main():
    """Main function to run the timezone converter"""
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--search" and len(sys.argv) > 2:
            search_timezones(sys.argv[2])
        elif sys.argv[1] == "--help" or sys.argv[1] == "-h":
            print("Timezone Converter Usage:")
            print("  tz                           # Show major timezones")
            print("  tz --search TERM             # Search for timezones")
            print("  tz --help                    # Show this help")
        else:
            print("Unknown option. Use --help for usage information.")
    else:
        display_timezone_conversions()

if __name__ == "__main__":
    main()
