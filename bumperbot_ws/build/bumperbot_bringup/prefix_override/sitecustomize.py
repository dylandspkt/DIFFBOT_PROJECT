import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/devcon/slamtec_c1_techdiffbot/bumperbot_ws/install/bumperbot_bringup'
