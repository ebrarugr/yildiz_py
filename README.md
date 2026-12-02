
# Kaplumbağayla Yıldız Çizme – ROS 2

## Projenin Amacı

Bu projede ROS 2 ve Python kullanılarak Turtlesim
ortamında beş köşeli yıldız çizilmesi amaçlanmıştır.

## Projenin Özellikleri

- Kaplumbağa go_to_goal fonksiyonu ile (3.0, 3.0)
  noktasına götürülür.
- Başlangıç yönü 0 dereceye ayarlanır.
- /clear servisi ile ekran temizlenir.
- Kaplumbağa 5 kez 4 birim ileri hareket eder
  ve 144 derece sola döner.
- Kenar uzunluğu parametre olarak değiştirilebilir.
- Çizim tamamlandığında kaplumbağa durdurulur.

## Kullanılan Teknolojiler

- Python 3
- ROS 2
- Turtlesim
- rclpy
- geometry_msgs
- std_srvs
- turtlesim_msgs (ROS 2 Kilted için)

Proje ROS 2 Kilted ortamında çalıştırılmıştır.
Kodda ROS 2 Humble için de Pose mesajı uyumluluğu
bulunmaktadır.

## Paket Yapısı

```
yildiz_py/
├── resource/
│   └── yildiz_py
├── yildiz_py/
│   ├── __init__.py
│   └── yildiz.py
├── .gitignore
├── package.xml
├── setup.py
├── setup.cfg
├── README.md
└── yildiz.png
```

## Kurulum ve Derleme

Paket, çalışma alanının src klasörüne yerleştirilir.

```bash
mkdir -p ~/yildiz_ws/src
```

Paket yerleştirildikten sonra aşağıdaki komutlar
çalıştırılır:

```bash
source /opt/ros/kilted/setup.bash
cd ~/yildiz_ws
colcon build --packages-select yildiz_py
source install/setup.bash
```

ROS 2 Humble kullanılıyorsa komutlarda kilted
yerine humble yazılmalıdır.

## Projenin Çalıştırılması

### Terminal 1 – Turtlesim

```bash
source /opt/ros/kilted/setup.bash
ros2 run turtlesim turtlesim_node
```

### Terminal 2 – Yıldız Çizimi

```bash
source /opt/ros/kilted/setup.bash
source ~/yildiz_ws/install/setup.bash
ros2 run yildiz_py yildiz
```

## Kenar Parametresi

Yıldızın varsayılan kenar uzunluğu 4.0 birimdir.

Kenar uzunluğunu değiştirmek için aşağıdaki
komut kullanılabilir:

```bash
ros2 run yildiz_py yildiz --ros-args -p kenar:=3.0
```

Kenar uzunluğu pozitif olmalı ve çizilecek yıldız
Turtlesim ekranına sığmalıdır.

## Kullanılan Topic ve Servisler

| Topic / Servis | Görevi |
|---|---|
| /turtle1/cmd_vel | Hız komutlarının gönderilmesi |
| /turtle1/pose | Konum ve yön bilgilerinin alınması |
| /clear | Ekranın temizlenmesi |

## Kullanılan Fonksiyonlar

| Fonksiyon | Görevi |
|---|---|
| pose_callback() | Konum bilgilerini alır. |
| pose_bekle() | Konum bilgisinin gelmesini bekler. |
| hiz_gonder() | Hareket komutlarını gönderir. |
| dur() | Kaplumbağayı durdurur. |
| aci_farki() | Açı farkını hesaplar. |
| go_to_goal() | Belirtilen koordinata gider. |
| ileri_git() | Belirtilen mesafe kadar ilerler. |
| hedefe_don() | Hedef açıya döner. |
| ekrani_temizle() | /clear servisini çağırır. |
| yildiz_ciz() | Yıldız çizimini gerçekleştirir. |

## Bonus Görev

Kaplumbağa başlangıç noktasına ulaştıktan ve yönü
ayarlandıktan sonra /clear servisi çağrılır.
Böylece başlangıç hareketinden kalan çizgiler
temizlenir ve ekranda yalnızca yıldız görünür.

## Ekran Görüntüsü

![Turtlesim Yıldız Çizimi](yildiz.png)

## Sorun Giderme

Derleme başarılı olmasına rağmen ROS 2 paketi
bulamazsa geçici çözüm olarak aşağıdaki komut
kullanılabilir:

```bash
export AMENT_PREFIX_PATH="$HOME/yildiz_ws/install/yildiz_py:$AMENT_PREFIX_PATH"
```

Ardından paket tekrar çalıştırılır:

```bash
ros2 run yildiz_py yildiz
```

## Öğrenci Bilgileri

- Ad Soyad: Ebrar Uğur
- Öğrenci Numarası: 241229009
- Bölüm: Yazılım Mühendisliği
- Ders: Robotik
