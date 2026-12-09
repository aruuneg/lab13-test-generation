# Pynguin туршилт

- Орчин: Python 3.12.10, Pynguin 0.48.0, Windows.
- Ажиллуулалт: `PYNGUIN_DANGER_AWARE=1`; UTF-8 горим, seed `13`, хайлтын дээд хугацаа 30 секунд, `calc` модуль.
- Үүссэн тест: [`test_calc.py`](test_calc.py); Pynguin тайлан: [`pynguin-report/`](pynguin-report/).
- Pynguin-ийн өөрийн `statistics.csv` дахь `calc` coverage: `0.963636...` буюу 96.36%.
- Pytest-аар үүсгэсэн тестийг ажиллуулахад: 25 passed, 2 xfailed; `pytest-cov` мөрийн coverage 39 statement-ийн 38, буюу 97% (нэг statement ажиллаагүй).

Эхний ажиллуулалтаар Windows-ийн CP1252 гаралтын кодчилол тестийн экспортод
UnicodeEncodeError өгсөн; Pynguin энэ экспортын алдаатай ч 0 exit code буцаасан.
`-X utf8`-аар дахин ажиллуулахад тест экспортлогдож, Pytest-аар шалгагдсан.
Иймд эхний run-ийг амжилттай экспорт гэж тооцоогүй. Pynguin өөрийн bytecode
coverage болон pytest-cov мөрийн coverage өөр хэмжүүр тул хоёр хувь шууд
ижил байх албагүй. Хайлт дуусахад хэд хэдэн generated test execution timeout
мэдээлсэн; тайлангийн coverage нь энэхүү хязгаартай хайлтын ажиглалт болно.
