Gustavs Jaudzems 10.c Sākums manam projektam!
##Autors
Gustavs Jaudzems

## Plānotie uzlabojumi
Vajadzēs izdarīt tā lai aiz mana "orba" iet tada linija 

## Licence
Spēlē drīkst kustināt pavadoni pa orbītu (A/D vai bultiņas), mainīt attālumu līdz planētai (W/S), savākt 10 kristālus, lai uzvarētu, un sākt no jauna ar R. Nedrīkst skart sarkano meteorītu, jo tas atņem punktu, un nedrīkst iziet ārpus orbītas robežām, jo pavadonis tur neiet tālāk.

## Kā palaist?
ā lejupielādēt un palaist spēli "Orbītas Sargs"
1. Uzstādi Python
Atver https://www.python.org/downloads/ un lejupielādē jaunāko Python 3 versiju.
Instalēšanas sākumā atzīmē "Add python.exe to PATH" un spied Install.
Pārbaudi: atver komandrindu (Windows: Win+R, ieraksti cmd) un ieraksti python --version. Jāparādās versijas numuram.
2. Lejupielādē spēli

Ja spēle ir GitHub repozitorijā:

Atver repozitorija lapu.
Spied zaļo pogu Code → Download ZIP.
Atrodi lejupielādēto ZIP failu, ar labo peles pogu izvēlies Extract All (izpakot) un izvēlies mapi, piemēram, Darbvirsmu.

Ja ir tikai fails: vienkārši saglabā spele.py kādā mapē.

3. Uzstādi Pygame

Komandrindā ieraksti:

python -m pip install pygame-ce

Pagaidi, līdz parādās "Successfully installed". Dzeltenie brīdinājumi par PATH nav kļūdas.

Svarīgi: neraksti pip install pygame, jo var uzstādīties nepareiza versija. Der tikai pygame-ce.

4. Palaid spēli
Komandrindā pārej uz spēles mapi, piemēram:
cd Desktop\orbitas-sargs
Palaid:
python spele.py

Vai arī atver spele.py programmā VS Code un spied Run.

Pirmajā palaišanas reizē spēle pati izveidos skaņas failu moneta.wav.

5. Kā spēlēt
Taustiņš	Darbība
A / D vai ← / →	kustība pa orbītu
W / S vai ↑ / ↓	tuvāk / tālāk no planētas
R	sākt no jauna
ESC	iziet

Savāc 10 kristālus un izvairies no sarkanā meteorīta.

Ja kaut kas nestrādā
"python nav atpazīts": Python netika pievienots PATH. Pārinstalē to un atzīmē "Add to PATH".
"No module named pygame": vēlreiz izpildi 3. soli.
Nav skaņas: spēle strādā arī bez tās, pārbaudi datora skaļumu un izvadierīci.

Ja vēlies, šo tekstu varu noformēt kā README.md failu, ko ielikt GitHub repozitorijā.
