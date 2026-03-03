import datetime
import time
import os
from pygame import mixer


def music_alarm(set_alarm_timer):
    print(f"Музыкальный будильник заведен на {set_alarm_timer}")
    mixer.init()

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"Сейчас: {current_time}", end="\r")

        if current_time == set_alarm_timer:
            song_path = 'Duran Duran.flac'
            if os.path.exists(song_path):
                mixer.music.load(song_path)
                mixer.music.play()

                while mixer.music.get_busy():
                    time.sleep(1)
            else:
                print(f"Ошибка: Файл {song_path} не найден!")
            break

        time.sleep(1)


print("Введите время (ЧЧ:ММ:СС):")
alarm_time = input(">>")
music_alarm(alarm_time)