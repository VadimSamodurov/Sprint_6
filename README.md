# "Яндекс.Самокат"

## Как запустить

### Установка зависимостей
```bash
pip install -r requirements.txt
```

### Запуск тестов
```bash
pytest tests/ --alluredir=allure-results
```

### Генерация Allure отчета
```bash
allure serve allure-results
```

### Запуск для build отчета
```bash
allure generate allure-results --clean
```
