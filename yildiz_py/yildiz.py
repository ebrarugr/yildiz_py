import math
import time

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
try:
    from turtlesim_msgs.msg import Pose
except ImportError:
    from turtlesim.msg import Pose
from std_srvs.srv import Empty


class YildizNode(Node):
    def __init__(self):
        super().__init__('yildiz_node')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.subscription = self.create_subscription(
            Pose, '/turtle1/pose', self.pose_callback, 10)
        self.clear_client = self.create_client(Empty, '/clear')
        self.pose = None
        self.declare_parameter('kenar', 4.0)
        self.kenar = self.get_parameter('kenar').value

    def pose_callback(self, msg):
        self.pose = msg

    def hiz_gonder(self, lineer=0.0, acisal=0.0):
        mesaj = Twist()
        mesaj.linear.x = float(lineer)
        mesaj.angular.z = float(acisal)
        self.publisher.publish(mesaj)

    def dur(self):
        self.hiz_gonder()

    def aci_farki(self, hedef):
        fark = hedef - self.pose.theta
        return math.atan2(math.sin(fark), math.cos(fark))

    def pose_bekle(self):
        self.get_logger().info('Turtlesim konumu bekleniyor...')
        while rclpy.ok() and self.pose is None:
            rclpy.spin_once(self, timeout_sec=0.1)

    def hedefe_don(self, hedef_aci):
        baslangic = time.monotonic()
        while rclpy.ok():
            fark = self.aci_farki(hedef_aci)
            if abs(fark) < 0.005:
                break
            if time.monotonic() - baslangic > 30:
                raise RuntimeError('Donus zaman asimina ugradi.')
            hiz = max(-1.8, min(1.8, 4.0 * fark))
            self.hiz_gonder(acisal=hiz)
            rclpy.spin_once(self, timeout_sec=0.1)
        self.dur()

    def go_to_goal(self, x, y):
        baslangic = time.monotonic()
        while rclpy.ok():
            dx = x - self.pose.x
            dy = y - self.pose.y
            mesafe = math.hypot(dx, dy)
            if mesafe < 0.02:
                break
            if time.monotonic() - baslangic > 30:
                raise RuntimeError('Hedefe ulasilamadi.')
            hedef_aci = math.atan2(dy, dx)
            fark = self.aci_farki(hedef_aci)
            # Once hedefe yonel, sonra konum hatasina gore ilerle.
            lineer = min(1.5, 2.0 * mesafe) if abs(fark) < 0.1 else 0.0
            acisal = max(-2.0, min(2.0, 4.0 * fark))
            self.hiz_gonder(lineer, acisal)
            rclpy.spin_once(self, timeout_sec=0.1)
        self.dur()

    def ileri_git(self, mesafe):
        ilk_x = self.pose.x
        ilk_y = self.pose.y
        baslangic = time.monotonic()
        while rclpy.ok():
            gidilen = math.hypot(self.pose.x - ilk_x, self.pose.y - ilk_y)
            kalan = mesafe - gidilen
            if kalan < 0.01:
                break
            if time.monotonic() - baslangic > 30:
                raise RuntimeError('Kenar tamamlanamadi. Kenar uzunlugunu kontrol edin.')
            self.hiz_gonder(lineer=min(1.5, 3.0 * kalan))
            rclpy.spin_once(self, timeout_sec=0.1)
        self.dur()

    def ekrani_temizle(self):
        self.dur()
        if not self.clear_client.wait_for_service(timeout_sec=5.0):
            raise RuntimeError('/clear servisi bulunamadi.')
        future = self.clear_client.call_async(Empty.Request())
        rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
        if not future.done() or future.result() is None:
            raise RuntimeError('/clear servisi tamamlanamadi.')
        self.get_logger().info('Ekran temizlendi.')

    def yildiz_ciz(self):
        if not math.isfinite(self.kenar) or self.kenar <= 0:
            raise ValueError('kenar pozitif ve sonlu olmalidir.')
        self.pose_bekle()
        if not rclpy.ok():
            return
        self.go_to_goal(3.0, 3.0)
        self.hedefe_don(0.0)
        self.ekrani_temizle()
        self.get_logger().info(f'Yildiz ciziliyor. Kenar: {self.kenar}')

        for i in range(5):
            if not rclpy.ok():
                return
            self.ileri_git(self.kenar)
            # Baslangic yonu 0 derece: her adimda 144 derece sola don.
            # Mutlak hedef aci kullanarak donus hatalarinin birikmesini azalt.
            self.hedefe_don(math.radians((i + 1) * 144))
            self.get_logger().info(f'{i + 1}. kenar tamamlandi.')

        self.dur()
        self.get_logger().info('Yildiz tamamlandi!')


def main(args=None):
    rclpy.init(args=args)
    node = YildizNode()
    try:
        node.yildiz_ciz()
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.dur()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
