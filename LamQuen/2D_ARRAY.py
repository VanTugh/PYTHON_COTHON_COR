matrix = [[1,2,3],
          [2,3,4],
          [2,9,5]]
print(matrix)

for row in range(len(matrix)):
    for col in range(len(matrix)):
        print(matrix[row][col])
list_converted= [matrix[row][col] 
                 for row in range(len(matrix)) 
                 for col in range(len(matrix))]
print(list_converted)
# combine columb in zip 
print([x for x in zip(*matrix)])
