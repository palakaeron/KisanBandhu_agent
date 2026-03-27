#!/usr/bin/env python3
"""
Interactive CLI for Kisan Bandhu Agent
Ask agricultural queries and get instant advice
"""

from kisan_bandhu.agent.orchestrator import get_orchestrator_agent
import sys
import requests
import json

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

def get_location_from_ip():
    """Get approximate location from IP address"""
    try:
        response = requests.get('http://ip-api.com/json/', timeout=5)
        data = response.json()
        if data.get('status') == 'success':
            return {
                'district': data.get('city', 'Unknown'),
                'lat': data.get('lat', 30.3165),
                'lon': data.get('lon', 78.0322),
                'region': data.get('regionName', 'Uttarakhand')
            }
    except Exception as e:
        print(f"Could not auto-detect location: {e}")
    return None

def main():
    print("=" * 70)
    print("KISAN BANDHU - Agricultural Advisory Agent")
    print("=" * 70)
    print("\nInitializing agent...")
    
    agent = get_orchestrator_agent()
    
    print("\nReady! Ask your agricultural questions.")
    print("Type 'quit' or 'exit' to stop.")
    print("Type 'auto' for district to auto-detect your location.\n")
    
    while True:
        try:
            # Get district and location
            district_input = input("Enter your district (e.g., Dehradun, Almora) or 'auto': ").strip()
            if district_input.lower() in ['quit', 'exit']:
                print("Thank you for using Kisan Bandhu!")
                break
            
            if district_input.lower() == 'auto':
                print("Detecting your location...")
                location = get_location_from_ip()
                if location:
                    district = location['district']
                    lat = location['lat']
                    lon = location['lon']
                    print(f"Auto-detected: {district}, {location['region']} (Lat: {lat:.4f}, Lon: {lon:.4f})")
                else:
                    print("Auto-detection failed. Please enter manually.")
                    continue
            else:
                district = district_input
                lat = input("Enter latitude (e.g., 30.3165): ").strip()
                try:
                    lat = float(lat)
                except ValueError:
                    print("Invalid latitude. Please enter a number.\n")
                    continue
                
                lon = input("Enter longitude (e.g., 78.0322): ").strip()
                try:
                    lon = float(lon)
                except ValueError:
                    print("Invalid longitude. Please enter a number.\n")
                    continue
            
            query = input("Your question: ").strip()
            if not query:
                print("Please enter a question.\n")
                continue
            
            if query.lower() in ['quit', 'exit']:
                print("Thank you for using Kisan Bandhu!")
                break
            
            # Format input for agent
            full_input = f"Location: {district} (Lat: {lat}, Lon: {lon}). Farmer query: {query}"
            
            print("\nProcessing... please wait")
            print("-" * 70)
            
            # Get agent response
            response = agent.invoke({"input": full_input})
            
            print("\nADVICE:")
            print(response["output"])
            print("-" * 70 + "\n")
            
        except KeyboardInterrupt:
            print("\n\nThank you for using Kisan Bandhu!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Please try again.\n")

if __name__ == "__main__":
    main()
