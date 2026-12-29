<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Qdrant">
  </picture>
  <h1>Papilio Qdrant</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

مدیریت کالکشن‌ها و جست‌وجوی بردارها با فیلترهای بومی Qdrant.

فیلترها را پیش از ارسال بسازید. فاصله و ابعاد بردار مجموعه را با مدل تولید بردار هماهنگ کنید.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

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

## بسته‌های مرتبط

[`papilio-chroma`](https://github.com/PapilioAPI/papilio-chroma) · [`papilio-es`](https://github.com/PapilioAPI/papilio-es) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-qdrant/issues)
