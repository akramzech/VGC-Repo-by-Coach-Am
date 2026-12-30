# Isyarat bunyi. Fail dalam audio/muzik/*.mp3 dan audio/sfx/*.mp3 dirujuk dengan nama tanpa .mp3. Semua masa = saat video.
# mu(fail, mula_sumber, tempoh, masa, aras, masuk, keluar, penapis)   skor     aras RMS, biasa -20 (puncak) hingga -32 (bawah suara)
# am(fail, mula_sumber, dari, hingga, aras, masuk, keluar, penapis)   ambien   aras RMS, biasa -28 hingga -46
# fx(fail, masa, aras, mula_sumber, tempoh, masuk, keluar, penapis)   foley    aras PUNCAK, biasa -13 hingga -24, hentaman besar -4 hingga -9
# penapis: lp(900) = jauh / dalam air, pit(1.2) = tinggi, pit(.8) = rendah. Ambil masa babak dengan B['3']['t0'].
# Bunyi label (pop + thud) dipasang sendiri oleh adun.py.
# Tiada fail? Nama ini dijana sendiri: hit braam riser lalu kocak titik jantung ombak dalam angin. Contoh penuh: contoh/jerung/bunyi.py dalam folder skill.
#
# mu('m1_hook',0,5.1,0,-24,.02,.08)
# am('laut',2,B['1']['t0'],B['1']['t1'],-32)
# fx('hit',B['2']['t0'],-7,0,1.8,fo=.6)
