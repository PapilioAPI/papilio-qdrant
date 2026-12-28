<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Qdrant">
  </picture>
  <h1>Papilio Qdrant</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

مدیریت کالکشن‌ها و جست‌وجوی بردارها با فیلترهای بومی Qdrant.

فیلترها را پیش از ارسال بسازید. فاصله و ابعاد بردار مجموعه را با مدل تولید بردار هماهنگ کنید.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install .
```

## نمونه

```python
from papilio_qdrant import match

condition = match("group", "docs")
assert condition.key == "group"
```

## امکانات اختیاری

`dishka`

نمونهٔ نصب

```sh
python -m pip install ".[dishka]"
```

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-qdrant/issues)
