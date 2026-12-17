# TDD test çalıştırma özeti (17 Aralık 2026)

Komut: `python3 -m pytest -v` (tdd/ klasöründen)
Ortam: Linux VM (Ubuntu 22.04), Python 3.10.12, pytest 9.2.0. NOT: Windows'ta değil, Claude masaüstü uygulamasının Linux VM'inde çalıştı.

## Sonuç
10 test toplandı, 10 geçti (1.14 sn).

## evidence/final_test_output.txt ile karşılaştırma
| Madde | evidence | Bu çalıştırma | Aynı mı |
| --- | --- | --- | --- |
| Test sayısı | 10 | 10 | Evet |
| Test adları ve sırası | 8 + 2 | 8 + 2 | Evet |
| Sonuç | 10 passed | 10 passed | Evet |
| Python | 3.13.18 | 3.10.12 | Hayır (README: 3.10+, uyumlu) |
| pytest | 9.1.1 | 9.2.0 | Hayır (küçük sürüm farkı) |
| Süre | 0.02 sn | 1.14 sn | Hayır (önemsiz) |

Yorum: Davranış aynı. Fark yalnızca araç sürümü ve süre. Windows'ta `py -m pytest -v` ile önceki sohbette de doğrulanmıştı (10/10); bu çalıştırma ikinci, bağımsız doğrulamadır.

## Yan etki
`tdd/.pytest_cache` ve `__pycache__` oluştu; .gitignore bunları zaten dışarıda tutuyor.
