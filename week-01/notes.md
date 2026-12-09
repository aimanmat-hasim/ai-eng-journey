# Week 01 Notes

## 1. Corak mengira (counting pattern)
Langkah:
1. **Faham soalan dulu.** Apa nak dikira, dan ikut apa? → tentukan **key** dan **value**
2. Buat dict kosong: `counts = {}`
3. `for` loop: ambil setiap item dari data, satu-satu
4. Ambil key dari item: `cat = r["category"]`
5. `if/else`: key dah ada → tambah 1, belum ada → mula dengan 1
6. `return counts` (sebaris dengan `for`, bukan dalam dia)

```python
counts = {}
for r in data:
    key = r["category"]
    if key in counts:
        counts[key] = counts[key] + 1
    else:
        counts[key] = 1
return counts
```

Variasi:
- Jumlah (SUM) → tambah `fee`, bukan `1`
- Ada syarat → `if status != "Finished": continue`
- Rekod terbaik → bukan tambah, tapi **ganti** kalau lagi laju (`<`)

## 2. Konsep lain
- `def` + `return` → buat function. `print` = papar, `return` = hantar balik nilai
- `split(":")` → pecah string jadi list. `int()` → tukar string jadi nombor
- `//` → bahagi, ambil nombor bulat. `%` → ambil baki
- f-string `f"{m:02d}"` → nombor 2 digit, isi 0 kat depan
- Slicing `s[0:3]` → ambil 3 benda pertama (nombor belakang tak masuk)

## 3. Bug yang aku selalu buat
- `return` / `print` salah indent
- Guna list penuh (`statuses`) bila patut guna item (`s`)
- Salah pilih key (`fee` vs `event`)
- String × nombor → string berulang, bukan kira