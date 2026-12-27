# Каталог PS5 14.xx для Payload Manager

GitHub Actions раз в час проверяет релизы и пересобирает `payloads.json`.
Payload Manager берёт из него версии и ссылки на файлы.

## Что отслеживается

| Репозиторий | Что это |
|---|---|
| Fenix46/kstuff-ng-14.xx | kstuff для 14.xx |
| Pharaoh2k/kstuff-ng-p2k | kstuff для 14.xx |
| amrly02/elnino-autoloader | загрузчик ElNino |
| eymenhuda/elnino-autoloader | загрузчик ElNino |
| Edigax/ps5-14xx-host | хост и загрузчик 14.xx |

## Подключение каталога

1. Откройте Payload Manager.
2. **Settings → Manage Sources → Add Source**.
3. Вставьте адрес:

       https://raw.githubusercontent.com/quetureve/ps5-14xx-payloads/main/payloads.json

Консоли нужен доступ к `raw.githubusercontent.com` и `github.com`.
Если вы блокируете адреса через DNS, проверьте, что эти не заблокированы.
