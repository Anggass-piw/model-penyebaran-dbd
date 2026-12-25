# model-penyebaran-dbd

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Kesehatan-10B981?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Model ODE penularan demam berdarah (SEIR manusia + SEI vektor), estimasi R0, kalibrasi parameter terhadap kasus bulanan, dan visualisasi dinamika.

![Preview model-penyebaran-dbd](assets/preview.png)

## Struktur Proyek

```
model-penyebaran-dbd/
├── .gitignore
├── requirements.txt
├── data/
│   ├── kasus_dbd_bulanan.csv
├── src/
│   ├── fit_params.py
│   ├── host_vector_ode.py
│   ├── plot_dynamics.py
│   ├── r0_estimator.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/r0_estimator.py
python src/fit_params.py
python src/plot_dynamics.py
```

Grafik dinamika tersimpan di `dbd_dynamics.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
