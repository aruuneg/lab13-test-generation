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
Дараагийн ChatGPT review нь буруу хүлээгдэж буй утга, зохиомол API илрээгүй гэж
баталсан; `lab=41` шалгалт нь зөв oracle тул defect илрүүлэлт, hallucination
хоёрын ялгааг тэмдэглэв.

## Үр дүн ба coverage

| Арга / багц | Тохиргоо | Үр дүн | Мөрийн coverage | Алдаа илрүүлэлт ба тестийн чанар |
|---|---|---:|---:|---|
| Pynguin | Python 3.12.10, Pynguin 0.48.0, seed 13, 30 секунд | 25 passed, 2 xfailed | 97% (Pynguin bytecode: 96.36%) | Нууц алдааг заасан assertion илрээгүй; автоматаар үүсгэсэн тест |
| Hypothesis | 8 property, дөрвөн төрөл; зориуд өргөн `lab=0..50` | 16 passed, 2 failed | 92% | `lab=41`-ийг shrink хийж 101 буцаах болон ValueError үүсэхгүйг илрүүлсэн |
| Copilot suite 1, эхний | 4 representative test | 4 passed | 51% | Алдаа илрээгүй; зааг болон invalid input хамраагүй |
| Copilot suite 1, feedback-ийн дараа | Coverage тайлангаар 1 iteration өргөтгөсөн | 36 passed, 1 failed | 100% | `lab=41` дээр алдааны гэрээ зөрчсөнийг илрүүлсэн |
| ChatGPT suite 2 | Хэрэглэгчээс өгсөн тестийн код, өөрчлөлтгүй | 69 passed, 1 failed | 100% | `lab=41` invalid-input тест илрүүлсэн; давхардал ба сул хүрээ/assertion байна |
| Дууссан бүх suite | Дээрх тестүүдийг нэгтгэн ажиллуулсан | 146 passed, 4 failed, 2 xfailed | 100% | Дөрвөн failure бүгд ижил specification mismatch |

ChatGPT-ийн дараагийн review бодит hallucination илрээгүй гэж дүгнэсэн.
Тиймээс hallucination жишээ зохиохын оронд энэ үр дүнг бүртгэв; rubric заавал бодит
hallucination жишээ шаардвал энэ нэг дэд шаардлага одоогоор биелээгүй.

Нийт ажиллуулалтаар гарсан дөрвөн failure бүгд `lab=41`-тэй холбоотой:
өргөн мужийн нийт оноо 101 болж, тухайн оролтод `ValueError` үүсээгүй.
ChatGPT suite яг `lab=41`-ийг `ValueError` хүлээж шалгаснаар алдааны гэрээг
илрүүлсэн. Хүлээгдэж буй failure-уудыг зорилтот модульд засвар хийж арилгаагүй;
энэ ажил тестийн туршилтын үр дүнг хадгалах тухай.

## Дүгнэлт

1. Pynguin-ийн 30 секундийн хайлт 25 тест давж, 2 xfailed гаргасан бөгөөд өөрийн bytecode хэмжүүрээр 96.36%, pytest-cov-оор 97% мөрийн coverage авсан.
2. Pynguin-ийн давуу тал нь тестийг автоматаар үүсгэхэд боловч энэ ажиллуулалтаар нууц алдааг илрүүлсэн бүтэлгүй assertion гараагүй.
3. Hypothesis-ийн найман property дөрвөн төрлийг хамарч 16 шалгалт давсан бөгөөд зориуд өргөн `lab=0..50` мужаас алдааг олсон.
4. Hypothesis-ийн shrink хийсэн `lab=41` эсрэг жишээ 101 оноо буцааж, тухайн оролт ValueError өгөөгүйг харуулсан нь property тестийн гол давуу тал байв.
5. Copilot suite 1-ийн эхний хувилбар 51% coverage-тэй байсан бол coverage feedback-ийн нэг давталт зааг болон invalid-input шалгалт нэмж 100% болгосон.
6. ChatGPT suite 2 нь олон boundary болон invalid-input жишээтэй бөгөөд 100% coverage-тэй ч давхардсан тест, зөвхөн муж шалгах сул assertion агуулсан.
7. Copilot ба ChatGPT-ийн suite хоёулаа production код `lab=41` дээр ValueError үүсгэхгүй байгааг илрүүлсэн боловч coverage өндөр байх нь зөв үр дүнгийн баталгаа болсонгүй.
8. ChatGPT-ийн дараагийн review ч буруу хүлээгдэж буй утга илрээгүйг баталсан тул hallucination жишээ зохиогоогүй, харин бодит сул assertion-ийг чанарын асуудал гэж бүртгэв.
9. Бүх suite нэгтгэхэд 146 passed, 4 failed, 2 xfailed, 100% мөрийн coverage гарсан бөгөөд дөрвөн failure нь нэг specification mismatch-ийг давтан баталсан.
