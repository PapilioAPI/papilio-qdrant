<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Qdrant">
  </picture>
  <h1>Papilio Qdrant</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-qdrant/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-qdrant?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-qdrant/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-qdrant/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-qdrant/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

مدیریت کالکشن‌ها و جست‌وجوی بردارها با فیلترهای بومی Qdrant.

فیلترها را پیش از ارسال بسازید. فاصله و ابعاد بردار مجموعه را با مدل تولید بردار هماهنگ کنید.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-qdrant
```

</div>

## نمونهٔ استفاده

قبل از رتبه‌بندی فیلتر کنید. محصول دوم امتیاز بیشتری دارد ولی پیش‌نویس است. خروجی محصول اول با امتیاز ۰٫۵ است.

<div dir="ltr">

```python
from papilio_qdrant import (
    Collection,
    Distance,
    Filter,
    Point,
    Qdrant,
    QueryResponse,
    VectorParams,
    match,
)


def find_active(products: Collection, vector: list[float]) -> QueryResponse:
    active = Filter(must=match("status", "active"))
    return products.query(query=vector, query_filter=active, limit=1)


with Qdrant.memory() as store:
    vectors = VectorParams(size=2, distance=Distance.DOT)
    store.native.create_collection("products", vectors_config=vectors)
    products = store.collection("products")
    products.upsert(
        [
            Point(id=1, vector=[0.5, 0.5], payload={"status": "active"}),
            Point(id=2, vector=[1.0, 0.0], payload={"status": "draft"}),
        ]
    )
    (product,) = find_active(products, [1.0, 0.0]).points
    print(product.id, product.score)
```

</div>

## امکانات اختیاری

`dishka`

<div dir="ltr">

```sh
python -m pip install "papilio-qdrant[dishka]"
```

</div>

## راهنماهای کاربردی

- [Qdrant](https://github.com/PapilioAPI/papilio-qdrant/blob/main/docs/qdrant.md)

## بسته‌های مرتبط

[`papilio-chroma`](https://github.com/PapilioAPI/papilio-chroma) · [`papilio-es`](https://github.com/PapilioAPI/papilio-es) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-qdrant/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-qdrant/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-qdrant/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-qdrant/blob/main/SECURITY.md)

</div>
