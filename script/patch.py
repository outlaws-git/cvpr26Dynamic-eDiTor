with open('../src/4DGaussians/utils_ours/camtime_grid_utils.py', 'r') as f:
    content = f.read()
import re
content = re.sub(
    r"cam_ids_sorted = sorted\(cam_to_list.keys\(\)\)",
    "cam_ids_sorted = sorted([k for k, v in cam_to_list.items() if len(v) >= 2])",
    content
)
with open('../src/4DGaussians/utils_ours/camtime_grid_utils.py', 'w') as f:
    f.write(content)
