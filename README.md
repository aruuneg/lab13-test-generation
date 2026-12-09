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
тэмдэглэв. AI тестийн харьцуулалт дараагийн хэсэгт бодит туршилтын дараа нэмнэ.

> 1. Сануулга: 5 commit 21 секундэд үүссэн, results/ бүгд commit-оос өмнө гарсан — ажлын явцаар commit хий.
