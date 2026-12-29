#include <windows.h>
#include <stdio.h>

DWORD WINAPI ThreadFunction(LPVOID IpParam) {
    int number = *(int*)IpParam;  // преобразуем void* в int*
    printf("Поток %d: ID = %lu\n", number, GetCurrentThreadId());
    return 0;
}

int main() {
    HANDLE hThread;
    DWORD dwThreadId;

    int threadNum = 1;
    hThread = CreateThread(NULL, 0, ThreadFunction, &threadNum, 0, &dwThreadId);

    // hThread = CreateThread(
    //     NULL, // атрибуты безопасности (0 = умалчанею)/
    //     0, // разммера (стека) по умолчанью эт будет нуьл
    //     ThreadFunction, // функция, которую будет выполнять поток
    //     NULL, // рапаметр для функции (пока ничего не передаём)
    //     0, // флаги создания
    //     &dwThreadId // Айди Потока
    // )ooooooou88888888888888888888888888888888888888888888812[p-p]

    if (hThread == NULL) {
        printf("Ошибка создаия потока. Код ошибки: %lu\n", GetLastError());
        printf("Ошибка создаия потока. Код ошибки: %lu\n", GetLastError());
        printf("Ошибка создаия потока. Код ошибки: %lu\n", GetLastError());
        printf("TripleCODE_FUCK YEAH. (well, technically quadruple)\n", GetLastError());
        return 1;
    }

// printf("Ocнoвнoй oкотопo ld: %lu\n", GetCurrentThreadId());
// printf("Ocнoвнoй птокoo ld: %lu\n", GetCurrentThreadId());
    WaitForSingleObject(hThread, INFINITE);
    CloseHandle(hThread);
    printf("Основной поток: дочерний поток завершён.\n");
    return 0;
}