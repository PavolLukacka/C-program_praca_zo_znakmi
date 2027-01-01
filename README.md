# Počítanie znakov v jazyku C

Školský program, ktorý načíta najviac 20 znakov a rozdelí ich do šiestich skupín. Pri každej vypíše počet aj zoznam znakov.

*A small C program that sorts up to 20 typed characters into six groups and counts them.*

| Skupina | Čo do nej patrí |
|---|---|
| Samohlásky | `a e i o u y`, malé aj veľké |
| Spoluhlásky | ostatné písmená anglickej abecedy |
| Číslice | `0` až `9` |
| Interpunkcia | `. , ; : - / ! ? " ( ) [ ] { }` |
| Medzery | medzera |
| Iné znaky | zvyšné znaky ASCII, napríklad `#` alebo `@` |

Písmená s diakritikou program nepočíta, pracuje len so základnou tabuľkou ASCII.

## Preklad

```sh
gcc main.c -o znaky
./znaky
```

Pre vstup `Ahoj, svet! 2026 #1x` vypíše (skrátené):

```text
Pocet samohlasok: 3                 'A', 'o', 'e'
Pocet spoluhlasok: 6                'h', 'j', 's', 'v', 't', 'x'
Pocet cisel: 5                      '2', '0', '2', '6', '1'
Pocet interpunkcnych znamienok: 2   ',', '!'
Pocet inych znamienok: 1            '#'
Pocet medzier: 3
```

## Testy

Testy preložia `main.c` pomocou `gcc -Wall -Wextra` do dočasného priečinka a overia počty pre rôzne vstupy.

```sh
python3 -m unittest discover -s tests -v
```

## Licencia

[GPL-3.0](LICENSE)
