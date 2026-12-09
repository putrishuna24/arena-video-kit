# Karakter dan Aturan Dunia — The Last Passenger

Blok ini wajib sama persis di setiap script episode. Jangan diubah tanpa keputusan pemilik.

## Cara generate yang benar (metode ekspresi dulu, diadopsi 9 Des 2026)

- Gaya: live-action sinematik realistis, format horizontal 16:9. Ini film, bukan animasi.
- Emosi dan isi VO ditentukan DULU dalam tabel beat di file episode. Ekspresi wajah ditulis konkret di prompt tiap klip (kata seperti "mata melebar, bibir rapat, napas tertahan", bukan cuma "takut" atau "sedih").
- Video digenerate TANPA dialog: audio cuma ambience. VO ditempel asisten saat menyambung klip, jadi bahasa Indonesia, tempo, dan suara terkunci dari sisi kita, bukan dari Arena.
- Wajah Nadia dikunci oleh gambar referensi `frames/referensi-nadia.jpg`, ditempel di chat Arena setiap generate Klip 1. Klip berikutnya memakai frame terakhir klip sebelumnya sebagai gambar awal.
- Script ditempel langsung sebagai teks dari `episode-aktif.md`, bukan cuma link repo.
- Satu klip satu aksi utama. Camera: static medium shot, jangan ganti sudut drastis antar klip.

## Aturan dunia

- Semua karakter adalah orang Indonesia, wajah Asia Tenggara.
- Satu lokasi utama: gerbong kereta malam terakhir di Indonesia, kursi biru, lampu remang hangat, wajah setiap karakter tetap jelas terlihat, tidak pernah gelap total.
- Setiap stasiun, satu penumpang hilang. Kondektur selalu bersikeras jumlah penumpang tidak pernah berubah.
- Kakek di kursi paling ujung tidak pernah turun, tidak pernah tidur, dan hampir tidak pernah bergerak.
- Tidak ada hantu yang ditampilkan langsung, tidak ada darah, tidak ada kekerasan. Ketegangan hanya dari hitungan penumpang, ekspresi, dan detail kecil yang salah.

## Nadia

Tokoh utama. Perempuan Indonesia 28 tahun, wajah khas Indonesia, rambut hitam panjang bergelombang, memakai blazer biru navy, kaos putih, dan ransel hitam, persis seperti gambar referensi. Pulang kerja lembur, naik kereta terakhir. Awalnya tenang dan logis, lama-lama panik tapi tetap berusaha berpikir jernih. VO: Dila (Vibi) atau Cewe 3 Revisi, berbisik saat takut.

## Harun, si kondektur

Pria Indonesia 55 tahun, wajah khas Jawa, rambut hitam pendek, memakai seragam kondektur biru tua dan topi petugas. Terlalu tenang, selalu tersenyum tipis, jawabannya selalu pendek dan sama. Tidak pernah terlihat terkejut. VO: pria paruh baya, datar dan sopan.

## Kakek ujung gerbong

Pria Indonesia sekitar 70 tahun, wajah Jawa keriput, rambut putih tipis, memakai jas hitam lusuh. Selalu duduk di kursi paling ujung gerbong, menatap ke arah Nadia. Ekspresinya adalah tanpa ekspresi: tatapan datar, wajah nyaris tidak bergerak. Namanya belum diketahui dan itu disengaja. VO: Cowo 3 Revisi, pelan dan datar.
