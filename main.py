import logging


logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)


def show_devices(devices_list):
    """
    Input:
        devices_list (list)

    Output:
        None
    """
    logger.debug(
        f"Showing {len(devices_list)} devices"
    )

    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print(
        f"{'MÃ THIẾT BỊ':<15}"
        f"{'VỊ TRÍ PHÂN XƯỞNG':<30}"
        f"{'CHỈ SỐ CŨ':>15}"
        f"{'CHỈ SỐ MỚI':>15}"
        f"{'TRẠNG THÁI':>15}"
    )

    print("-" * 90)

    for device in devices_list:
        print(
            f"{device['id']:<15}"
            f"{device['location']:<30}"
            f"{device['old_index']:>15}"
            f"{device['new_index']:>15}"
            f"{device['status']:>15}"
        )

    logger.info(
        "[Thành công]: Hiển thị danh sách thiết bị"
    )


devices_list = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 1000,
        "new_index": 7000,
        "status": "Normal"
    },
    {
        "id": "M02",
        "location": "Mechanical Shop B",
        "old_index": 2000,
        "new_index": 9000,
        "status": "Overload"
    },
    {
        "id": "M03",
        "location": "Assembly Line C",
        "old_index": 1500,
        "new_index": 4500,
        "status": "Normal"
    }
]


show_devices(devices_list)