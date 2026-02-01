import sys
import os
from datetime import datetime

# Setup Path to find the backend code
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(current_dir, 'passenger_backend'))

try:
    from passenger_backend.database import SessionLocal
    from passenger_backend.logic import find_routes
    # We don't import Station model here to keep it simple, just logic
except ImportError:
    print("❌ ERROR: Could not import backend modules. Make sure you are in D:\\R-passenger")
    exit()

def run_interactive():
    db = SessionLocal()
    print("\n🚆 UNIVERSAL ROUTE CHECKER")
    print("---------------------------------")
    
    while True:
        print("\n👇 Enter Station Codes (or type 'q' to quit)")
        src = input("   FROM Station (e.g. CLT): ").upper().strip()
        if src == 'Q': break
        
        dst = input("   TO   Station (e.g. CAN): ").upper().strip()
        if dst == 'Q': break
        
        print(f"\n🔎 Searching: {src} -> {dst}...")
        
        # Run Logic
        # We use a fixed date to ensure we find trains
        results = find_routes(db, src, dst, "2025-10-25")
        
        if not results:
            print("   ⚠️ No direct trains found.")
        else:
            print(f"   ✅ Found {len(results)} trains:")
            print(f"   {'NUM':<8} | {'DEPART':<8} | {'ARRIVE':<8} | {'NAME'}")
            print("   " + "-"*60)
            for r in results:
                # Just show the first 35 chars of the name
                print(f"   {r['train_no']:<8} | {r['departs']:<8} | {r['arrives']:<8} | {r['train_name'][:35]}")
            print("   " + "-"*60)

if __name__ == "__main__":
    run_interactive()