moves = ["E:q;R:recipe;X:recipe|E:recipe,ingredient;R:product;W:recipe,ingredient;X:msg","E:menu;R:recipe,menu;W:menu;X:msg","E:q;R:menu,ingredient;X:need,msg","E:stock;R:product,stock;W:stock;X:msg","E:q;R:menu,ingredient,stock,package;W:list;X:list,msg","E:menu;R:menu,ingredient;W:menu;X:need,msg","E:recipe,ingredient;R:recipe,product;W:recipe,ingredient;X:msg","E:menu;R:menu,ingredient;W:menu;X:need,msg|E:menu;R:menu,recipe,ingredient;W:menu;X:need,msg","E:list;R:list,product;W:list;X:msg","E:stock;R:stock,menu,ingredient;W:stock;X:need,msg","E:q;R:list,product;X:list,category,msg","E:list;R:list;W:list;X:msg","E:package;R:package,menu,ingredient,stock;W:package,list;X:list,msg","E:q;R:menu;X:menu,msg|E:menu;R:menu;W:menu;X:msg"]
transactions = [3,3,2,3,2,3,3,4,3,3,2,2,3,4]
estimates = [[10,12,14,12],[8,10,12,10],[10,12,14,12],[6,8,10,8],[14,16,18,16],[6,8,10,8],[8,10,12,10],[7,9,11,9],[5,7,9,7],[6,8,10,8],[5,7,9,7],[3,5,7,5],[8,10,12,10],[7,9,11,9]]
cfp = sum(len(m.split(':')[1].split(',')) for s in moves for p in s.split('|') for m in p.split(';'))
uucw = sum(5 if n<=3 else 10 if n<=7 else 15 for n in transactions)
tf = sum(a*b for a,b in zip([2,1,1,1,1,0.5,0.5,2,1,1,1,1,1],[0,3,4,3,3,3,5,2,4,1,2,0,2]))
ef = sum(a*b for a,b in zip([1.5,0.5,1,0.5,1,2,-1,-1],[3,2,3,3,4,3,4,2]))
ucp = (uucw+3)*(.6+.01*tf)*(1.4-.03*ef)
effort = (sum(sum(row)/len(row) for row in estimates)+64)*1.25
print('CFP:', cfp, 'UCP:', round(ucp,4), 'Expert hours:', effort)
print('UCP hours:', round(ucp*10,1), round(ucp*20,1))
