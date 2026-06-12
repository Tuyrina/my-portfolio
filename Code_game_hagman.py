import random
import os
def read_words(filename='words.txt'):
    with open(filename, 'r', encoding='utf-8') as file_in:
        words = [line.strip().lower() for line in file_in if line.strip()]
    return words
def play_game():
    words = read_words()
    secret_word = random.choice(words)

    guessed_letters = set()
    all_entered_letters = set()
    attempts = 5

    print('\n----Начинаем игру!----')

    while attempts > 0:
        current_display = []
        for letter in secret_word:
            if letter in guessed_letters:
                current_display.append(letter)
            else:
                current_display.append('_')
        print(f'\nСлово: {' '.join(current_display)}')
        print(f'Осталось попыток: {attempts}')
        print(f'Использованные буквы: {','.join(sorted(all_entered_letters)) if all_entered_letters else 'нет'}')
        if '_' not in current_display:
            print(f'\nПоздравляем! Вы выйграли! Было загадано слово: "{secret_word.upper()}"')
            return
        """Ввод букв"""
        guess = input('Введите одну русскую букву: ').strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print('Ошибка ввода! Пожалуйстаб введите ровно одну букву.')
            continue
        if guess in all_entered_letters:
            print('Вы уже вводили эту букву! Попробуйте другую.')
            continue
        all_entered_letters.add(guess)
        """Проверка наличия буквы в слове"""
        if guess in secret_word:
            print(f'Верно! Буква "{guess}" есть в загаданном слове.')
            guessed_letters.add(guess)
        else:
            print(f'Не угадали! Буквы {guess} нет в загаданном слове.')
            attempts -= 1
    else:
        print(f'\nИгра окончена! Вы проиграли. Загаданное слово было: "{secret_word.upper()}"')
"""Повторный запуск игры"""
def main():
    while True:
        play_game()

        restart = input('\nНе хотите ли сыграть еще раз? (да/нет): ').strip().lower()
        if restart not in ['да', 'д', 'yes', 'y']:
            print('Спасибо за игру! До встречи!')
            break
if __name__ == '__main__':
    main()
