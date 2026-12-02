# Kaplumbağayla Yıldız Çizme — ROS 2 Humble / Kilted

Bu paket Turtlesim üzerinde kaplumbağayı (3.0, 3.0) noktasına götürür,
yönünü 0 dereceye ayarlar, `/clear` servisi ile ekranı temizler ve
beş kez ileri hareket ile 144 derece sola dönüş yaparak yıldız çizer.
Varsayılan kenar uzunluğu 4.0 birimdir.

## Bağımlılıklar

- ROS 2 Humble / Kilted
- rclpy
- geometry_msgs
- turtlesim
- std_srvs

## Kurulum ve derleme

Paketi `~/yildiz_ws/src/yildiz_py` dizinine yerleştirin.

```bash
source /opt/ros/kilted/setup.bash
cd ~/yildiz_ws
colcon build --packages-select yildiz_py
source install/setup.bash
```

## Çalıştırma

Terminal 1:

```bash
source /opt/ros/kilted/setup.bash
ros2 run turtlesim turtlesim_node
```

Terminal 2:

```bash
source /opt/ros/kilted/setup.bash
source ~/yildiz_ws/install/setup.bash
ros2 run yildiz_py yildiz
```

Kenar parametresi değiştirilerek çalıştırma (örnek: 3.0 birim):

```bash
ros2 run yildiz_py yildiz --ros-args -p kenar:=3.0
```

Kenar uzunluğu pozitif olmalı ve yıldız Turtlesim ekranına sığmalıdır.

## Kullanılan ROS arayüzleri

| Arayüz | Tür | Görev |
|---|---|---|
| `/turtle1/cmd_vel` | geometry_msgs/msg/Twist | Hız komutu yayınlama |
| `/turtle1/pose` | turtlesim_msgs/msg/Pose (Kilted) | Konum ve yön bilgisini alma |
| `/clear` | std_srvs/srv/Empty | Çizime başlamadan önce ekranı temizleme |

## Ekran görüntüsü

<!-- Turtlesim üzerinde gerçek çalıştırma sonucunda ekran görüntüsünü
     paket köküne yildiz.png adıyla ekleyip aşağıdaki satırı açın. -->
![Turtlesim yıldız çizimi](yildiz.png)

Kilted icin turtlesim_msgs gereklidir. Humble kullaniminda source komutlarinda kilted yerine humble yaziniz.
