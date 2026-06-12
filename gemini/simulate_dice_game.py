import random
import statistics

def simulate_game():
    MAX_VAL = 124
    last_roll = 0
    turn = 1
    
    while True:
        if last_roll == 0:
            success_rate = 1.0
        elif last_roll < 50:
            success_rate = 0.9 - (last_roll / 50) * 0.5
        else:
            success_rate = 0.4 * (1 - (last_roll - 50) / (MAX_VAL - 50))**2
            
        is_success = random.random() < success_rate
        
        if turn == 1:
            roll = random.randint(1, 6)
        elif is_success:
            min_next = last_roll + 1
            max_next = min(last_roll + 25, MAX_VAL)
            roll = random.randint(min_next, max_next)
        else:
            roll = random.randint(1, last_roll)
        
        if turn > 1 and roll <= last_roll:
            return last_roll
            
        last_roll = roll
        if last_roll == MAX_VAL:
            return last_roll
        turn += 1

def run_simulation(n=10000):
    scores = [simulate_game() for _ in range(n)]
    
    over_50 = sum(1 for s in scores if s >= 50)
    over_80 = sum(1 for s in scores if s >= 80)
    over_100 = sum(1 for s in scores if s >= 100)
    max_score = max(scores)
    avg_score = statistics.mean(scores)
    
    print(f"Simulation Results ({n} games):")
    print(f"Average Score: {avg_score:.2f}")
    print(f"Max Score: {max_score}")
    print(f"Reached 50+: {over_50} ({over_50/n*100:.1f}%)")
    print(f"Reached 80+: {over_80} ({over_80/n*100:.1f}%)")
    print(f"Reached 100+: {over_100} ({over_100/n*100:.1f}%)")
    
    # Bucket distribution
    buckets = {}
    for s in scores:
        b = (s // 10) * 10
        buckets[b] = buckets.get(b, 0) + 1
    
    print("\nScore Distribution:")
    for b in sorted(buckets.keys()):
        print(f"{b:3d}-{b+9:3d}: {'#' * (buckets[b] * 50 // n)}")

if __name__ == "__main__":
    run_simulation()
