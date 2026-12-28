![sqsqq-qq — веб-приложения, аналитика, игры, моды и OBS](assets/portfolio-web-v2.svg)

Разрабатываю веб-приложения, игры и инструменты для трансляций. В [CareerLens](https://github.com/sqsqq-qq/CareerLens) можно проверить, какие навыки из вакансии уже встречаются в ваших проектах. Для сравнения требований к разным профессиям есть отдельный [анализатор вакансий](https://github.com/sqsqq-qq/vacancy_app).

## Избранные проекты

### [CareerLens · Подбор вакансий по проектам](https://github.com/sqsqq-qq/CareerLens)

**Демо-версия 1.0 · В процессе разработки**

Загрузите папку проекта или укажите профиль GitHub. CareerLens сопоставит технологии с требованиями вакансий и поможет подготовить резюме в PDF или Word.

[![Обзор CareerLens на демонстрационных данных](https://raw.githubusercontent.com/sqsqq-qq/CareerLens/main/preview.png)](https://github.com/sqsqq-qq/CareerLens)

`Python` `SQLite` `JavaScript` · [Запуск и планы развития](https://github.com/sqsqq-qq/CareerLens#readme)

| [Slap League · 3D-аркада](https://github.com/sqsqq-qq/slap-league) | [CS2 · Оверлей для OBS](https://github.com/sqsqq-qq/obs-esports-overlay) |
|:---|:---|
| [![Дуэль в Slap League](assets/game.jpg)](https://github.com/sqsqq-qq/slap-league) | [![Демонстрационное табло матча](assets/overlay.png)](https://github.com/sqsqq-qq/obs-esports-overlay) |
| Удар зависит от замаха, скорости и точности. 20 боёв в кампании и дуэль на одном экране. | Счёт, таймер, радар и составы в реальном времени. Деморежим работает без запуска CS2. |
| `Three.js` `WebGL` `Playwright` | `Node.js` `GSI` `Server-Sent Events` |

<details>
<summary>Slap League · меню, карта лиг, бойцы и дуэль</summary>

| Главное меню | Карта лиг |
|:---|:---|
| ![Главное меню](assets/slap-menu.jpg) | ![Карта лиг](assets/slap-leagues.jpg) |
| ![Бойцы](assets/slap-fighters.jpg) | ![Дуэль](assets/slap-pair.jpg) |

[Все экраны, включая мобильную версию](https://github.com/sqsqq-qq/slap-league#readme)

</details>

## [Telegram-бот для записи в барбершоп](https://github.com/sqsqq-qq/telegram-barber-booking)

Клиент выбирает мастера и свободное время. При подтверждении бот повторно проверяет весь интервал визита, чтобы два человека не заняли одно окно. В репозитории есть [консольное демо без токена](https://github.com/sqsqq-qq/telegram-barber-booking#readme).

[![Схема записи через Telegram](assets/booking.svg)](https://github.com/sqsqq-qq/telegram-barber-booking)

## Сайты

| [Arena Cup](https://github.com/sqsqq-qq/esports-tournament-site) | [Edge](https://github.com/sqsqq-qq/barber-studio-3d) | [Forma](https://github.com/sqsqq-qq/barber-studio-light) |
| :--- | :--- | :--- |
| [![esports-tournament-site](assets/esports-tournament-site.jpg)](https://github.com/sqsqq-qq/esports-tournament-site) | [![barber-studio-3d](assets/barber-studio-3d-preview.jpg)](https://github.com/sqsqq-qq/barber-studio-3d) | [![barber-studio-light](assets/barber-studio-light-preview.jpg)](https://github.com/sqsqq-qq/barber-studio-light) |
| Календарь турниров и результаты | Барбершоп с 3D-бритвой | Выбор услуг и мастера |

<details>
<summary>Arena Cup · турниры, регистрация и регламент</summary>

| Календарь турниров | Arena Open · регистрация открыта |
|:---|:---|
| ![Календарь турниров](assets/arena-calendar.jpg) | ![Arena Open · регистрация открыта](assets/arena-open.jpg) |

| Регистрация команды | Регламент CS2 |
|:---|:---|
| ![Регистрация команды](assets/arena-registration.jpg) | ![Регламент CS2](assets/arena-rules.jpg) |

[Все экраны и мобильная версия](https://github.com/sqsqq-qq/esports-tournament-site#турниры)

</details>

<details>
<summary>Барбершопы · услуги, цены и запись</summary>

| Edge | Forma |
|:---|:---|
| ![Edge — цены](assets/barber-studio-3d-prices.jpg) | ![Forma — цены](assets/barber-studio-light-prices.jpg) |
| ![Edge — запись](assets/barber-studio-3d-visit.jpg) | ![Forma — запись](assets/barber-studio-light-visit.jpg) |

</details>

## Моды для Minecraft Java 1.21.1

| Проект | Что добавляет в игру | Загрузчик |
|:---|:---|:---|
| [Питбайки](https://github.com/sqsqq-qq/minecraft-pitbikes) | Мотоциклы с переключением передач, прыжками и балансом в воздухе | Fabric |
| [Оповещения и сирена](https://github.com/sqsqq-qq/minecraft-redstone-alerts) | Подключите лампу или сирену к редстоуну, чтобы получать оповещения прямо в игре | NeoForge |
| [Доступ в измерения](https://github.com/sqsqq-qq/minecraft-dimension-access) | Команды для открытия Незера и Энда всему серверу или отдельным игрокам | NeoForge |
| [Декор полок](https://github.com/sqsqq-qq/minecraft-shelf-decor) | Объёмные предметы, которые можно поставить на полку и использовать | NeoForge |
| [Уличная еда](https://github.com/sqsqq-qq/minecraft-street-food) | Торговая стойка, два рецепта хот-догов и рабочая одежда | NeoForge |

## Технологии

- **Браузер и 3D** · JavaScript, Three.js, HTML, CSS
- **Модификации игр** · Java 21, Fabric, NeoForge, Gradle
- **Сервер и данные** · Node.js, Python, Flask, SQLite — [пример анализа вакансий](https://github.com/sqsqq-qq/vacancy_app)
- **Тестирование и сборка** · Playwright, pytest, Docker, GitHub Actions

## Статистика GitHub

<!-- stats:start -->
| Проекты | Моды Minecraft | Языки | Три основных языка |
|:--:|:--:|:--:|:--|
| **12** | **5** | **6** | JavaScript 49.6% · CSS 15.7% · Java 15.4% |
<!-- stats:end -->

<sub>По открытым репозиториям с кодом, без форков и страницы профиля. Доли языков рассчитаны по объёму кода в байтах.</sub>
