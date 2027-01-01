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
```

## Známe obmedzenia

Program nesprávne zmenšuje pridelenú pamäť: nepoužije výsledok funkcie `realloc`. Podľa prekladača a systému preto môže vypísať nesprávne znaky alebo skončiť s chybou.

## Licencia

[GPL-3.0](LICENSE)
