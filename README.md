# مكتبة python_ipware للغة APL

مكتبة python_ipware للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `python_ipware`.

## التثبيت

```
عمار مكتبة تحميل python_ipware
```

أو من داخل مشروعك:

```apl
استورد python_ipware
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `python_ipware`، فلازم تكون متسطبة:

```
pip install python-ipware
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 30، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيثون_يبوار_راوتير_يب_وار` | `python_ipware.router.IpWare` | دالة |
| `بيثون_يبوار_راوتير_يب_وار_جلب_كلينت_يب` | `python_ipware.router.IpWare.get_client_ip` | دالة |
| `بيثون_يبوار_ليجاسي_ديبريكاتيد` | `python_ipware.legacy.deprecated` | دالة |
| `بيثون_يبوار_ليجاسي_ليجاسي_يب_وار` | `python_ipware.legacy.LegacyIpWare` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار` | `python_ipware.legacy.engine.IpWare` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_بروكسي` | `python_ipware.legacy.engine.IpWareProxy` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_بروكسي_هل_بروكسي_تروستيد_قائمة_فاليد` | `python_ipware.legacy.engine.IpWareProxy.is_proxy_trusted_list_valid` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_بروكسي_هل_بروكسي_عدد_فاليد` | `python_ipware.legacy.engine.IpWareProxy.is_proxy_count_valid` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_جلب_بيست_يب` | `python_ipware.legacy.engine.IpWare.get_best_ip` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_جلب_كلينت_يب` | `python_ipware.legacy.engine.IpWare.get_client_ip` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_جلب_ميتا_قيم` | `python_ipware.legacy.engine.IpWare.get_meta_values` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_جلب_ميتا_قيمة` | `python_ipware.legacy.engine.IpWare.get_meta_value` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_ميتا` | `python_ipware.legacy.engine.IpWareMeta` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس` | `python_ipware.legacy.engine.IpWareIpAddress` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس_بارس_يب_ادريس` | `python_ipware.legacy.engine.IpWareIpAddress.parse_ip_address` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس_جلب_يبس_فروم_نص` | `python_ipware.legacy.engine.IpWareIpAddress.get_ips_from_string` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس_يكستراكت_يبف_4` | `python_ipware.legacy.engine.IpWareIpAddress.extract_ipv4` | دالة |
| `بيثون_يبوار_ليجاسي_ينجين_يب_وار_يب_ادريس_يكستراكت_يبف_6` | `python_ipware.legacy.engine.IpWareIpAddress.extract_ipv6` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_بارس_يب` | `python_ipware.modern.parsers.parse_ip` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_ستريب_بورت` | `python_ipware.modern.parsers.strip_port` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_فوروارديد_فور` | `python_ipware.modern.parsers.forwarded_for` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_قسّم_بروكسي_سلسلة` | `python_ipware.modern.parsers.split_proxy_chain` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_قسّم_بروكسي_سلسلة_بوسيتيونس` | `python_ipware.modern.parsers.split_proxy_chain_positions` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_قسّم_ونكوتيد` | `python_ipware.modern.parsers.split_unquoted` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_كلين_يب` | `python_ipware.modern.parsers.clean_ip` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_ونوراب_يبف_4` | `python_ipware.modern.parsers.unwrap_ipv4` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_ونوراب_يبف_4_نيتورك` | `python_ipware.modern.parsers.unwrap_ipv4_network` | دالة |
| `بيثون_يبوار_موديرن_بارسيرس_يب_تير` | `python_ipware.modern.parsers.ip_tier` | دالة |
| `بيثون_يبوار_موديرن_ينجين_موديرن_يب_وار` | `python_ipware.modern.engine.ModernIpWare` | دالة |
| `بيثون_يبوار_موديرن_ينجين_موديرن_يب_وار_جلب_كلينت_يب` | `python_ipware.modern.engine.ModernIpWare.get_client_ip` | دالة |
| `بيثون_يبوار_ليجاسي_TYPE_تشيكينج` | `python_ipware.legacy.TYPE_CHECKING` | ثابت |
| `بيثون_يبوار_ليجاسي_ليجاسي_ديبريكاتيون_ميساج` | `python_ipware.legacy.LEGACY_DEPRECATION_MESSAGE` | ثابت |
| `بيثون_يبوار_موديرن_بارسيرس_TIER_LINK_LOCAL` | `python_ipware.modern.parsers.TIER_LINK_LOCAL` | ثابت |
| `بيثون_يبوار_موديرن_بارسيرس_TIER_بريفات` | `python_ipware.modern.parsers.TIER_PRIVATE` | ثابت |
| `بيثون_يبوار_موديرن_بارسيرس_TIER_جلوبال` | `python_ipware.modern.parsers.TIER_GLOBAL` | ثابت |
| `بيثون_يبوار_موديرن_بارسيرس_TIER_ريجيكت` | `python_ipware.modern.parsers.TIER_REJECT` | ثابت |
| `بيثون_يبوار_موديرن_بارسيرس_TIER_لوباك` | `python_ipware.modern.parsers.TIER_LOOPBACK` | ثابت |
| `بيثون_يبوار_موديرن_ينجين_TIER_جلوبال` | `python_ipware.modern.engine.TIER_GLOBAL` | ثابت |
| `بيثون_يبوار_موديرن_ينجين_TIER_ريجيكت` | `python_ipware.modern.engine.TIER_REJECT` | ثابت |
