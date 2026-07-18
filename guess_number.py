#!/usr/bin/env python3
"""一个简单的命令行猜数字小游戏。"""

from __future__ import annotations

import random


LOWER_BOUND = 1
UPPER_BOUND = 100
MAX_ATTEMPTS = 7


def read_guess(attempt_number: int) -> int:
    """读取并校验玩家输入的数字。"""
    while True:
        raw_value = input(f"第 {attempt_number} 次尝试，请输入你的猜测：").strip()
        try:
            guess = int(raw_value)
        except ValueError:
            print("请输入一个有效的整数。")
            continue

        if LOWER_BOUND <= guess <= UPPER_BOUND:
            return guess

        print(f"请输入 {LOWER_BOUND} 到 {UPPER_BOUND} 之间的整数。")


def play_round() -> None:
    """运行一轮猜数字游戏。"""
    answer = random.randint(LOWER_BOUND, UPPER_BOUND)

    print("欢迎来到猜数字小游戏！")
    print(f"我已经想好了一个 {LOWER_BOUND} 到 {UPPER_BOUND} 之间的整数。")
    print(f"你有 {MAX_ATTEMPTS} 次机会猜中它。")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = read_guess(attempt)

        if guess == answer:
            print(f"恭喜你，猜对了！答案就是 {answer}。")
            print(f"你一共用了 {attempt} 次机会。")
            return

        if guess < answer:
            print("太小了，再试试更大的数字。")
        else:
            print("太大了，再试试更小的数字。")

        remaining = MAX_ATTEMPTS - attempt
        if remaining:
            print(f"你还剩 {remaining} 次机会。")

    print(f"很遗憾，机会用完了。正确答案是 {answer}。")


def main() -> None:
    """游戏入口。"""
    while True:
        play_round()
        again = input("要再玩一局吗？输入 y 继续，其他任意键退出：").strip().lower()
        if again != "y":
            print("感谢游玩，再见！")
            break
        print()


if __name__ == "__main__":
    main()
