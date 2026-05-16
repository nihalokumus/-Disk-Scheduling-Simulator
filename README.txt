# Disk Scheduling Simülatörü

Bu proje, Python dosya okuma/yazma işlemleri ve `os` modülü kullanılarak
hazırlanmış bir disk scheduling simülatörüdür. Program, farklı disk planlama
algoritmalarını çalıştırır ve her algoritma için toplam disk kafa hareketini
hesaplayarak sonuçları karşılaştırır.

## Kullanılan Algoritmalar

- FCFS: İstekleri geliş sırasına göre işler.
- SSTF: Mevcut kafa konumuna en yakın isteği seçer.
- SCAN: Bir yönde disk sonuna kadar ilerler, sonra ters yöne döner.
- C-SCAN: Tek yönde ilerler, sona ulaşınca başa sarar ve devam eder.

## Girdi Dosyası

Girdi değerleri `input/requests.txt` dosyasından okunur:

```text
start=50
direction=right
disk_size=200
requests=82,170,43,140,24,16,190
```

Bu değerlerin anlamı:

- `start`: Disk kafasının başlangıç konumu.
- `direction`: SCAN ve C-SCAN algoritmaları için başlangıç yönü. `left` veya `right` olabilir.
- `disk_size`: Diskteki toplam track/silindir sayısı.
- `requests`: Disk kafasının işleyeceği istek listesi.

## Çalıştırma

```bash
python3 main.py
```

Program çalıştığında sonuçları terminalde gösterir ve aynı zamanda
`output/results.txt` dosyasına yazar.

## Çıktı

Program her algoritma için şu bilgileri üretir:

- Disk kafasının izlediği yol
- Toplam kafa hareketi
- Algoritmaların karşılaştırması

## Hata Yönetimi

Program aşağıdaki hata durumlarını `try/except` blokları ve giriş kontrolleriyle
yönetir:

- Girdi dosyasının bulunamaması
- Girdi dosyasının yanlış formatta olması
- Sayı beklenen yerde harf veya geçersiz değer kullanılması
- Boş istek listesi
- Başlangıç konumunun disk sınırları dışında olması
- İsteklerden birinin disk sınırları dışında olması

## İşletim Sistemi Kavramları

Kod içinde yorum satırlarıyla `process`, `file system` ve `scheduling`
kavramları açıklanmıştır. Bu kavramlar, disk isteklerinin işletim sistemi
tarafından nasıl yönetildiğini anlamak için önemlidir.

