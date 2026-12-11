
#次元決定
gen=int(input("n時制法行列？"))
#単位行列
kari=[[0.0]*gen for i in range(gen)]
for i in range(gen):
    kari[i][i]=1.0

kari2=[]

#求めるもとの行列
while True:
    line = input()
    if line == "":
        break
    row = list(map(float, line.split()))
    if(len(row)!=gen):
        print("行の要素数が"+str(gen)+"ではありません。")
        exit()
    kari2.append(row)

#拡大係数行列
matrix=[kari2_row+kari_row for kari2_row, kari_row in zip(kari2, kari)]
print(matrix)

#pivot行の決定
def find_pivotrow(matrix ,i):
    pivotrow=i
    maxval=abs(matrix[i][i])
    for r in range(i ,len(matrix)):
        if(maxval**2<matrix[r][i]**2):
            maxval=matrix[r][i]
            pivotrow=r
    return pivotrow
#pivot行を入れ替える
def swap_row(matrix , i , pivotrow):
    matrix[i],matrix[pivotrow]=matrix[pivotrow],matrix[i]
    return matrix
    


#1列目から順に掃き出し法を行う
for i in range(gen):
    pivotrow=find_pivotrow(matrix ,i)
    matrix=swap_row(matrix , i , pivotrow)
    if(matrix[i][i]==0):
            print("逆行列は存在しません。")
            exit()
    if(abs(matrix[i][i])<1e-10):
            print("逆行列は存在しません。")
            exit()
    matrix[i]=[x/matrix[i][i] for x in matrix[i]]
    for j in range(gen):
        if(i!=j):
            matrix[j]=[matrix[j][k]-matrix[i][k]*matrix[j][i] for k in range(len(matrix[j]))]
        if(i==j):
            continue
#逆行列を表示
print("逆行列:")
for i in range(gen):
    print(" ".join(map(str, matrix[i][gen:])))
print("")

kari3=[[0.0]*gen for i in range(gen)]

conf=[[0.0]*gen for i in range(gen)]
for i in range (gen):
     for j in range(gen):
          kari3[i][j]=matrix[i][j+gen]

for i in range(gen):
     for j in range(gen):
          conf[i][j]=+kari3[i][j]*kari2[j][i]
print("確認:")
for i in range(gen):
    print(" ".join(map(str, conf[i])))







