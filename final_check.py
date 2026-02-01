import sys
import os

print('\n?? 1. SCRIPT STARTED!')

# Setup Path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(current_dir, 'passenger_backend'))

try:
    from passenger_backend.database import SessionLocal
    from passenger_backend.logic import find_routes
    print('? 2. IMPORTS WORK')
except Exception as e:
    print(f'? IMPORT ERROR: {e}')
    exit()

def run():
    db = SessionLocal()
    print('?? 3. SEARCHING TVC -> ERS...')
    results = find_routes(db, 'TVC', 'ERS', '2025-10-25')
    
    if not results:
        print('?? 0 TRAINS FOUND')
    else:
        print(f'? FOUND {len(results)} TRAINS')
        for r in results:
             # Check for 16321
             status = '? BAD' if r['train_no'] == '16321' else '? OK'
             print(f'{r['train_no']} | {status} | {r['train_name']}')

if __name__ == '__main__':
    run()
