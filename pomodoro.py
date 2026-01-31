import time
from plyer import notification


def bildirim(başlık, mesaj):
    notification.notify(
        title=başlık,
        message=mesaj,
        timeout=5
    )


def gerisayim(dakika):
    saniye = dakika * 60

    while saniye > 0:
        mins, secs = divmod(saniye, 60)
        time_format = f"{mins:02d}:{secs:02d}"
        print(f"\rKalan süre: {time_format}", end="")
        time.sleep(1)
        saniye -= 1
    print()  # satır sonu


def pomodoro():
    çalışma_süresi = 1
    mola_süresi = 1

    print("🍅 Pomodoro başladı! Çalışma zamanı.")
    bildirim("Pomodoro", "Çalışma zamanı başladı!")

    gerisayim(çalışma_süresi)

    print("✅ Çalışma bitti! Mola zamanı.")
    bildirim("Pomodoro", "Çalışma bitti! Mola zamanı.")

    gerisayim(mola_süresi)

    print("🔁 Pomodoro tamamlandı!")


if __name__ == "__main__":
    pomodoro()
