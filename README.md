# İki Kaplumbağa Launch Dosyası

## Derleme
```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

## Çalıştırma Komutu
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.5 hiz2:=3.0
```

## Düğüm Grafiği Komutu
```bash
rqt_graph
```

## Ekran Görüntüleri

### Simülasyon Çıktısı
![İki Kaplumbağa Simülasyonu](ikilikaplumbaga.png)

### Terminal Çıktısı
![Terminal Çıktısı](ikilikaplumbagakod.png)

### Düğüm Grafiği (rqt_graph)
![Düğüm Grafiği](kaplumbagaikirqt.png)
