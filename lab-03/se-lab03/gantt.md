# Діаграма Ганта

```mermaid
gantt
    title Бот розкладу для месенджера (CPM 23.58 дн., дедлайн 30 дн.)
    dateFormat YYYY-MM-DD
    excludes weekends

    section 1. Аналіз і дизайн
    1.1 Вимоги та схема БД (Dev1+PM)        :crit, p11, 2026-09-07, 3d
    1.2 Середовище й каркас (Dev2+QA, 50%)  :crit, p12, after p11, 3d

    section 2. Розклад сьогодні/тиждень
    2.1 Парсер і кеш (Dev1+PM)              :crit, p21, after p12, 3d
    2.2 Команди в боті (Dev2+QA, 50%)       :p22, after p21, 5d

    section 3. Пошук аудиторії
    3.1 Індекс аудиторій (Dev1+PM)          :p31, after p21, 3d
    3.2 Фільтри в боті (Dev2+QA, 50%)       :p32, after p31, 3d

    section 4. Сповіщення
    4.1 Детектор змін (Dev1+PM)             :crit, p41, after p21, 3d
    4.2 Черга сповіщень (Dev2+QA, 50%)      :crit, p42, after p41, 5d

    section 5. Адмінпанель
    5.1 Веб-адмінпанель (Dev1+PM)           :p51, after p12, 4d
    5.2 Ролі й аудит (Dev2+QA, 50%)         :p52, after p51, 3d

    section 6. Якість і запуск
    6.1 Тести й багфікс (Dev2+QA, 50%)      :crit, p61, after p42, 5d
    6.2 Деплой та приймання (Dev1+PM)       :crit, p62, after p61, 2d
```
