import pandas as pd

jadval={
    "Ism":[ "Mahliyo", "Gulhayo", "Nigora", "Mohinur", "Shaxnoza" ],
    "Familiya":[ "Abdurahmonova","Muhammadova", "Oktamova", "Abdumannonova", "Tolibova"  ],
    "Yoshi":[ 19, 19, 19, 18, 19 ],
    "Manzili":[ "Rishton tumani", "Rishton tumani", "Rishton tumani","Qoqon", "Qoqon" ],
  }
baza=pd.DataFrame(jadval)
print(baza)

filtr=baza[baza["Manzili"]=="Rishton tumani"]
print(filtr)

filtr=baza[baza["Yoshi"]>18]
print(filtr)