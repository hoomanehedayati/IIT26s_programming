
########################################################
# Task A10_T4
# Developer Seyedalireza hedayati
# Date 2026-12-05
########################################################
import sys

def oppmerge_sort(arr):
  if len(arr) > 1:
    mid = len(arr) // 2
    L = arr[:mid]
    R = arr[mid:]
    oppmerge_sort(L)
    oppmerge_sort(R)
    i = j = k = 0
    while i < len(L) and j < len(R):
      if L[i] > R[j]:
        arr[k] = L[i]
        i += 1
      else:
        arr[k] = R[j]
        j += 1
      k += 1
    while i < len(L):
      arr[k] = L[i]
      i += 1
      k += 1
    while j < len(R):
      arr[k] = R[j]
      j += 1
      k += 1
  return arr

def merge_sort(arr):
  if len(arr) > 1:
    mid = len(arr) // 2
    L = arr[:mid]
    R = arr[mid:]
    merge_sort(L)
    merge_sort(R)
    i = j = k = 0
    while i < len(L) and j < len(R):
      if L[i] < R[j]:
        arr[k] = L[i]
        i += 1
      else:
        arr[k] = R[j]
        j += 1
      k += 1
    while i < len(L):
      arr[k] = L[i]
      i += 1
      k += 1
    while j < len(R):
      arr[k] = R[j]
      j += 1
      k += 1
  return arr

def main():
  print("Program starting.")
  if len(sys.argv)>1:
    file=sys.argv[1]
  else:
    file=input("Insert filename:")

  filehandler=open(file)
  values=[]

  for line in filehandler:
    line=line.strip()
    if line != "":
      values.append(int(line))

  filehandler.close()

  print(f"Raw '{file}'->{values}")
  print(f"Ascending '{file}'->{merge_sort(values.copy())}")
  print(f"Descending '{file}'->{oppmerge_sort(values.copy())}")

main()
