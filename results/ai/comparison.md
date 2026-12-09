# AI тестүүдийн харьцуулалт

## Гарал үүсэл ба coverage feedback

Suite 1-ийг энэ project session дахь Copilot үүсгэсэн; бодит ажиллуулсан файлууд
нь [`test_ai_suite_1_initial.py`](../../tests/test_ai_suite_1_initial.py) болон
[`test_ai_suite_1_feedback.py`](../../tests/test_ai_suite_1_feedback.py).
Эхний хувилбар ердийн жишээнүүдээр дөрвөн test ажиллуулж 51% мөрийн coverage
өгсөн. Coverage feedback-д 19/39 statement дутуу байсан тул дараагийн ганц
итерацид дүнгийн заагууд, хоосон жагсаалт, тэтгэлгийн бүх шат ба алдааны оролт,
нийт онооны зааг/алдааны гэрээг нэмэв. Энэ засварын дараа coverage 100% болсон
ч `lab=41`-д `ValueError` үүсээгүй нэг гэрээний шалгалт бүтэлгүйтэв. Эхний
хувилбарын засвар нь хамрах хүрээ дутуу байсныг нөхсөн; үүсгэсэн хүлээгдэж буй
утгуудыг docstring-тай тулгахад баталгаагүй API эсвэл спецификацын
hallucination ажиглагдаагүй. Coverage хүрэх нь зөв үр дүнгийн баталгаа биш.

Suite 2 нь хэрэглэгчийн өгсөн ChatGPT тестийн код бөгөөд
[`test_ai_suite_2_chatgpt.py`](../../tests/test_ai_suite_2_chatgpt.py)-д
өөрчлөлтгүй нэмэгдсэн. Гарал үүслийн тэмдэглэл, тестийн чанарын үнэлгээ,
ажиллуулалтын үр дүнг [`suite_2_chatgpt.md`](suite_2_chatgpt.md)-д хадгалав.

## Үр дүн ба coverage

| Арга / багц | Үр дүн | Coverage | Тайлбар |
|---|---:|---:|---|
| Pynguin үүсгэсэн тест | 25 passed, 2 xfailed | 97% мөр (`pytest-cov`); 96.36% Pynguin bytecode metric | Өөр өөр хэмжүүр |
| Hypothesis properties | 16 passed, 2 failed | 92% мөр | Хоёр failure нь `lab=41` оролтоор илэрсэн |
| Copilot suite 1, эхний хувилбар | 4 passed | 51% мөр | Feedback-ээс өмнө |
| Copilot suite 1, feedback-ийн дараа | 36 passed, 1 failed | 100% мөр | Нэг failure нь `lab=41` оролтод алдааны гэрээ зөрчсөн |
| ChatGPT suite 2 | 69 passed, 1 failed | 100% мөр | `lab=41` дээрх алдааны гэрээг алдсан |
| Дууссан бүх suite нэгтгэсэн | 146 passed, 4 failed, 2 xfailed | 100% мөр | Дөрвөн failure нь ижил specification mismatch-ийг илрүүлнэ |

Нийт ажиллуулалтаар гарсан дөрвөн failure бүгд `lab=41`-тэй холбоотой:
өргөн мужийн нийт оноо 101 болж, тухайн оролтод `ValueError` үүсээгүй.
ChatGPT suite яг `lab=41`-ийг `ValueError` хүлээж шалгаснаар алдааны гэрээг
илрүүлсэн. Хүлээгдэж буй failure-уудыг зорилтот модульд засвар хийж арилгаагүй;
энэ ажил тестийн туршилтын үр дүнг хадгалах тухай.

## Дүгнэлт

1. Pynguin-ийн 30 секундийн хайлт 25 тест амжилттай, 2 тест xfailed үр дүн гаргаж, өөрийн bytecode хэмжүүрээр 96.36% coverage тайлагнав.
2. Pytest-cov Pynguin-ийн тестээр 97% мөрийн coverage хэмжсэн тул эдгээр хоёр хувь ижил хэмжүүр биш.
3. Анхны Pynguin экспорт CP1252 кодчиллын алдаатай байсан бөгөөд UTF-8 горимоор дахин ажиллуулахад тест амжилттай экспортлогдсон.
4. Hypothesis-ийн найман property дөрвөн ангиллыг хамарч, 16 шалгалт тэнцэж хоёр specification mismatch илрүүлэв.
5. Хоёр mismatch-ийн хамгийн бага эсрэг жишээ нь `lab=41` бөгөөд нийт оноо 101 болсныг туршилт харуулсан.
6. Copilot suite 1-ийн эхний хувилбар 51% coverage өгч, coverage feedback-ийн дараах нэг итераци мөрийн coverage-ийг 100% болгосон.
7. 100% coverage болсон ч `lab=41` утгад `ValueError` хүлээсэн шалгалт бүтэлгүй хэвээр үлдсэн тул coverage нь correctness-ийн баталгаа биш.
8. Хэрэглэгчийн өгсөн ChatGPT suite 69 шалгалт давж, `lab=41` алдааны гэрээг алдсан нэг failure гаргасан; line coverage 100% байв.
9. Дууссан suite-үүдийг нэгтгэхэд 146 passed, 4 failed, 2 xfailed бөгөөд дөрвөн failure ижил specification mismatch-ийг баталгаажуулав.
