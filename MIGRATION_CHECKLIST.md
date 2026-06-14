# Daftar Tugas Migrasi: catur

Berikut adalah daftar langkah migrasi repositori ini ke GitHub:

- [ ] Bersihkan file dependensi/cache lokal (node_modules, .next, .venv, build, dist, dll.)
- [ ] Pastikan tidak ada file rahasia (.env, config.json berisi API key) yang belum masuk .gitignore
- [ ] Inisialisasi Git: \git init\
- [ ] Tambahkan file ke staging: \git add .\
- [ ] Commit pertama: \git commit -m "Initial commit"\
- [ ] Buat repositori baru di GitHub dengan nama: \$(@{Path=arsip-random/catur; RepoName=catur; Visibility=Public; Tech=static; Lang=HTML; Frame=HTML/CSS/JS (Static); LicenseType=MIT}.RepoName)\ (Public)
- [ ] Hubungkan remote: \git remote add origin https://github.com/MIkhayl-05/catur.git\
- [ ] Ganti nama cabang menjadi main: \git branch -M main\
- [ ] Push ke GitHub: \git push -u origin main\