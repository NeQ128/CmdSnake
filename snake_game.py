import curses  # 用於終端界面控制
import random  # 用於生成隨機食物位置

def setup_window():
    stdscr = curses.initscr()  # 初始化 curses 視窗
    curses.curs_set(0)  # 隱藏游標
    curses.noecho()  # 禁用回顯
    curses.raw()  # 設置為無緩衝模式
    max_h, max_w = stdscr.getmaxyx()  # 取得終端最大大小
    h, w = min(max_h, max_h), min(max_w, max_w)  # 限制地圖大小不超過終端大小
    win = curses.newwin(h, w, 0, 0)  # 創建新視窗，限制在固定範圍內
    win.keypad(1)  # 啟用鍵盤輸入
    win.timeout(50)  # 設置更新頻率，數值越小速度越快
    
    # 畫上邊框
    win.border('|', '|', '-', '-', '+', '+', '+', '+')
    
    return win, h, w  # 返回窗口與其大小

def generate_food(snake, h, w):
    food = None
    while food is None:
        nf = [random.randint(2, h-3), random.randint(2, w-3)]  # 確保食物不靠牆壁
        if nf not in snake:
            food = nf
    return food

def main(stdscr):
    win, h, w = setup_window()

    snake = [[h//2, w//4], [h//2, w//4 - 1], [h//2, w//4 - 2]]  # 初始化蛇的身體（由 3 個區塊組成）
    food = generate_food(snake, h, w)  # 隨機生成食物位置，確保不靠牆
    win.addch(food[0], food[1], '*')  # 在畫面上顯示食物
    
    key = curses.KEY_RIGHT  # 設置初始方向為向右
    score = 0  # 初始化分數
    speed = 50  # 設置遊戲速度
    
    while True:
        win.addstr(0, 2, f"Score: {score}")  # 顯示當前分數
        win.timeout(speed)  # 根據當前速度更新遊戲頻率
        
        next_key = win.getch()  # 讀取玩家輸入
        # 若無輸入則保持當前方向，並確保蛇不能反向移動
        if next_key in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
            if (key == curses.KEY_RIGHT and next_key != curses.KEY_LEFT) or \
               (key == curses.KEY_LEFT and next_key != curses.KEY_RIGHT) or \
               (key == curses.KEY_UP and next_key != curses.KEY_DOWN) or \
               (key == curses.KEY_DOWN and next_key != curses.KEY_UP):
                key = next_key  # 只有當按鍵不是反方向時才改變方向
        
        new_head = [snake[0][0], snake[0][1]]  # 設定新蛇頭的位置
        if key == curses.KEY_DOWN:
            new_head[0] += 1  # 向下移動
        elif key == curses.KEY_UP:
            new_head[0] -= 1  # 向上移動
        elif key == curses.KEY_LEFT:
            new_head[1] -= 1  # 向左移動
        elif key == curses.KEY_RIGHT:
            new_head[1] += 1  # 向右移動
        
        if new_head in snake or new_head[0] in [1, h-1] or new_head[1] in [1, w-1]:  # 碰到自己或邊界則結束遊戲
            break
        
        snake.insert(0, new_head)  # 將新蛇頭加入身體
        if new_head == food:  # 若吃到食物
            score += 10  # 增加分數
            food = generate_food(snake, h, w)  # 生成新食物，確保不靠牆
            win.addch(food[0], food[1], '*')  # 顯示新食物
        else:
            tail = snake.pop()  # 移除蛇的尾巴（保持長度）
            win.addch(tail[0], tail[1], ' ')  # 清除尾巴位置的字符
        
        # 顯示蛇頭和身體
        win.addch(snake[0][0], snake[0][1], '◎')  # 蛇頭用 ◎ 表示
        for segment in snake[1:]:
            win.addch(segment[0], segment[1], '□')  # 蛇身用 □ 表示
    
    curses.endwin()  # 結束 curses 模式
    print(f"Game Over! Final Score: {score}")  # 顯示遊戲結束訊息與最終分數

while(True):
    curses.wrapper(main)  # 啟動遊戲
    print("輸入1繼續，其他內容關閉")
    keep = input()
    if keep == "1":
        pass
    else:
        break