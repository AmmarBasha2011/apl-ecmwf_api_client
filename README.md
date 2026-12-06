# مكتبة ecmwf_api_client للغة APL

مكتبة ecmwfapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ecmwfapi`.

## التثبيت

```
عمار مكتبة تحميل ecmwf_api_client
```

أو من داخل مشروعك:

```apl
استورد ecmwfapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ecmwfapi`، فلازم تكون متسطبة:

```
pip install ecmwf-api-client
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 30، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكموفابي_ابي_API_استثناء` | `ecmwfapi.api.APIException` | دالة |
| `يكموفابي_ابي_API_ريكويست` | `ecmwfapi.api.APIRequest` | دالة |
| `يكموفابي_ابي_API_ريكويست_شو_معلومات` | `ecmwfapi.api.APIRequest.show_info` | دالة |
| `يكموفابي_ابي_API_ريكويست_يكسيكوت` | `ecmwfapi.api.APIRequest.execute` | دالة |
| `يكموفابي_ابي_API_مفتاح_فيتش_خطأ` | `ecmwfapi.api.APIKeyFetchError` | دالة |
| `يكموفابي_ابي_API_مفتاح_نوت_فاوند_خطأ` | `ecmwfapi.api.APIKeyNotFoundError` | دالة |
| `يكموفابي_ابي_ECMWF_بيانات_سيرفير` | `ecmwfapi.api.ECMWFDataServer` | دالة |
| `يكموفابي_ابي_ECMWF_بيانات_سيرفير_ريتريف` | `ecmwfapi.api.ECMWFDataServer.retrieve` | دالة |
| `يكموفابي_ابي_ECMWF_سيرفيك` | `ecmwfapi.api.ECMWFService` | دالة |
| `يكموفابي_ابي_ECMWF_سيرفيك_يكسيكوت` | `ecmwfapi.api.ECMWFService.execute` | دالة |
| `يكموفابي_ابي_إعادة_محاولة_خطأ` | `ecmwfapi.api.RetryError` | دالة |
| `يكموفابي_ابي_برينت_ويث_تيميستامب` | `ecmwfapi.api.print_with_timestamp` | دالة |
| `يكموفابي_ابي_جلب_ابي_ورل` | `ecmwfapi.api.get_api_url` | دالة |
| `يكموفابي_ابي_جلب_ابيكي_قيم` | `ecmwfapi.api.get_apikey_values` | دالة |
| `يكموفابي_ابي_جلب_ابيكي_قيم_فروم_ركفيل` | `ecmwfapi.api.get_apikey_values_from_rcfile` | دالة |
| `يكموفابي_ابي_جلب_ابيكي_قيم_فروم_ينفيرون` | `ecmwfapi.api.get_apikey_values_from_environ` | دالة |
| `يكموفابي_ابي_روبوست` | `ecmwfapi.api.robust` | دالة |
| `يكموفابي_ابي_كونيكتيون` | `ecmwfapi.api.Connection` | دالة |
| `يكموفابي_ابي_كونيكتيون_GET` | `ecmwfapi.api.Connection.GET` | دالة |
| `يكموفابي_ابي_كونيكتيون_POST` | `ecmwfapi.api.Connection.POST` | دالة |
| `يكموفابي_ابي_كونيكتيون_استدعاء` | `ecmwfapi.api.Connection.call` | دالة |
| `يكموفابي_ابي_كونيكتيون_انتظار` | `ecmwfapi.api.Connection.wait` | دالة |
| `يكموفابي_ابي_كونيكتيون_ريدي` | `ecmwfapi.api.Connection.ready` | دالة |
| `يكموفابي_ابي_كونيكتيون_سوبميت` | `ecmwfapi.api.Connection.submit` | دالة |
| `يكموفابي_ابي_كونيكتيون_كلينوب` | `ecmwfapi.api.Connection.cleanup` | دالة |
| `يكموفابي_ابي_كونيكتيون_نتيجة` | `ecmwfapi.api.Connection.result` | دالة |
| `يكموفابي_ابي_نو_سجل` | `ecmwfapi.api.no_log` | دالة |
| `يكموفابي_ابي_يجنور_303` | `ecmwfapi.api.Ignore303` | دالة |
| `يكموفابي_ابي_يجنور_303_ريديريكت_ريكويست` | `ecmwfapi.api.Ignore303.redirect_request` | دالة |
| `يكموفابي_ابي_يجنور_303_هتب_خطأ_303` | `ecmwfapi.api.Ignore303.http_error_303` | دالة |
| `يكموفابي_ابي_افتراضي_ركفيل_PATH` | `ecmwfapi.api.DEFAULT_RCFILE_PATH` | ثابت |
| `يكموفابي_ابي_فيرسيون` | `ecmwfapi.api.VERSION` | ثابت |
