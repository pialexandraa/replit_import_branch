import shutil
import psutil


def check_disk_usage(disk):
  disk_usage = shutil.disk_usage(disk)
  disk_total = disk_usage.total
  free_space = disk_usage.free / disk_usage.total * 100
  print("Total disk space: {}. \nTotal free space: {}".format(
      disk_total, free_space),
        end="")
  return free_space > 20


def check_cpu_usage():
  usage = psutil.cpu_percent(1)
  return usage < 75


if not check_disk_usage("/") or not check_cpu_usage():
  print("Error! Requires immediate attention")
else:
  print(" Normal parameters")
