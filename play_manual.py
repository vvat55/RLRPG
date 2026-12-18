"""Tryb ręcznego testowania środowiska z klawiatury (W/A/S/D)."""

from src import RPGGridEnv


def main() -> None:
    env = RPGGridEnv()
    state, _ = env.reset()
    total_reward = 0.0
    key_map = {"w": 0, "s": 1, "a": 2, "d": 3}

    print(env.render())
    print(f"Wektor stanu (len={len(state)}): {state}\n")

    while True:
        cmd = input("Ruch [w/a/s/d, q=wyjście]: ").strip().lower()
        if cmd == "q":
            break
        if cmd not in key_map:
            print("Użyj klawiszy w, a, s, d.")
            continue

        state, reward, terminated, truncated, info = env.step(key_map[cmd])
        total_reward += reward

        print("\n" + env.render())
        print(f"Zdarzenie: {info['event']} | Nagroda: {reward:+.1f} | Suma nagród: {total_reward:+.1f}")

        if terminated or truncated:
            print(f"\nKoniec epizodu! Wynik: {info['result']} (kroki: {env.steps})")
            break


if __name__ == "__main__":
    main()
