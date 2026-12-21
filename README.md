# AI Engineering Journey  🚀

Self-study log menuju AI Engineer. Belajar Python dari asas **tulis code sendiri tanpa AI autocomplete**. AI digunakan sebagai tuotr (hint & review) sahaja. 

## Struktur 

| Folder | Isi |
| --- | --- |
| `week-01/` | Asas Python: function, string, dict, loop, f-string | 
| `week-02/` | Mini-project: Race Results Processor |

## ⭐ Race Results Processor (`week-02/`) 

Process data timing race dari fail CSV dan hasilkan ranking 

**Features** 
- Baca CSV result mentah 
- Bersihkan data kotor (`.strip()`)
- Abaikan peserta DNF / DNS 
- Kira pace setiap finisher (min/km) 
- Ranking overall + ranking ikut kategori 
- Export hasil ke `results_ranked.csv`

**Cara run** 
``` bash
python week-02/race.py 
```

**Contoh output (`results_ranked.csv`) ** 

| rank | cat rank | bib | name | category | finish_time | pace | 
|---|---|---|---|---|----|---|
| 1 | 1 | 103 | Raj | Men Open | 00:42:15 | 04:13/km |
| 2 | 2 | 108 | Kai | Men Open | 00:42:50 | 04:35/km |
| 3 | 3 | 101 | Ali | Men Open | 00:48:30 | 04:51/km |

**Apa yang aku belajar**
- Corak group-by guna dict: kira, jumlah, dan kumpul data ikut kategori
- Pecahkan masalah kepada formula kecil (contoh: masa → saat → pace), lepas tu guna balik dalam function lain
- Guna `if/else` dan `continue` untuk tapis data (contoh: skip DNF/DNS)
- Data sebenar selalu kotor, so kena bersihkan dulu (`.strip()`)

## Kenapa projek ni
Aku kerja dalam bidang event timing & registration untuk acara larian. Projek ni guna jenis data yang aku jumpa hari-hari, so aku boleh faham bukan saja code, tapi juga kenapa setiap step tu penting.

