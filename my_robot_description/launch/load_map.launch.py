import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # 1. 取得地圖檔案的絕對路徑
    pkg_share = get_package_share_directory('my_robot_description')
    map_file = os.path.join(pkg_share, 'maps', 'my_room.yaml')

    # 2. 建立地圖伺服器 (Map Server) - 負責讀取圖片並準備發佈
    map_server_node = Node(
        package='nav2_map_server',
        executable='map_server',
        name='map_server',
        output='screen',
        parameters=[{
            'yaml_filename': map_file,
            'use_sim_time': True  # 因為我們等一下還是要配合 Gazebo 測試
        }]
    )

    # 3. 建立生命週期管理員 (Lifecycle Manager) - 負責把休眠的地圖伺服器喚醒
    lifecycle_manager_node = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_mapper',
        output='screen',
        parameters=[{
            'use_sim_time': True,
            'autostart': True,                 # 自動啟動喚醒流程
            'node_names': ['map_server']       # 告訴經理：去叫醒 'map_server' 這個員工！
        }]
    )

    # 指揮官回報：請同時派這兩個節點上工！
    return LaunchDescription([
        map_server_node,
        lifecycle_manager_node
    ])