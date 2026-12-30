
from words import words_by_level
from random import choice

import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator


# Настройки игры
DURATION = 5
SAMPLE_RATE = 44_100
AUDIO_FILE = "output.wav"

MAX_ATTEMPTS = 3
MAX_ERRORS = 3

# Статистика
score = 0
mistakes = 0
attempts = 0
correct_answers = 0

# Дополнительная механика
streak = 0
best_streak = 0

# Инициализация библиотек
recognizer = sr.Recognizer()
translator = Translator()


def normalize_text(text):
    """Приводит текст к нижнему регистру и удаляет пунктуацию."""

    text = text.lower()

    text = "".join(
        char for char in text
        if char.isalnum() or char.isspace()
    )

    return " ".join(text.split())


def choose_level():
    """Позволяет пользователю выбрать уровень сложности."""

    levels = {
        "A1": "Beginner — начальный",
        "A2": "Elementary — элементарный",
        "B1": "Intermediate — средний",
        "B2": "Upper-Intermediate — выше среднего",
        "C1": "Advanced — продвинутый",
        "C2": "Proficiency — свободное владение"
    }

    print("\nВЫБЕРИТЕ УРОВЕНЬ СЛОЖНОСТИ")
    print("=" * 40)

    available_levels = [
        level for level in levels
        if level in words_by_level and words_by_level[level]
    ]

    for level in available_levels:
        print(f"{level} — {levels[level]}")

    while True:
        level = input("\nВаш выбор: ").strip().upper()

        if level in available_levels:
            return level

        print("Такого уровня нет. Попробуйте ещё раз.")


def record_audio():
    """Записывает голос пользователя."""

    print(f"\nГоворите перевод по-английски ({DURATION} секунд).")
    print("Запись началась...")

    recording = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    wav.write(AUDIO_FILE, SAMPLE_RATE, recording)

    print("Запись завершена.")

    return AUDIO_FILE


def recognize_speech(audio_file):
    """Распознаёт английскую речь пользователя."""

    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)

    recognized_text = recognizer.recognize_google(
        audio,
        language="en-US"
    )

    return recognized_text


def translate_speech(text):
    """Переводит английскую речь на русский."""

    try:
        translated_text = translator.translate(
            text,
            src="en",
            dest="ru"
        ).text

        return translated_text

    except Exception:
        print("Ошибка: переводчик временно недоступен.")
        return None


def check_answer(recognized_text, english_word):
    """Проверяет правильность ответа."""

    recognized = normalize_text(recognized_text)
    expected = normalize_text(english_word)

    return recognized == expected


def show_statistics():
    """Выводит итоговую статистику."""

    accuracy = (
        correct_answers / attempts * 100
        if attempts > 0 else 0
    )

    print("\n" + "=" * 40)
    print("             ИТОГИ ИГРЫ")
    print("=" * 40)

    print(f"Набрано баллов: {score}")
    print(f"Правильных ответов: {correct_answers}")
    print(f"Количество ошибок: {mistakes}")
    print(f"Количество попыток: {attempts}")
    print(f"Точность: {accuracy:.1f}%")
    print(f"Лучшая серия: {best_streak}")

    if accuracy == 100 and attempts > 0:
        print("\nОтличный результат!")
    elif accuracy >= 70:
        print("\nХорошая работа! Продолжайте тренироваться.")
    else:
        print("\nПопробуйте ещё раз и улучшите свой результат.")

    print("=" * 40)



def game():
    """Основной игровой цикл."""

    global score, mistakes, attempts
    global correct_answers, streak, best_streak

    print("\n" + "=" * 40)
    print("          ENGLISH VOICE GAME")
    print("=" * 40)

    print("\nПРАВИЛА ИГРЫ:")
    print("1. На экране появится слово на русском языке.")
    print("2. Произнесите его перевод на английском.")
    print("3. На ответ даётся 5 секунд.")
    print("4. За правильный ответ начисляется 1 балл.")
    print("5. Каждые 3 правильных ответа подряд дают бонус.")
    print("6. Всего доступно 3 попытки и 3 ошибки.")
    print("7. Использованные слова не повторяются.")

    # Выбираем уровень сложности
    level = choose_level()

    print(f"\nВыбран уровень: {level}")
    print("\nНачинаем игру!")

    # Создаём список доступных слов
    available_words = list(words_by_level[level].items())

    try:
        while (
            attempts < MAX_ATTEMPTS
            and mistakes < MAX_ERRORS
            and available_words
        ):

            # Случайно выбираем слово
            english_word, russian_word = choice(available_words)

            # Удаляем использованное слово
            available_words.remove((english_word, russian_word))

            print("\n" + "-" * 40)
            print(f"Переведите слово: {russian_word}")
            print("-" * 40)

            try:
                # Записываем голос
                audio_file = record_audio()

                # Распознаём речь
                recognized_text = recognize_speech(audio_file)

                print(f"\nВы произнесли: {recognized_text}")

                # Переводим распознанную речь
                translated_text = translate_speech(recognized_text)

                if translated_text is not None:
                    print(
                        f"Перевод распознанной речи: "
                        f"{translated_text}"
                    )

                attempts += 1

                # Проверяем ответ
                if check_answer(recognized_text, english_word):

                    print("\nПравильно!")

                    score += 1
                    correct_answers += 1
                    streak += 1

                    best_streak = max(best_streak, streak)

                    # Бонус за серию правильных ответов
                    if streak % 3 == 0:
                        score += 1
                        print(
                            "Бонус за серию правильных ответов: "
                            "+1 балл!"
                        )

                else:
                    print("\nНеправильно.")
                    print(f"Правильный ответ: {english_word}")

                    mistakes += 1
                    streak = 0

            except sr.UnknownValueError:
                print("\nНе удалось распознать речь.")

                attempts += 1
                mistakes += 1
                streak = 0

            except sr.RequestError:
                print("\nОшибка подключения к сервису распознавания.")
                print("Проверьте интернет-соединение.")
                break

            except Exception as error:
                print(f"\nПроизошла ошибка: {error}")
                break

            # Текущая статистика
            print("\nТЕКУЩАЯ СТАТИСТИКА")
            print(f"Попытки: {attempts}/{MAX_ATTEMPTS}")
            print(f"Ошибки: {mistakes}/{MAX_ERRORS}")
            print(f"Баллы: {score}")

    except KeyboardInterrupt:
        print("\nИгра остановлена пользователем.")

    # Завершение игры
    if mistakes >= MAX_ERRORS:
        print("\nGAME OVER")
        print("Вы допустили 3 ошибки!")

    elif attempts >= MAX_ATTEMPTS:
        print("\nИгра завершена. Все попытки использованы!")

    elif not available_words:
        print("\nВсе слова выбранного уровня закончились!")

    show_statistics()



if __name__ == "__main__":
    game()
