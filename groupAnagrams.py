input=["eat","tea","tan","ate","nat","bat"]
def solve():
    line = input().strip()
    strs = ast.literal_eval(line)
    used = [False] * len(strs)
    result = []
    for i in range(len(strs)):
        if used[i]:
            continue
        group = [strs[i]]
        used[i] = True
        for j in range(i + 1, len(strs)):
            if not used[j] and sorted(strs[i]) == sorted(strs[j]):
                group.append(strs[j])
                used[j] = True
        result.append(group)
    print(result)   