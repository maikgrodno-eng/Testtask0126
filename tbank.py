user_str = input().strip()
lenght_str = len(user_str)
tbank_str = "tbank"
study_str = "study"
value_tbank = []
value_study = []

for i in range(lenght_str-4):
    cnt_t = sum(1 for k in range(5) if user_str[i+k] !=tbank_str[k])
    cnt_s = sum(1 for k in range(5) if user_str[i+k] !=study_str[k])
    value_tbank.append(cnt_t)
    value_study.append(cnt_s)

m = lenght_str -4
min_tbank = [float('inf')] * (m+1)
min_stady = [float('inf')] * (m+1)

for i in range(m-1, -1, -1):
    min_tbank[i]= min(value_tbank[i], min_tbank[i+1])
    min_stady[i]= min(value_study[i], min_stady[i+1])

ans = float('inf')

for i in range(m):
    if i+5 < m:
        ans = min(ans,value_tbank[i]+min_stady[i+5])
    if i+5 < m:
        ans = min(ans, value_study[i]+min_tbank[i+5])

print(ans)