"""find indices of 2 elements of a lits that add up to a target number"""

num = [1, 2, 3, 5, 10]
target = 7

# --------solution 1-Brute force-------------
result = []

for i, n1 in enumerate(num):
    for j, n2 in enumerate(num[i + 1 :], start=i + 1):
        if (num[i] + num[j]) == target:
            result.append([i, j])

print((result))
d1 = {}
result1 = []
# --------solution 2 optimal--------------

nums=[1,2,3,5,10]
seen={}
matches=[]
target=7

for index,curr_num in enumerate(nums):
  compliment=target-curr_num
  if compliment in seen:
    matches.append([seen[compliment],index])
    break;
  else:
    seen[curr_num]=index
  
print(matches[0])
print(seen)
print(matches)

Output:
matches[0] : [1, 3]
seen: {1: 0, 2: 1, 3: 2}
matches: [[1, 3]]
