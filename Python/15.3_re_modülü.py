import re



#----------- regular expression---------------



# re modülü

string = 'python kursu: python | 40 saat'

#---------------re.findall()------------------

#string = 'python kursu: python | 40 saat'
# result = re.findall('python',string)
# result = len(result)



#-----------------re.split()--------------

# result = re.split(' ',string)
# result = re.split('r',string)



#----------------re.sub()--------------------


# result = re.sub(' ','-',string)
# result = re.sub('\s','-',string)




#---------------------re.search()-----------------


#result = re.search('python', string)
# result = result.span()              # 'python' bunun sadece konumunu alır
#result = result.start()   #  'python' nerden başladı ona bakar


# regular expression

"""

    [] - Köşeli parantezler arasına yazılan bütün karakterler
         aranır.

         [abc] => a      : 1 match
                  ac     : 2 match
                  Python : No matches

         [a-e]  => [abcde]
         [1-5]  => [12345]
         [0-39] => [01239]

         [^abc] => abc dışındaki karakterler.
         [^0-9] => rakam olmayan karakterler.

"""
result = re.findall('[abc]',string)
result = re.findall('[sat]',string)
result = re.findall('[a-e]',string)
result = re.findall('[a-z]',string)
result = re.findall('[^abc]',string)
"""
    . - Her hangi bir tek karakteri belirtir.

        .. => a    : No match
              ab   : 1 match
              abc  : 1 match
              abcd : 2 matches

"""
result = re.findall('...',string)
result = re.findall('py..on',string)

"""
    ^ - Belirtilen string karakterlerle başlıyor mu ? 

    ^a => a:    1 match
          abc:  1 match
          bac:  No match

"""
result = re.findall('^p',string)
"""
    $ - Belirtilen karakterle bitiyor mu ? (*)

    a$ => a      : 1 match
          lamba  : 1 match
          Python : No match

"""
result = re.findall('t$',string)
result = re.findall('saat$',string)

"""
     * - Bir karakterin sıfır ya da daha fazla sayıda olmasını 
         kontrol eder.

         ma*n => mn     : 1 match
                 man    : 1 match
                 maaan  : 1 match
                 main   : No match (a' nın arkasına n gelmiyor.)
"""
result = re.findall('sa*t',string)

"""
     + - Bir karakterin bir ya da daha fazla sayıda olmasını
         kontrol eder.

         ma+n => mn     : No match
                 man    : 1 match
                 maaan  : 1 match
                 main   : No match (a' nın arkasına n gelmiyor.)
"""
result = re.findall('sa+t',string)
"""
    ? - Bir karakterin sıfır ya da bir kez olmasını 
        kontrol eder.

        ma+n => mn     : No match
                man    : 1 match
                maaan  : 1 match
                main   : No match (a' nın arkasına n gelmiyor.)
"""
result = re.findall('sa?t',string)
"""
    {} - Karakter sayısını kontrol eder.

        al{2}   => a karakterinin arkasına l karakteri 2 kez tekrarlamalı. 
        al{2,3} => a karakterinin arkasına l karakteri 2 ile 3 kez tekrarlamalı. 
        [0-9]{2,4} => en az 2 en çok 4 basamaklı sayılar.
"""
result = re.findall('a{2,3}',string)
result = re.findall('a{2}',string)
result = re.findall('[0-9]{2}',string)
"""
    | - alternatif seçeneklerden birinin gerçekleşmesi gerekir.

        a|b => a ya da b

            cde =>    no match
            ade =>    1 match
            acdbea => 3 match
"""

"""
    () - gruplamak için kullanılır.

         (a|b|c)xz => a,b,c karakterlerinin arkasına xz gelmelidir. 
"""

"""
    \ - Özel karakterleri aramamızı sağlar.
        \$a => $ karakterinin arkasına a karakteri.
               $ regular exp. engine tarafından yorumlanmaz.

    \A - Belirtilen karakter string in başında mı ?
         \Athe => the string in başındamı ? 


        result = re.findall('\Apython',string)
        result = re.findall('saat\Zpython',string)


    \Z - Belirtilen karakter string in sonunda mı ?
         the\Z => the string in sonunda mı ? 

    \b - Belirtilen karakter kelimenin in başında ya da sonunda mı ? 
         \bthe => the kelimenin in başında mı ? 
         the\b => the kelimenin in sonunda mı ? 

    \B - Belirtilen karakter kelimenin in başında ya da sonunda değil mi ?
         \Bthe => the kelimenin in başında değil mi ? 
         the\B => the kelimenin in sonunda değil mi ?

    \d - [0-9] ile aynı anlama gelir yani rakamları arar. 
         \d => 12abc34

    \D - [^0-9] ile aynı anlama gelir yani rakam olmayanları arar. 
         \D => 1ab44_50

    \s - Boşluk karakterlerini arar.
    \S - Boşluk karakterleri dışındakiler. 
    \w - Alfabetik karakterler, rakamlar ve alt çizgi karakteri.
    \W - \w nin tam tersi

"""





print(result)


