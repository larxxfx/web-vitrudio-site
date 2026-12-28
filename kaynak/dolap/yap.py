"""Dolabın ağacı: her dokuda yan yana dört ayrı tahta (187,5 mm). Kendi hesabımız, dış görsel yok."""
import ahsap as A
A.TUR["dolap"]=dict(koyu="#23120B",orta="#4C2918",acik="#76482D",halka=.34,gozenek=.50,yogun=1.0,isin=0)
A.TUR["ic"]=dict(koyu="#6E4E32",orta="#93704A",acik="#B08E64",halka=.30,gozenek=.40,yogun=1.0,isin=0)
A.ahsap("cev1","dolap",31,tahta=187.5,derz=False); A.ahsap("cev2","dolap",47,tahta=187.5,derz=False); A.ahsap("ic","ic",5,W=4096,H=3072,tahta=187.5,derz=False)
# uzun parçalar (friz, korniş, taban, yan dikmeler) için 1,6 m x .4 m, iki tahta
A.ahsap("uzun","dolap",12,W=8192,H=2048,mm=1600.,tahta=200.,derz=False)
