"""
input文、float関数、if文などの復習
身長(cm)入力してくださいと表示して待機
体重(kg)入力してくださいと表示して待機
ともに小数を許容します
BMIの計算は体重（kg）÷ 身長（m）の二乗です
BMIを計算して小数第二位まで表示してください。BMIの結果に合わせて
判定を表示してください
BMIの判定
18.5未満	低体重
18.5～25未満	普通体重
25～	太り気味
"""
sin = float(input("身長(cm)を入力してください"))
tai = float(input("体重(kg)を入力してください"))
BMI = round(tai / (sin / 100)**2,2)
print(BMI)
if BMI < 18.5:
    print("低体重")
elif 18.5 <= BMI < 25:
    print("普通体重")
else:
    print("太り気味")
