import random

def play_game():
    MAX_VAL = 124
    last_roll = 0
    
    print(f"=== 최대 {MAX_VAL} 주사위 게임 시작! ===")
    print("첫 번째 굴림은 1~6 사이의 숫자가 나옵니다.")
    print("이후 굴림은 성공 시 이전 숫자보다 1~25만큼 큰 숫자가 나옵니다.")
    print("하지만 숫자가 높아질수록 실패할 확률이 '극단적'으로 높아집니다! (50점 주의)")
    
    turn = 1
    while True:
        input(f"\n[Turn {turn}] 주사위를 굴리려면 Enter를 누르세요...")
        
        # Calculate success probability
        if last_roll == 0:
            success_rate = 1.0 
        elif last_roll < 50:
            # Drop from 90% to 40%
            success_rate = 0.9 - (last_roll / 50) * 0.5
        else:
            # Extreme drop from 40% to 0% (using squared ratio)
            success_rate = 0.4 * (1 - (last_roll - 50) / (MAX_VAL - 50))**2
            
        is_success = random.random() < success_rate
        
        if turn == 1:
            roll = random.randint(1, 6)
        elif is_success:
            # Roll a higher number (1~25 increment)
            min_next = last_roll + 1
            max_next = min(last_roll + 25, MAX_VAL)
            roll = random.randint(min_next, max_next)
        else:
            # Roll a lower or equal number (Failure)
            roll = random.randint(1, last_roll)
        
        print(f"결과: {roll}")
        
        if turn > 1 and roll <= last_roll:
            print(f"이전 숫자({last_roll})보다 높지 않은 숫자({roll})가 나왔습니다! 탈락!")
            print(f"(현재 성공 확률: {success_rate*100:.1f}%)")
            break
            
        last_roll = roll
        print(f"성공! 현재 최고 숫자: {last_roll} (다음 성공 확률 예상: {success_rate*100:.1f}%)")
        
        if last_roll == MAX_VAL:
            print(f"축하합니다! 최대 수 {MAX_VAL}에 도달했습니다!")
            break
            
        turn += 1

    print("\n게임 종료!")
    print(f"총 {turn-1}번 성공하셨습니다.")

if __name__ == "__main__":
    play_game()
