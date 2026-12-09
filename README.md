# Лаб 13 — Тест үүсгэх туршилт

Энэ төсөлд `calc.py` модулийн тестүүдийг Pynguin болон Hypothesis-аар
туршина. Зөв хариуг `calc.py`-ийн docstring дахь спецификацаар тогтооно.

## Орчныг бэлтгэх

```powershell
.\setup.ps1
```

Скрипт Python 3.12.10-ийн portable хувилбар болон хамаарлуудыг зөвхөн
`.tools\` дотор суулгана; системийн Python эсвэл PATH-д өөрчлөлт хийхгүй.
Туршилтуудыг `.tools\python\python.exe -m pytest` командаар ажиллуулна.

## Явц ба үр дүн

Зөв хариуг `calc.py`-ийн docstring дахь спецификацаар тогтоож, нууц алдааг
кодыг гараар засахын оронд тестийн үр дүнгээр илрүүлэв.

### A — Pynguin

Python 3.12.10, Pynguin 0.48.0, seed `13`, `calc` модуль дээр 30 секундийн
хайлт ажиллуулав. Үүсгэсэн `results/pynguin/test_calc.py` тестүүд
**25 passed, 2 xfailed**; Pytest-cov мөрийн coverage **97%** (39 statement-ийн
38), Pynguin-ийн bytecode coverage **96.36%** байв. Амжилтгүй экспорт болсон
анхны оролдлогыг тооцоогүй; Windows CP1252 Unicode алдааны дараа UTF-8 горимоор
дахин үүсгэж, тестийг ажиллуулсан. Үүсгэлтийн хугацааны хязгаар, timeout
ажиглалт, coverage тайлан: [`results/pynguin/observations.md`](results/pynguin/observations.md)
болон [`results/pynguin/pynguin-report/`](results/pynguin/pynguin-report/).

### B — Hypothesis

`tests/test_hypothesis_properties.py`-д **8 property**, дөрвөн төрөл бий:
хязгаар/спецификаци, инвариант, метаморфик, алдааны гэрээ. `total_score`-ийн
лабораторийн генераторыг зориуд `0..50` болгож өргөн хүрээтэй авсан
(спецификацын зөв муж `0..40`). Hypothesis **lab=41** эсрэг жишээ олсон:
`total_score(10, 41, 10, 10, 30) == 101`, мөн энэ оролтод `ValueError` үүсээгүй.
Property-ийн ажиллуулалт **16 passed, 2 failed**, мөрийн coverage **92%**;
дэлгэрэнгүй нь [`results/hypothesis/observations.md`](results/hypothesis/observations.md)-д.

### C — Хоёр AI тестийн багц

| Багц ба тохиргоо | Үр дүн | Мөрийн coverage | Алдаа илрүүлэлт, чанарын ажиглалт |
|---|---:|---:|---|
| Copilot suite 1 — эхний 4 тест | 4 passed | 51% | Алдаа илрүүлээгүй; энгийн жишээнүүдээр хязгаарлагдсан |
| Copilot suite 1 — coverage feedback-ийн 1 давталт | 36 passed, 1 failed | 100% | `lab=41`-д `ValueError` хүлээж, specification mismatch-ийг илрүүлсэн |
| ChatGPT suite 2 — хэрэглэгчийн өгсөн код, өөрчлөлтгүй | 69 passed, 1 failed | 100% | `lab=41` invalid-input шалгалтаар илрүүлсэн; давхардсан жишээ болон зөвхөн хүрээ шалгасан assertion байна |
| Pynguin — 30 секунд, seed 13 | 25 passed, 2 xfailed | 97% | Ажиллуулалтаар нууц алдааг заасан бүтэлгүй assertion гараагүй |
| Hypothesis — `lab=0..50` зориуд өргөн стратеги | 16 passed, 2 failed | 92% | `lab=41`-ийг хамгийн бага эсрэг жишээ болгон багасгаж, алдааг илрүүлсэн |

Coverage-feedback давталтын өмнө Copilot suite 1 **51%** coverage-тэй байсан.
Coverage тайланд 39 statement-ийн 19 нь дутуу байсны дагуу зааг, хоосон жагсаалт,
тэтгэлгийн шат, invalid-input тест нэмж, coverage **100%** болсон. Гэсэн ч
coverage нэмэгдсэнээр correctness батлагдаагүй: `lab=41` шалгалт бүтэлгүйтсэн.
AI suite-үүдийн засвар болон hallucination шалгалт:
[`results/ai/comparison.md`](results/ai/comparison.md),
[`results/ai/suite_2_chatgpt.md`](results/ai/suite_2_chatgpt.md).
Spec-тай тулгасан тестүүдэд буруу хүлээгдэж буй утга буюу hallucination
илрээгүй тул зохиомол жишээ нэмээгүй; харин давхардсан болон сул assertion-ийг
тестийн чанарын сул тал гэж тусад нь тэмдэглэсэн. ChatGPT-ийн дараагийн review
энэ дүгнэлтийг баталгаажуулж, `lab=41` assertion зөв бөгөөд production кодын
алдааг илрүүлж байгааг тэмдэглэсэн. Яг review-ийн тэмдэглэл
[`results/ai/suite_2_chatgpt.md`](results/ai/suite_2_chatgpt.md)-д байна.

### Нэгтгэсэн үр дүн ба дүгнэлт

Бүх дууссан suite-ийг нэгтгэхэд **146 passed, 4 failed, 2 xfailed**, мөрийн
coverage **100%**. Дөрвөн failure бүгд ижил `lab=41` specification mismatch-ийг
харуулдаг тул үүнийг дөрвөн тусдаа алдаа гэж тооцоогүй. Арга тус бүрийн дэлгэрэнгүй
харьцуулалт ба **9 өгүүлбэртэй Монгол дүгнэлт** [`results/ai/comparison.md`](results/ai/comparison.md)-д.
Нууц алдааг баримтжуулахын тулд `calc.py`-г өөрчлөөгүй; эдгээр бүртгэгдсэн
failure-ууд зориуд үлдсэн.

Бүх дууссан suite-ийг дахин ажиллуулах команд:

```powershell
.\.tools\python\python.exe -X utf8 -m pytest -q `
  results\pynguin\test_calc.py `
  tests\test_hypothesis_properties.py `
  tests\test_ai_suite_1_initial.py `
  tests\test_ai_suite_1_feedback.py `
  tests\test_ai_suite_2_chatgpt.py `
  --cov=calc --cov-report=term-missing
```

Энэ ажиллуулалт дөрвөн failure гаргана: бүгд баримтжуулсан
онооны хүрээ/алдааны гэрээтэй зөрсөн `lab=41` оролтыг илрүүлнэ. Туршилтын
зорилго нь энэ зөрүүг ил гаргах тул `calc.py`-г өөрчлөөгүй.

> 1. Сануулга: 5 commit 21 секундэд үүссэн, results/ бүгд commit-оос өмнө гарсан — ажлын явцаар commit хий.
