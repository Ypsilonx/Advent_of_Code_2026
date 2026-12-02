# Den 2: Hromobití pole

Vlakem dojedeš na první zastávku: velkou farmu obklopenou poli. Elfové ti vysvětlí, že tu ve skutečnosti nejste kvůli ničemu, co farma pěstuje; tahle farma prý také sbírá hromy z projíždějících bouří. To vysvětluje překvapivě dunivé bedny, které se nakládají do vlaku.

Ve snaze dostat se od toho hluku dál se vydáš na procházku a prozkoumáš kus farmy. Po pár minutách narazíš na elfy, kteří kutí na zajímavě vypadajícím robotovi.

Z krátkého rozhovoru se dozvíš, že úkolem robota je projíždět dlouhou řadu barevných **kontrolních bodů** a cestou automaticky zalévat, hnojit a plít. Elfové se snaží zjistit, jak daleko robota dovede jeho aktuální program.

Kontrolní body se opakují ve vzoru šesti barev: červená (`r`), oranžová (`o`), žlutá (`y`), zelená (`g`), modrá (`b`) a fialová (`v`). Robot **začíná na červeném** kontrolním bodě. Prvních pár kontrolních bodů tedy vypadá takto:

```
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
```

Robot má program (**tvůj vstup hádanky**), který mu říká, ke kterému barevnému kontrolnímu bodu má jet dál. Robot vždy jede k **nejbližšímu následujícímu** kontrolnímu bodu dané barvy. Pokud by tedy robot stál na červeném bodě, instrukce `o` by způsobila, že ujede vzdálenost **1** (k bodu přímo před ním), zatímco instrukce `r` by způsobila, že ujede vzdálenost **6**, než najde další červený bod.

Například (`^` označuje aktuální pozici robota) mějme robota s programem `obbvb`:

```
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
^ počáteční pozice robota

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
 ^ robot ujede vzdálenost 1 k dalšímu oranžovému bodu

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot ujede vzdálenost 3 k dalšímu modrému bodu

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
          ^ robot ujede vzdálenost 6 k dalšímu modrému bodu

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
           ^ robot ujede vzdálenost 1 k dalšímu fialovému bodu

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                ^ robot ujede vzdálenost 5 k dalšímu modrému bodu
```

Po provedení těchto instrukcí robot ujel celkovou vzdálenost **16**.

Několik dalších příkladů:

- Robot s programem `roygbv` by ujel celkem **11**.
- Robot s programem `vbgyor` by ujel celkem **30**.
- Robot s programem `vvvvvv` by ujel celkem **35**.

Skutečný program robota je ale mnohem delší.

## Úkol (část 1)

Robot začíná na červeném kontrolním bodě. **Jakou celkovou vzdálenost robot podle svého programu ujede?**

> Pozn. k překladu: instrukce stejné barvy, na jaké robot právě stojí, znamená jet k *dalšímu* bodu té barvy, tedy vzdálenost 6 (nikdy 0). Proto má `roygbv` výsledek 11: první `r` stojí 6, každé další písmeno 1.

---

## Část 2

Bohužel jsi potvrdil podezření elfů: tenhle program robota prostě nedostane dost daleko.

Elfové by robotovi nejradši dali delší program, jenže na jejich klávesnici jsou některé klávesy rozbité, takže nemohou napsat písmena, která potřebují. Jediné, co mohou udělat, je **přeskládat barvy v existujícím programu** (změnit jejich pořadí).

Znají ale trik, jak robota přimět ujet velké vzdálenosti. Kdykoli se robot chystá pohnout, měl by vždy dostat **tu instrukci, která ho posune nejdál**. Pokud tedy robot stojí na oranžovém bodě, bylo by nejlepší, kdyby jeho další instrukce byla `o` (vzdálenost 6); pokud už žádné instrukce `o` nezbývají, druhá nejlepší by byla `r` (vzdálenost 5) a tak dále.

Tvým úkolem je tedy přeskládat barvy v programu robota tak, aby každá barva posunula robota co nejdál. Mějme například původní program `rybryb`:

- Robot začíná na červeném bodě.
- První instrukce přeskládaného programu může být `r` (vzdálenost 6), `y` (vzdálenost 2) nebo `b` (vzdálenost 4), takže první instrukce má být `r`.
- Další instrukce může být opět `r` (vzdálenost 6), `y` (vzdálenost 2) nebo `b` (vzdálenost 4), takže další instrukce má být `r`.
- Dál už žádné instrukce `r` nezbývají; na výběr je `y` (vzdálenost 2) nebo `b` (vzdálenost 4). Další instrukce tedy má být `b`.
- Teď je na výběr `b` (vzdálenost 6) nebo `y` (vzdálenost 4), takže další instrukce má být znovu `b`.
- Nakonec zbývají jen samá `y`, takže poslední dvě instrukce budou obě `y` (vzdálenost 4, pak vzdálenost 6).

Program `rybryb` lze tedy přeskládat na `rrbbyy`, což dává celkovou vzdálenost **32**.

Několik dalších příkladů:

- Program `vrvbvg` lze přeskládat na `rvvvbg`, celková vzdálenost **33**.
- Program `groovyyoyo` lze přeskládat tak, že celková vzdálenost bude **55**.
- Program `roygbvroygbvroygbv` lze přeskládat tak, že celková vzdálenost bude **103**.

## Úkol (část 2)

Použij trik elfů a přeskládej instrukce v programu. Robot opět začíná na červeném bodě. **Jakou celkovou vzdálenost robot ujede podle přeskládaného programu?**

> Pozn. k překladu: přeskládat znamená jen změnit pořadí písmen. Každé písmeno z původního programu se použije přesně jednou, žádné nepřibude ani neubude. O tom, která instrukce přijde na řadu, se rozhoduje v každém kroku znovu podle toho, kde robot právě stojí a co ještě zbývá.
