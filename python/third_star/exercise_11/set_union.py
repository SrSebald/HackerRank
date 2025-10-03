eng_sub = int(input())
eng_sub_addresses = set(map(int, input().split()))  
french_sub = int(input())
french_sub_addresses = set(map(int, input().split()))  

result = (eng_sub_addresses.union (french_sub_addresses))

print(len(result))