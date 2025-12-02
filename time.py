import tkinter as tk
from tkinter import messagebox
import time

class TimerApp:
    def __init__(self, master):
        self.master = master
        master.title("デスクトップタイマー")

        # 状態管理変数
        self.running = False  # タイマーが動作中か
        self.time_left = 0    # 残り時間（秒）
        self.timer_id = None  # afterメソッドで設定したタイマーID

        # --- 1. 入力フィールド ---
        
        # 説明ラベル
        tk.Label(master, text="タイマー時間 (秒):", font=('Arial', 10)).pack(pady=(10, 0))
        
        # 入力ボックス
        self.entry_seconds = tk.Entry(master, width=10, justify='center', font=('Arial', 14))
        self.entry_seconds.insert(0, "60") # 初期値として60秒を設定
        self.entry_seconds.pack(pady=5)
        
        # --- 2. 表示ラベル ---
        
        # 残り時間を表示するラベル
        self.time_label = tk.Label(master, text="00:01:00", font=('Arial', 48))
        self.time_label.pack(pady=20, padx=20)

        # --- 3. ボタン ---
        
        button_frame = tk.Frame(master)
        button_frame.pack(pady=10)
        
        # スタート/リセットボタン
        self.start_button = tk.Button(button_frame, text="スタート", command=self.start_timer, font=('Arial', 12))
        self.start_button.pack(side=tk.LEFT, padx=10)
        
        # ストップボタン
        self.stop_button = tk.Button(button_frame, text="ストップ", command=self.stop_timer, font=('Arial', 12), state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=10)
        
        # ウィンドウを閉じるときの処理を設定
        master.protocol("WM_DELETE_WINDOW", self.on_closing)

        # 初期表示の更新
        self.update_display(int(self.entry_seconds.get()))


    # --- タイマー操作メソッド ---

    def start_timer(self):
        """タイマーを開始またはリスタートする"""
        if self.running:
            return # すでに実行中なら何もしない

        try:
            # 入力から秒数を取得
            seconds = int(self.entry_seconds.get())
            if seconds <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("エラー", "有効な正の整数を入力してください。")
            return

        # 以前のタイマーを停止してから新しいタイマーを開始
        self.stop_timer() 
        
        self.time_left = seconds
        self.running = True
        self.start_button.config(text="リセット", state=tk.NORMAL) # ボタンのテキスト変更
        self.stop_button.config(state=tk.NORMAL)
        self.entry_seconds.config(state=tk.DISABLED) # カウントダウン中は入力不可に
        
        # カウントダウン開始
        self.countdown()

    def stop_timer(self):
        """タイマーを停止する"""
        if self.timer_id:
            self.master.after_cancel(self.timer_id)
            self.timer_id = None
        
        self.running = False
        self.start_button.config(text="スタート", state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.entry_seconds.config(state=tk.NORMAL) # 入力可能に戻す

    def countdown(self):
        """1秒ごとに残り時間を更新する"""
        if self.time_left <= 0:
            self.time_left = 0
            self.update_display(0)
            self.timer_finish()
            return

        # 表示を更新
        self.update_display(self.time_left)
        
        # 残り時間を1秒減らす
        self.time_left -= 1
        
        # 1000ミリ秒 (1秒) 後にこの関数自身を再度実行する
        self.timer_id = self.master.after(1000, self.countdown)

    def update_display(self, total_seconds):
        """秒数をHH:MM:SS形式にフォーマットしてラベルを更新する"""
        minutes, secs = divmod(total_seconds, 60)
        hours, minutes = divmod(minutes, 60)
        timer_display = f"{hours:02d}:{minutes:02d}:{secs:02d}"
        self.time_label.config(text=timer_display)

    def timer_finish(self):
        """タイマー終了時の処理"""
        self.stop_timer()
        self.start_button.config(text="リセット") # 終了したらボタンをリセット表示に戻す
        
        messagebox.showinfo("タイマー終了", "🚨 時間になりました！")

    def on_closing(self):
        """ウィンドウを閉じるときにタイマーをキャンセルする"""
        self.stop_timer()
        self.master.destroy()

# --- メイン実行 ---

if __name__ == "__main__":
    root = tk.Tk()
    app = TimerApp(root)
    root.mainloop()