# Anatomi & Audit Modul Metasploit (§4)

Mengapa "code review" dalam konteks Metasploit? Karena praktik **defender** yang
sehat adalah **membaca sumber modul sebelum menjalankannya** — memahami apa yang
akan dilakukan sebuah exploit terhadap target, memverifikasi klaimnya, dan
mencegah efek samping (DoS, kerusakan) yang tak diinginkan. Bagian ini juga
menjadi dasar menulis modul sendiri (lihat *Development* di docs resmi).

## Membaca sumber sebuah modul

```
msf6 > use exploit/windows/smb/ms17_010_eternalblue
msf6 exploit(...) > edit            # buka sumber Ruby modul di editor
msf6 exploit(...) > info            # metadata ringkas
```

Sumber modul ada di `modules/` pada instalasi (mis.
`/usr/share/metasploit-framework/modules/exploits/...`).

## Anatomi modul Ruby

Struktur umum sebuah modul exploit:

```ruby
class MetasploitModule < Msf::Exploit::Remote
  Rank = ExcellentRanking            # ranking keandalan/keamanan

  def initialize(info = {})
    super(update_info(info,
      'Name'        => 'Deskripsi singkat',
      'Description' => %q{ Penjelasan apa yang dieksploitasi },
      'Author'      => [ 'nama' ],
      'References'  => [ ['CVE', '2017-0144'], ['URL', '...'] ],
      'Platform'    => 'win',
      'Targets'     => [ [ 'Target A', { ... } ] ],
      'DisclosureDate' => '...',
      'DefaultTarget'  => 0))
    register_options([ Opt::RPORT(445) ])
  end

  def check                          # verifikasi rentan TANPA eksploitasi
    # kembalikan CheckCode::Vulnerable / Safe / Unknown
  end

  def exploit                        # alur eksploitasi sebenarnya
    # ... kirim pemicu, kirim payload ...
  end
end
```

Yang **diperiksa saat audit** sebelum menjalankan:

- **Rank** — `ManualRanking`/`LowRanking` berisiko tidak andal / berpotensi DoS.
- **`check` method** — apakah modul bisa memverifikasi tanpa merusak? Jalankan
  `check` dulu.
- **Targets** — pastikan memilih target OS/versi yang tepat; salah target pada
  exploit memory-corruption (mis. BlueKeep) dapat membuat *crash*/BSOD.
- **Efek samping** — apakah modul menulis berkas, mengubah konfigurasi, memulai
  layanan? Catat untuk *clean-up* dan laporan.
- **Payload & koneksi** — arah koneksi (reverse/bind), port, dampak firewall.
- **References** — cocokkan ke CVE/advisory resmi.

## Mengecek keaslian & sumber modul

- Modul resmi berasal dari repo `rapid7/metasploit-framework`.
- **Modul pihak ketiga / PoC dari internet**: perlakukan sebagai kode tak
  tepercaya. Baca seluruh sumbernya, jalankan hanya di lab terisolasi, jangan
  pernah menjalankan modul yang tidak Anda pahami pada target berizin produksi.
- Simpan modul privat di `~/.msf4/modules/` dengan struktur folder yang sama;
  muat ulang dengan `reload_all`.

## Dasar pengembangan modul (docs resmi — bagian Development)

- Jenis yang umum dibuat: **scanner**, **auxiliary**, **post**, **exploit**,
  dengan *mixin* seperti `Msf::Exploit::Remote::Tcp`, `::Http::Client`,
  `::Smb::Client`.
- **External modules** dapat ditulis dalam **Python** atau **Go**.
- Pustaka pendukung: HTTP, SMB, TCP, Railgun (panggil API Windows dari
  Meterpreter), PowerShell, obfuscation, C compiling, deserialization.
- Kualitas: `msftidy`, Rubocop, dokumentasi modul, pengujian payload.
- Kontribusi: siapkan *dev environment*, buat PR pertama via GitHub
  `rapid7/metasploit-framework`.

## Verifikasi non-destruktif: `check` sebelum `run`

Kebiasaan emas: untuk modul yang mendukungnya, jalankan `check` untuk memastikan
target memang rentan **sebelum** melancarkan eksploitasi. Ini mengurangi risiko
dampak tak terduga dan menghasilkan temuan yang lebih akurat untuk laporan.
