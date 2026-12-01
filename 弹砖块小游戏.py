# -*- coding: utf-8 -*-
"""
弹砖块 BREAKOUT —— Python / Tkinter 版
由 HTML/JavaScript 原版改写而来，玩法与界面文字保持一致。
运行方式：python 弹砖块小游戏.py
控制：鼠标移动挡板；← → 键移动挡板；空格发球；P 键暂停。
"""
import math
import random
import threading
import tkinter as tk

# ===== 常量配置 =====
W, H = 800, 600
PADDLE_W, PADDLE_H, PADDLE_Y = 110, 14, H - 36
BALL_R = 8
BRICK_ROWS, BRICK_COLS = 6, 10
BRICK_GAP, BRICK_TOP, BRICK_SIDE = 8, 60, 30
BRICK_H = 26
ROW_COLORS = ["#f26d7d", "#f7a85c", "#f5d76e", "#6ec6a3", "#5fa8e8", "#8f7ee8"]
ROW_SCORE = [60, 50, 40, 30, 20, 10]

BG = "#10141f"
PANEL = "#1a2030"
TEXT = "#e8edf5"
MUTED = "#93a0b8"
ACCENT = "#5fa8e8"
CANVAS_BG = "#0b0f18"


class BreakoutGame:
    def __init__(self, root):
        self.root = root
        root.title("弹砖块 BREAKOUT")
        root.configure(bg=BG)
        root.resizable(False, False)

        # ===== 状态 =====
        self.mode = "ready"            # ready | playing | paused | over | win
        self.score = 0
        self.lives = 3
        self.level = 1
        self.sound_on = True
        self.paddle_x = W / 2 - PADDLE_W / 2
        self.ball = {"x": W / 2, "y": PADDLE_Y - BALL_R, "vx": 0.0, "vy": 0.0}
        self.bricks = []
        self.keys = {"left": False, "right": False}
        self.ov_title = "弹砖块"
        self.ov_sub = "移动鼠标 / 触摸，或按 ← → 控制挡板\n按 空格 发球"

        self._build_ui()

    # ===== 界面 =====
    def _build_ui(self):
        title = tk.Label(self.root, text="弹砖块 BREAKOUT",
                         bg=BG, fg=TEXT, font=("Segoe UI", 20, "bold"))
        title.pack(pady=(14, 2))
        sub = tk.Label(self.root, text="移动挡板反弹小球，击碎全部砖块即可过关",
                       bg=BG, fg=MUTED, font=("Segoe UI", 11))
        sub.pack(pady=(0, 8))

        hud = tk.Frame(self.root, bg=PANEL)
        hud.pack(pady=4)
        self.score_var = tk.StringVar(value="0")
        self.level_var = tk.StringVar(value="1")
        self.lives_var = tk.StringVar(value="3")
        self._hud_label(hud, "得分", self.score_var).pack(side="left", padx=14, pady=6)
        self._hud_label(hud, "关卡", self.level_var).pack(side="left", padx=14, pady=6)
        self._hud_label(hud, "生命", self.lives_var).pack(side="left", padx=14, pady=6)

        self.canvas = tk.Canvas(self.root, width=W, height=H,
                                bg=CANVAS_BG, highlightthickness=0)
        self.canvas.pack(pady=6)

        btns = tk.Frame(self.root, bg=BG)
        btns.pack(pady=6)
        self.start_btn = tk.Button(btns, text="开始游戏", bg=ACCENT, fg=TEXT,
                                   activebackground=ACCENT, activeforeground=TEXT,
                                   relief="flat", font=("Segoe UI", 12),
                                   padx=18, pady=8, command=self._on_start)
        self.start_btn.pack(side="left", padx=6)
        self.sound_btn = tk.Button(btns, text="音效：开", bg="#2a3247", fg=TEXT,
                                   activebackground="#2a3247", activeforeground=TEXT,
                                   relief="flat", font=("Segoe UI", 12),
                                   padx=18, pady=8, command=self._toggle_sound)
        self.sound_btn.pack(side="left", padx=6)

        footer = tk.Label(self.root,
                          text="打掉上方彩色砖块得分，漏接小球失去一条生命；全部清空进入下一关，球速会加快。",
                          bg=BG, fg=MUTED, font=("Segoe UI", 10), wraplength=W - 40)
        footer.pack(pady=(4, 14))

        # 输入
        self.root.bind("<Left>", lambda e: self._set_key("left", True))
        self.root.bind("<Right>", lambda e: self._set_key("right", True))
        self.root.bind("<KeyRelease-Left>", lambda e: self._set_key("left", False))
        self.root.bind("<KeyRelease-Right>", lambda e: self._set_key("right", False))
        self.root.bind("<space>", self._on_space)
        self.root.bind("<KeyPress-p>", lambda e: self._toggle_pause())
        self.root.bind("<KeyPress-P>", lambda e: self._toggle_pause())
        self.canvas.bind("<Motion>", self._on_motion)
        self.canvas.bind("<Button-1>", self._on_motion_click)

    def _hud_label(self, parent, text, var):
        f = tk.Frame(parent, bg=PANEL)
        tk.Label(f, text=text, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 12)).pack(side="left")
        tk.Label(f, textvariable=var, bg=PANEL, fg=ACCENT,
                 font=("Segoe UI", 12, "bold")).pack(side="left", padx=(4, 0))
        return f

    def _set_key(self, name, value):
        self.keys[name] = value

    def _on_space(self, event):
        if self.mode == "ready":
            self._launch_ball()

    def _on_motion(self, event):
        self._move_paddle_to(event.x)

    def _on_motion_click(self, event):
        self._move_paddle_to(event.x)

    def _move_paddle_to(self, canvas_x):
        self.paddle_x = max(0, min(W - PADDLE_W, canvas_x - PADDLE_W / 2))
        self._sync_ball_to_paddle()

    def _toggle_sound(self):
        self.sound_on = not self.sound_on
        self.sound_btn.config(text="音效：开" if self.sound_on else "音效：关")

    # ===== 音效（Windows 用 winsound，其它平台静默） =====
    @staticmethod
    def _beep(freq, dur_ms):
        try:
            import winsound
            winsound.Beep(freq, dur_ms)
        except Exception:
            pass

    def beep(self, freq, dur_ms):
        if not self.sound_on:
            return
        threading.Thread(target=self._beep, args=(freq, dur_ms),
                         daemon=True).start()

    # ===== 砖块布局 =====
    def _build_bricks(self):
        self.bricks = []
        brick_w = (W - BRICK_SIDE * 2 - BRICK_GAP * (BRICK_COLS - 1)) / BRICK_COLS
        alive_count = math.floor(BRICK_ROWS * BRICK_COLS * (0.72 + random.random() * 0.18))
        positions = list(range(BRICK_ROWS * BRICK_COLS))
        random.shuffle(positions)
        alive = set(positions[:alive_count])

        for r in range(BRICK_ROWS):
            for c in range(BRICK_COLS):
                pos = r * BRICK_COLS + c
                idx = random.randrange(len(ROW_COLORS))
                self.bricks.append({
                    "x": BRICK_SIDE + c * (brick_w + BRICK_GAP),
                    "y": BRICK_TOP + r * (BRICK_H + BRICK_GAP),
                    "w": brick_w, "h": BRICK_H,
                    "color": ROW_COLORS[idx], "score": ROW_SCORE[idx],
                    "alive": pos in alive,
                })

    def _reset_ball(self):
        self.ball["x"] = self.paddle_x + PADDLE_W / 2
        self.ball["y"] = PADDLE_Y - BALL_R
        self.ball["vx"] = 0.0
        self.ball["vy"] = 0.0
        self.mode = "ready"

    def _sync_ball_to_paddle(self):
        if self.mode != "ready":
            return
        self.ball["x"] = self.paddle_x + PADDLE_W / 2
        self.ball["y"] = PADDLE_Y - BALL_R

    def _launch_ball(self):
        if self.mode != "ready":
            return
        angle = -math.pi / 2 + (random.random() * 0.5 - 0.25)
        speed = 5 + self.level * 0.6
        self.ball["vx"] = math.cos(angle) * speed
        self.ball["vy"] = math.sin(angle) * speed
        self.mode = "playing"
        self._hide_overlay()

    def _new_level(self):
        self._build_bricks()
        self._reset_ball()

    def _reset_game(self):
        self.score = 0
        self.lives = 3
        self.level = 1
        self._update_hud()
        self._new_level()

    def _update_hud(self):
        self.score_var.set(str(self.score))
        self.level_var.set(str(self.level))
        self.lives_var.set(str(self.lives))

    # ===== 碰撞与更新 =====
    def _update_paddle(self):
        speed = 9
        if self.keys["left"]:
            self.paddle_x -= speed
        if self.keys["right"]:
            self.paddle_x += speed
        self.paddle_x = max(0, min(W - PADDLE_W, self.paddle_x))
        self._sync_ball_to_paddle()

    def _ball_vs_paddle(self):
        b = self.ball
        if b["vy"] < 0:
            return
        if (b["y"] + BALL_R >= PADDLE_Y and b["y"] - BALL_R <= PADDLE_Y + PADDLE_H
                and b["x"] >= self.paddle_x - BALL_R
                and b["x"] <= self.paddle_x + PADDLE_W + BALL_R):
            rel = (b["x"] - (self.paddle_x + PADDLE_W / 2)) / (PADDLE_W / 2)
            angle = rel * (math.pi / 3)
            speed = math.hypot(b["vx"], b["vy"])
            b["vx"] = math.sin(angle) * speed
            b["vy"] = -math.cos(angle) * speed
            b["y"] = PADDLE_Y - BALL_R
            self.beep(320, 80)

    def _ball_vs_bricks(self):
        b = self.ball
        for br in self.bricks:
            if not br["alive"]:
                continue
            if (b["x"] + BALL_R > br["x"] and b["x"] - BALL_R < br["x"] + br["w"]
                    and b["y"] + BALL_R > br["y"] and b["y"] - BALL_R < br["y"] + br["h"]):
                br["alive"] = False
                self.score += br["score"]
                self._update_hud()
                self.beep(520 + br["score"] * 3, 70)

                overlap_x = min(b["x"] + BALL_R - br["x"],
                                br["x"] + br["w"] - (b["x"] - BALL_R))
                overlap_y = min(b["y"] + BALL_R - br["y"],
                                br["y"] + br["h"] - (b["y"] - BALL_R))
                if overlap_x < overlap_y:
                    b["vx"] = -b["vx"]
                else:
                    b["vy"] = -b["vy"]

                if all(not x["alive"] for x in self.bricks):
                    if self.level >= 3:
                        self.mode = "win"
                        self._show_overlay("恭喜通关！",
                                           "你击碎了全部砖块，得分 " + str(self.score))
                    else:
                        self.level += 1
                        self._update_hud()
                        self.beep(700, 200)
                        self._new_level()
                break

    def _update(self):
        self._update_paddle()
        if self.mode != "playing":
            return
        b = self.ball
        b["x"] += b["vx"]
        b["y"] += b["vy"]

        if b["x"] - BALL_R <= 0:
            b["x"] = BALL_R
            b["vx"] = -b["vx"]
            self.beep(240, 50)
        if b["x"] + BALL_R >= W:
            b["x"] = W - BALL_R
            b["vx"] = -b["vx"]
            self.beep(240, 50)
        if b["y"] - BALL_R <= 0:
            b["y"] = BALL_R
            b["vy"] = -b["vy"]
            self.beep(240, 50)

        self._ball_vs_paddle()
        self._ball_vs_bricks()

        if b["y"] - BALL_R > H:
            self.lives -= 1
            self._update_hud()
            self.beep(140, 250)
            if self.lives <= 0:
                self.mode = "over"
                self._show_overlay("游戏结束",
                                   "最终得分 " + str(self.score) + "，再来一局？")
            else:
                self._reset_ball()

    # ===== 绘制 =====
    def _draw(self):
        c = self.canvas
        c.delete("all")

        for br in self.bricks:
            if not br["alive"]:
                continue
            c.create_rectangle(br["x"], br["y"], br["x"] + br["w"],
                               br["y"] + br["h"], fill=br["color"], outline="")

        c.create_rectangle(self.paddle_x, PADDLE_Y,
                           self.paddle_x + PADDLE_W, PADDLE_Y + PADDLE_H,
                           fill="#e8edf5", outline="")
        b = self.ball
        c.create_oval(b["x"] - BALL_R, b["y"] - BALL_R,
                      b["x"] + BALL_R, b["y"] + BALL_R, fill="#ffffff", outline="")

        if self.mode != "playing":
            c.create_rectangle(0, 0, W, H, fill=CANVAS_BG, outline="")
            c.create_text(W / 2, H / 2 - 46, text=self.ov_title,
                          fill=TEXT, font=("Segoe UI", 26, "bold"))
            c.create_text(W / 2, H / 2 + 6, text=self.ov_sub,
                          fill=MUTED, font=("Segoe UI", 13), justify="center")

    # ===== 覆盖层 / 循环 =====
    def _show_overlay(self, title, sub):
        self.ov_title = title
        self.ov_sub = sub
        self.start_btn.config(text="再来一局")

    def _hide_overlay(self):
        self.ov_title = "弹砖块"
        self.ov_sub = "移动鼠标 / 触摸，或按 ← → 控制挡板\n按 空格 发球"

    def _on_start(self):
        if self.mode == "paused":
            self.mode = "playing"
            self._hide_overlay()
            return
        self._reset_game()
        self._hide_overlay()

    def _toggle_pause(self):
        if self.mode == "playing":
            self.mode = "paused"
            self._show_overlay("已暂停", "按 P 或点击继续按钮恢复游戏")
            self.start_btn.config(text="继续")
        elif self.mode == "paused":
            self.mode = "playing"
            self._hide_overlay()

    def _tick(self):
        self._update()
        self._draw()
        self.root.after(16, self._tick)

    def run(self):
        self._update_hud()
        self._new_level()
        self._tick()
        self.root.mainloop()


def main():
    root = tk.Tk()
    BreakoutGame(root).run()


if __name__ == "__main__":
    main()
