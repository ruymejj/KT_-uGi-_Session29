from abc import ABC, abstractmethod

class BaseVehicle(ABC):
    def __init__(self, license_plate):
        self.__odometer = 0.0
        self.license_plate = license_plate

    @property
    def odometer(self):
        return self.__odometer

    @abstractmethod
    def calculate_efficiency(self):
        pass

    def drive(self, distance):
        if distance > 0:
            self.__odometer += distance
        else:
            raise ValueError("Số km di chuyển phải là số dương.")

    def __lt__(self, other):
        if isinstance(other, BaseVehicle):
            return self.__odometer < other.__odometer
        return NotImplemented

    @staticmethod
    def validate_license_plate(plate):
        if len(plate) == 9 and plate.startswith("29"):
            return True
        return False

class AutonomousFeature:
    def calculate_efficiency(self):
        return 95.0

class ElectricBus(BaseVehicle):
    def calculate_efficiency(self):
        efficiency = 100 - (self.odometer * 0.005)
        return max(50.0, efficiency)

class RoboBus(ElectricBus, AutonomousFeature):
    def calculate_efficiency(self):
        eff_electric = ElectricBus.calculate_efficiency(self)
        eff_autonomous = AutonomousFeature.calculate_efficiency(self)
        return (eff_electric + eff_autonomous) / 2

def main():
    current_vehicle = None
    
    while True:
        print("===== SMART TRANSIT MENU =====")
        print("1. Khởi tạo & Đăng ký xe lai RoboBus mới")
        print("2. Giả lập vận hành & Kiểm tra hiệu suất")
        
        choice = input("Chọn chức năng (1-2): ")
        
        if choice == '1':
            plate = input("Nhập biển số xe (9 ký tự, bắt đầu bằng 29): ")
            if BaseVehicle.validate_license_plate(plate):
                current_vehicle = RoboBus(plate)
                print("[Thành công]: Khởi tạo phương tiện RoboBus thành công!")
                print(f"[MRO Architecture]: {' -> '.join([cls.__name__ for cls in RoboBus.mro()])}")
            else:
                print("Lỗi: Biển số không hợp lệ. Vui lòng thử lại.")
                
        elif choice == '2':
            if current_vehicle is None:
                print("Lỗi: Chưa có xe. Vui lòng chọn chức năng 1 để khởi tạo.")
            else:
                try:
                    distance = float(input("Nhập số km di chuyển mới phát sinh: "))
                    current_vehicle.drive(distance)
                    efficiency = current_vehicle.calculate_efficiency()
                    
                    print("[Thành công]: Cập nhật lộ trình xe chạy thành công!")
                    print(f"Tổng quãng đường tích lũy (Odometer): {current_vehicle.odometer} km")
                    print(f"Hiệu suất tiêu thụ năng lượng tích hợp: {efficiency}%")
                except ValueError:
                    print("Lỗi: Dữ liệu nhập không hợp lệ. Vui lòng nhập số dương.")
        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()