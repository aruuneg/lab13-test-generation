# AI suite 2 — ChatGPT

**Гарал үүсэл:** Хэрэглэгч ChatGPT-ийн үүсгэсэн гэж тэмдэглэсэн дараах pytest
suite-ийг project session-д өгсөн; файл дахь test code-г өөрчлөлтгүй хадгалсан.
Эх сурвалжийн test code: [`test_ai_suite_2_chatgpt.py`](../../tests/test_ai_suite_2_chatgpt.py).

**Бодит ажиллуулалт:** 69 passed, 1 failed; `pytest-cov`-оор `calc.py`-ийн
39/39 statement буюу 100% мөрийн coverage. Бүтэлгүй тест нь
`test_total_score_invalid_inputs_raise_value_error[5-41-5-5-15]`: `lab=41`
үед спецификацын дагуу `ValueError` хүлээсэн боловч функц алдаа үүсгээгүй.

**Тестийн чанар ба шалгалт:** `letter_grade`, `gpa`, `scholarship`,
`total_score`-ийн boundary болон invalid-input шалгалтуудыг хамарсан. Гэхдээ
max/min total-score жишээ болон дүнгийн зарим шалгалтууд давхардсан тул
илүүдэлтэй; мөн component boundary тестийн хэсэг үр дүнг яг хүлээгдэж буй
утгатай тулгахгүй, зөвхөн 0–100 хязгаарыг шалгана. Хүлээгдэж буй утгуудыг
`calc.py` docstring specification-тай тулгахад буруу oracle/hallucination
илрээгүй. Хэрэглэгчийн өгсөн ChatGPT-ийн дараагийн review мөн suite-ийн
хүлээгдэж буй утгууд ба API-г зөв гэж баталж, `lab=41` шалгалт нь hallucination
биш, production кодын specification зөрчлийг илрүүлж байгааг тодруулсан.
Тиймээс hallucination жишээ болон засвар байхгүй; review-ийн үр дүнг хуурамч
жишээгээр орлуулсангүй. 100% coverage нь correctness батлахгүй; `lab=41`
failure үүнийг харуулж байна.
