# vehicle_routing_optimization

-~~Giant tour~~
-paliwo
-~~podwójne podziały (na części osobników)~~
-funkcja celu na koszcie
-losowe lokacje z przedziałów, pojazdy na stałe

Podejście do paliwa:
Jeżeli odległość do najbliższej stacji po następnej dostawie jest większa niż odległość do jeszcze kolejnej dostawy to kieruj się na stację

1. możemy wylosować randomowo od 2 do 15 klientow + przypisuja sie im losowe wartosci
2. sa dwa rodzaje pojazdow: depot dla wszystkich jest ten sam, roznia sie pojemnoscia, iloscia paliwa, srednim spalaniem. W klasie pojazdu jest tez funkcja spalania dla klientow
3. w genetic_alogritm jest tez dodana funckja kosztu paliwa: 
- policzone zużycie na kilometr w zaleznosci od sredniego spalania i zaladowania
- anstepnie w zaleznosci od przejechanych klimoetrow i zmiennej powyzej liczone jest zuzyte paliwo + na koncu wykres koncowy wynik paliwa