Last updated: 2026-12-13

# مكتبة pyexcel_ods للغة APL

مكتبة pyexcel_ods للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyexcel_ods`.

## التثبيت

```
عمار مكتبة تحميل pyexcel_ods
```

أو من داخل مشروعك:

```apl
استورد pyexcel_ods
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyexcel_ods`، فلازم تكون متسطبة:

```
pip install pyexcel-ods
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 16، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكسيل_ودس_جلب_بيانات` | `pyexcel_ods.get_data` | دالة |
| `بيكسيل_ودس_ساف_بيانات` | `pyexcel_ods.save_data` | دالة |
| `بيكسيل_ودس_ودسر_ODS_بوك` | `pyexcel_ods.odsr.ODSBook` | دالة |
| `بيكسيل_ودس_ودسر_ODS_بوك_أغلق` | `pyexcel_ods.odsr.ODSBook.close` | دالة |
| `بيكسيل_ودس_ودسر_ODS_بوك_اقرأ_شيت` | `pyexcel_ods.odsr.ODSBook.read_sheet` | دالة |
| `بيكسيل_ودس_ودسر_ODS_بوك_ين_كونتينت` | `pyexcel_ods.odsr.ODSBookInContent` | دالة |
| `بيكسيل_ودس_ودسر_ODS_شيت` | `pyexcel_ods.odsr.ODSSheet` | دالة |
| `بيكسيل_ودس_ودسر_ODS_شيت_رو_مكرر` | `pyexcel_ods.odsr.ODSSheet.row_iterator` | دالة |
| `بيكسيل_ودس_ودسر_ODS_شيت_كولومن_مكرر` | `pyexcel_ods.odsr.ODSSheet.column_iterator` | دالة |
| `بيكسيل_ودس_ودسو_ODS_شيت_وريتير` | `pyexcel_ods.odsw.ODSSheetWriter` | دالة |
| `بيكسيل_ودس_ودسو_ODS_شيت_وريتير_أغلق` | `pyexcel_ods.odsw.ODSSheetWriter.close` | دالة |
| `بيكسيل_ودس_ودسو_ODS_شيت_وريتير_اكتب_رو` | `pyexcel_ods.odsw.ODSSheetWriter.write_row` | دالة |
| `بيكسيل_ودس_ودسو_ODS_شيت_وريتير_اكتب_سيل` | `pyexcel_ods.odsw.ODSSheetWriter.write_cell` | دالة |
| `بيكسيل_ودس_ودسو_ODS_وريتير` | `pyexcel_ods.odsw.ODSWriter` | دالة |
| `بيكسيل_ودس_ودسو_ODS_وريتير_أغلق` | `pyexcel_ods.odsw.ODSWriter.close` | دالة |
| `بيكسيل_ودس_ودسو_ODS_وريتير_إنشاء_شيت` | `pyexcel_ods.odsw.ODSWriter.create_sheet` | دالة |
| `بيكسيل_ودس_ودسر_وفيسينس` | `pyexcel_ods.odsr.OFFICENS` | ثابت |
| `بيكسيل_ودس_ودسو_وفيسينس` | `pyexcel_ods.odsw.OFFICENS` | ثابت |
