# model-penyebaran-dbd

Model ODE penularan demam berdarah (SEIR manusia + SEI vektor), estimasi R0, kalibrasi parameter terhadap kasus bulanan, dan visualisasi dinamika.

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
