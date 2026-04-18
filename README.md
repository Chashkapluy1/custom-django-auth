# Система аутентификации и авторизации

## Схема базы данных (AuthZ)
Система основана на RBAC (Role-Based Access Control).

1. **User**: Хранит email, хеш пароля (bcrypt), ссылку на Role, флаг is_active.
2. **Role**: Название роли (Admin, User, Manager).
3. **BusinessResource**: Объекты системы, к которым нужен доступ (например, "orders").
4. **AccessRule**: Таблица связи Role <-> BusinessResource. Содержит булевы флаги прав:
   - `can_create`
   - `can_read_own` (читать свои) / `can_read_all` (читать все)
   - `can_update_own` / `can_update_all`
   - `can_delete_own` / `can_delete_all`

## Аутентификация (AuthN)
- Пользователь отправляет Email/Пароль.
- Сервер проверяет хеш (bcrypt).
- Если ОК -> выдает JWT токен (подписан SECRET_KEY).
- Токен содержит `user_id`, `role`, `exp`.
- Клиент шлет токен в заголовке `Authorization: Bearer ...`.

## Запуск
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


## Автор

**Имя:** Павел Лагерев
*   **GitHub:** [Chashkapluy1](https://github.com/Chashkapluy1)
*   **Telegram:** [@Chashkapluy](https://t.me/Chashkapluy)