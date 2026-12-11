"""
関数の練習
価格を計算する関数 calc_price を定義してください。
この関数は税抜価格を引数として受け取り、
以下の条件で計算した金額を戻り値として返します。
消費税率は10％とする。
税込価格に送料550円を加算する。
ただし、税抜価格が10,000円以上の場合は送料無料とする。
消費税の1円未満の端数は切り捨てる。
下記のリストを1日の注文ごとの税抜価格とし、
消費税と送料を含めた1日の売上総額を計算してください。
"""
def calc_price(p):
    #税込み計算
    tax_p = int(p * 1.1)    
    #送料を足すか判定
    if p < 10000:
        tax_p += 550
    return tax_p

li = [2500,6800,12400,17900,2800,25600]

total = 0
for val in li:
    #print(calc_price(val))ok
    total += calc_price(val)

print(total)



"""
li2 = []
for val in li:
    kin = val * 1.1
    if val < 10000:
        kin += 550
    kin = int(kin)
    li3.append(kin)
print(f"売上総額は{sum(li3)}円です")
"""