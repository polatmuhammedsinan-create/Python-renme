html_doc =""""

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ilk web sayfam</title>
</head>
<body>
    <div>
    <h1 id="header"> 
        prthon kursu
    </h1>
    </div>
    <div class="Gurup1">
        <h2>
            programlama
        </h2>
        <ul>
            <li>menü1</li>
            <li>menü2</li>
            <li>menü3</li>
        </ul>
    </div>
</body>
</html>


"""

# HTML kodlarını düzgün şekilde konumlandırır
# HTML de başlıkları getirtip bakabiliyoruz
from bs4 import BeautifulSoup

soup = BeautifulSoup(html_doc,'html.parser')
result =soup.prettify()
result =soup.title
result =soup.body
result =soup.h1
result = soup.h1.name
result = soup._find_all('h2')
result = soup._find_all('h2')[1]
print(result)
