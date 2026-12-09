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

Эхний Pynguin туршилт ба coverage-ийн ажиглалтыг
[`results/pynguin/observations.md`](results/pynguin/observations.md)-д,
автоматаар үүссэн тест болон тайланг нэг хавтсанд хадгалав. Hypothesis-ийн
шинж чанар ба олдсон эсрэг жишээг
[`results/hypothesis/observations.md`](results/hypothesis/observations.md)-д
тэмдэглэв. AI тестийн coverage feedback, нэгтгэсэн үр дүн, дүгнэлтийг
[`results/ai/comparison.md`](results/ai/comparison.md)-д үзнэ; хоёр дахь тусдаа
AI туслахын suite-ийг гарал үүсэл зохиохгүйн тулд pending гэж үлдээв.

Бүх дууссан suite-ийг дахин ажиллуулах команд:

```powershell
.\.tools\python\python.exe -X utf8 -m pytest -q `
  results\pynguin\test_calc.py `
  tests\test_hypothesis_properties.py `
  tests\test_ai_suite_1_initial.py `
  tests\test_ai_suite_1_feedback.py `
  --cov=calc --cov-report=term-missing
```

Энэ ажиллуулалт гурван хүлээгдэж буй failure гаргана: бүгд баримтжуулсан
онооны хүрээ/алдааны гэрээтэй зөрсөн `lab=41` оролтыг илрүүлнэ. Туршилтын
зорилго нь энэ зөрүүг ил гаргах тул `calc.py`-г өөрчлөөгүй.

> 1. Сануулга: 5 commit 21 секундэд үүссэн, results/ бүгд commit-оос өмнө гарсан — ажлын явцаар commit хий.
