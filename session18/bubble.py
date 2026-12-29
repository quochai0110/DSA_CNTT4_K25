movies = [
    ["nhà bà nữ", "08:50",150000],
    ["cha già cha nghèo", "11:30",180000],
    ["bố già", "10:30", 160000],
]
n = len(movies)
for i in range(n-1):
    for j in range(n-1-i):
        if movies[j][2] > movies[j+1][2]:
            temp = movies[j]
            movies[j] = movies[j+1]
            movies[j+1] = temp
            
print(movies)