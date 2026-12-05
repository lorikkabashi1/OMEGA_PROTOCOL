# Shpjegimi i rezultateve – me fjalë të thjeshta

## Dijkstra kundrejt A*

**Çfarë po testojmë?** Sa punë duhet të bëjnë dy algoritmet për të gjetur rrugën me kosto më të vogël nga fillimi deri te caku.

**Dijkstra:** nuk përdor hamendësim për cakun. Zgjeron nyjen që ka koston e përkohshme më të vogël nga fillimi.

**A\*:** përdor dy pjesë: koston që e ka paguar deri tani `g(n)` dhe vlerësimin e distancës së mbetur `h(n)`. Prandaj përparon më drejtpërdrejt drejt cakut.

**Çfarë tregojnë provat tona?** Në 10×10, 32×32 dhe 100×100, të dy algoritmet gjetën kosto 9, 31 dhe 99. Pra, në këto prova rruga e gjetur kishte kosto të njëjtë. A* zgjeroi 10, 32 dhe 100 nyje; Dijkstra zgjeroi 55, 521 dhe 5049.

Në hartën 100×100:
- Dijkstra: 185.830 ms, 1071.22 KB, 5049 nyje.
- A*: 36.727 ms, 460.38 KB, 100 nyje.

Kjo provë tregon se heuristika e ndihmoi A* të shmangë shumë nyje që Dijkstra i shqyrtoi. Nuk provon se A* do të jetë gjithmonë më i shpejtë në çdo graf.

## Minimax kundrejt Alpha-Beta

**Çfarë po testojmë?** Robotit i duhet të zgjedhë lëvizje duke supozuar se armiku do të përgjigjet në mënyrën më të keqe për robotin.

**Minimax:** shqyrton lëvizjet e robotit dhe përgjigjet e armikut deri në thellësinë e caktuar.

**Alpha-Beta:** bën të njëjtën llogaritje vendimmarrjeje, por ndërpret degët që nuk mund të ndryshojnë rezultatin.

Në thellësinë 5, Minimax vizitoi 640 nyje, ndërsa Alpha-Beta 96. Reduktimi është:
`(640 - 96) / 640 × 100 = 85%`.

Kjo nuk do të thotë se Alpha-Beta zgjedh domosdoshmërisht një lëvizje më të mirë. Ai synon të marrë të njëjtin rezultat si Minimax, por me më pak kërkim.

## Çfarë nënkuptojnë kolonat?
- **Koha:** sa milisekonda zgjati një ekzekutim.
- **Memoria kulmore:** memoria maksimale e regjistruar gjatë provës.
- **Nyjet e zgjeruara/eksploruara:** sa gjendje/nyje shqyrtoi algoritmi.
- **Kostoja e rrugës:** shuma e kostove të korridoreve në rrugën e zgjedhur.
- **Thellësia:** sa hapa të ardhshëm të lojës u analizuan.

## Pse nuk ka grafik për cilësinë e misionit?
Nuk janë regjistruar rezultate numerike për suksesin e misionit, eksplorimin, energjinë përfundimtare apo artefaktet e mbledhura. Pa këto matje, një grafik do të ishte i sajuar. Prandaj ato janë shënuar si “Nuk është matur” në CSV.
