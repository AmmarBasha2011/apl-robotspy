Last updated: 2026-12-06

# مكتبة robotspy للغة APL

مكتبة robots للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `robots`.

## التثبيت

```
عمار مكتبة تحميل robotspy
```

أو من داخل مشروعك:

```apl
استورد robots
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `robots`، فلازم تكون متسطبة:

```
pip install robotspy
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 31، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روبوتس_بارسير_توكين` | `robots.parser.Token` | دالة |
| `روبوتس_بارسير_توكين_نوع` | `robots.parser.TokenType` | دالة |
| `روبوتس_بارسير_جين_توكينس` | `robots.parser.gen_tokens` | دالة |
| `روبوتس_بارسير_حالة` | `robots.parser.State` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير` | `robots.parser.RobotsParser` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_بارس_توكينس` | `robots.parser.RobotsParser.parse_tokens` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_جد_روليس` | `robots.parser.RobotsParser.find_rules` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_جين_ملف` | `robots.parser.RobotsParser.gen_file` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_جين_وري` | `robots.parser.RobotsParser.gen_uri` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_حدّث_روليس` | `robots.parser.RobotsParser.update_rules` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_ديدوب_سلاش` | `robots.parser.RobotsParser.dedup_slash` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_ستارتسويث_باتيرن` | `robots.parser.RobotsParser.startswith_pattern` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_فروم_ملف` | `robots.parser.RobotsParser.from_file` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_فروم_نص` | `robots.parser.RobotsParser.from_string` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_فروم_وري` | `robots.parser.RobotsParser.from_uri` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_كان_فيتش` | `robots.parser.RobotsParser.can_fetch` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_نورماليز_ورل` | `robots.parser.RobotsParser.normalize_url` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_هل_اجينت_فاليد` | `robots.parser.RobotsParser.is_agent_valid` | دالة |
| `روبوتس_بارسير_رول` | `robots.parser.Rule` | دالة |
| `روبوتس_بارسير_ريكويست_معدل` | `robots.parser.RequestRate` | دالة |
| `روبوتس_بارسير_يرورس` | `robots.parser.Errors` | دالة |
| `روبوتس_روبوتبارسير_جين_أسطر` | `robots.robotparser.gen_lines` | دالة |
| `روبوتس_روبوتبارسير_روبوت_ملف_بارسير` | `robots.robotparser.RobotFileParser` | دالة |
| `روبوتس_روبوتبارسير_روبوت_ملف_بارسير_اقرأ` | `robots.robotparser.RobotFileParser.read` | دالة |
| `روبوتس_روبوتبارسير_روبوت_ملف_بارسير_بارس` | `robots.robotparser.RobotFileParser.parse` | دالة |
| `روبوتس_روبوتبارسير_روبوت_ملف_بارسير_ريكويست_معدل` | `robots.robotparser.RobotFileParser.request_rate` | دالة |
| `روبوتس_روبوتبارسير_روبوت_ملف_بارسير_سيت_مابس` | `robots.robotparser.RobotFileParser.site_maps` | دالة |
| `روبوتس_روبوتبارسير_روبوت_ملف_بارسير_ضبط_ورل` | `robots.robotparser.RobotFileParser.set_url` | دالة |
| `روبوتس_روبوتبارسير_روبوت_ملف_بارسير_كراول_تأخير` | `robots.robotparser.RobotFileParser.crawl_delay` | دالة |
| `روبوتس_روبوتبارسير_روبوت_ملف_بارسير_متيم` | `robots.robotparser.RobotFileParser.mtime` | دالة |
| `روبوتس_روبوتبارسير_روبوت_ملف_بارسير_موديفيد` | `robots.robotparser.RobotFileParser.modified` | دالة |
| `روبوتس_بارسير_روبوتس_بارسير_AGENT_NOT_VALID` | `robots.parser.RobotsParser.AGENT_NOT_VALID` | ثابت |
| `روبوتس_بارسير_روبوتس_بارسير_ونيكسبيكتيد_LINE` | `robots.parser.RobotsParser.UNEXPECTED_LINE` | ثابت |
