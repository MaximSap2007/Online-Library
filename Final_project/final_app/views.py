from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect


NAV = """
    <nav>
        <a href="/">Main</a>
        <a href="/books">Books</a>
        <a href="/authors">Authors</a>     
    </nav>
"""
books_list = [
    {
        "title" : "Romeo and Juliet",
        "author" :"William Shakespeare",
        "description": "Romeo and Juliet is a Shakespearean tragedy about two teenagers from warring families—the Montagues and Capulets—who fall instantly in love in Verona, Italy. They marry in secret but are driven apart by family feud, leading to tragic deaths and ultimately uniting their feuding families.",
        "img" : "/static/Romeo_and_Juliet.png"
        
    },
    {
        "title" : "Murder on the Orient Express",
        "author" :"Agatha Christie",
        "description": "Murder on the Orient Express (1934) is a classic mystery by Agatha Christie where detective Hercule Poirot investigates the murder of a passenger aboard the luxurious Orient Express, stranded in a snowdrift. The victim, an American named Ratchett, is killed in his locked cabin. Poirot must identify the killer among twelve suspects with diverse backgrounds and hidden connections to a past kidnapping case, all within a closed circle.",
        "img" : "/static/Murder_on_the_Orient_Express.png"
    },
    {
        "title" : "Harry Potter and the Chamber of Secrets",
        "author" :"J.K. Rowling",
        "description": "The second novel in the Harry Potter series, it chronicles Harry Potter's second year at Hogwarts School of Witchcraft and Wizardry. After several residents of the school are attacked and magically immobilised, Harry and his friends Ron and Hermione investigate.",
        "img" : "/static/Harry_Potter_and_the_Chamber_of_Secrets.png"
    },
    {
        "title" : "A Heart is Broken",
        "author" :"Barbara Cartland",
        "description": "Jilted by her fiancé Tim, Mela MacDonald felt nothing but despair. Desperate to heal her wounded heart she travels from Canada to war torn England, to work for her Uncle, an important government official in the war effort. But on her arrival she finds her Uncle has been murdered – set on unravelling the mystery of his death, she teams up with Peter Flacton, an up-and-coming politician. As their investigations put them in a compromising position, and still too miserable to care what happens to her, Mela makes a reckless decision. But what she hadn’t counted on was meeting Tim again. Told in her own words, Mela describes how they solve the mystery of her Uncle’s death and how she discovers where her true love lies, in this passionate adventure of love and intrigue.",
        "img" : "/static/A_Heart_is_Broken.png"
    },
   
   
    {
        "title" : "The Promise",
        "author" :"Danielle Steel",
        "description": "Young architect Michael Hillyard and artist Nancy McAllister are determined to get married despite his wealthy mother's disapproval. Then, minutes before their wedding, a terrifying accident and a cruel deception separate Michael and Nancy – perhaps forever.",
        "img" : "/static/The_Promise.png"
    },
    {
        "title" : "The Famous Five",
        "author" :"Enid Blyton",
        "description": "The novels feature the adventures of a group of young children – Julian, Dick, Anne, George – and their dog Timmy. The vast majority of the stories take place in the children's school holidays. Whenever they meet, they become involved in an adventure, often featuring criminals or lost treasure.",
        "img" : "/static/The_Famous_Five.png"
    },
    {
        "title" : "The Cat in the Hat",
        "author" :"Dr. Seuss",
        "description": "The titular character, a tall anthropomorphic cat who wears a red and white striped hat and red bow tie. He arrives unexpectedly at the children's house on a rainy day, intent on entertaining them with tricks and games. The Cat is mischievous and fun-loving, but also causes chaos in the home.",
        "img" : "/static/The_Cat_in_the_Hat.png"
    },
    
    {
        "title" : "The Return of the King",
        "author" :"J.R.R. Tolkien",
        "description": "The Return of the King marks the conclusion to J.R.R. Tolkien's epic fantasy trilogy, The Lord of the Rings. As the final installment, it brings the saga of Middle-earth to a climactic end, chronicling the ultimate battle against the Dark Lord Sauron and the fate of the One Ring.",
        "img" : "/static/The_Return_of_the_King.png"
    },

    {
        "title" : "It",
        "author" :"Stephen King",
        "description": "It chronicles "'the Losers Club'", a group of seven outcast children in the fictional town of Derry, Maine, during the late 1950s. The Losers discover they are being hunted by an ancient, trans-dimensional evil that awakens every 27 years to feed on the town's children.",
        "img" : "/static/It.png"
    },
    {
        "title" : "1984",
        "author" :"George Orwell",
        "description": "1984 by George Orwell is a dystopian novel published in 1949, depicting a totalitarian future where a ruling Party led by "'Big Brother'" enforces strict control over citizens through omnipresent surveillance (telescreens), propaganda, and history revisionism. The story follows Winston Smith, a low-ranking member who rebels against the regime's prohibition of free thought and individuality.",
        "img" : "/static/1984.png"
    }
   
]
authors_list = [
    {
        "name": "William Shakespeare",
        "description": "Widely regarded as the most famous writer in history, his plays and sonnets have been read for over 400 years.",
        "most_famous_books": "Romeo and Juliet, Macbeth, Hamlet",
        "img": "/static/William_Shakespeare.png",
        "img_books": "/static/Romeo_and_Juliet.png",
        "title" : "Romeo and Juliet"
    },#
    {
        "name": "Agatha Christie",
        "description": "The best-selling novelist of all time, with an estimated 4 billion copies of her detective stories sold.",
        "most_famous_books": "Murder on the Orient Express, And Then There Were None, The Murder of Roger Ackroyd",
        "img": "/static/Agatha_Christie.png",
        "img_books": "/static/Murder_on_the_Orient_Express.png",
        "title" : "Murder on the Orient Express"
    },#
    {
        "name": "J.K. Rowling",
        "description": "Famous for the Harry Potter series, which has sold over 500 million copies.",
        "most_famous_books": "Harry Potter and the Philosopher's Stone, Harry Potter and the Chamber of Secrets, Harry Potter and the Prisoner of Azkaban",
        "img": "/static/J.K.-Rowling.png",
        "img_books": "/static/Harry_Potter_and_the_Philosopher's Stone.png",
        "title" : "Harry Potter and the Philosopher's Stone"
    },#
    {
        "name": "Barbara Cartland",
        "description": "A prolific romance novelist with over 700 books to her name.",
        "most_famous_books": "A Heart is Broken, The Flame is Love, The Love Match",
        "img": "/static/Barbara_Cartland.png",
        "img_books": "/static/A_Heart_is_Broken.png",
        "title" : "A Heart is Broken"
    },#
    {
        "name": "Danielle Steel",
        "description": "One of the best-selling fiction authors, with nearly 1 billion copies sold.",
        "most_famous_books": "The Promise, Fine Things, Wings",
        "img": "/static/Danielle_Steel.png",
        "img_books": "/static/The_Promise.png",
        "title" : "The Promise"
    },#
    {
        "name": "Enid Blyton",
        "description": "A perennial favourite for children's literature, with over 500 million copies sold.",
        "most_famous_books": "The Famous Five, The Secret Seven, Noddy",
        "img": "/static/Enid_Blyton.png",
        "img_books": "/static/The_Famous_Five.png",
        "title" : "The Famous Five"
    },#
    {
        "name": "Dr. Seuss",
        "description": "A top-selling children's author with immense, lasting, and global appeal.",
        "most_famous_books": "The Cat in the Hat, Green Eggs and Ham, How the Grinch Stole Christmas!",
        "img": "/static/Dr._Seuss.png",
        "img_books": "/static/How_the_Grinch_Stole_Christmas!.png",
        "title" : "How the Grinch Stole Christmas!"
    },#
    {
        "name": "J.R.R. Tolkien",
        "description": "Known for The Lord of the Rings and The Hobbit, which have sold over 100 million copies each.",
        "most_famous_books": "The Hobbit, The Fellowship of the Ring, The Two Towers, The Return of the King",
        "img": "/static/J.R.R._Tolkien.png",
        "img_books": "/static/The_Hobbit.png",
        "title" : "The Hobbit"
    },#
    {
        "name": "Stephen King",
        "description": "Known as the most popular and prolific horror/thriller writer of modern times.",
        "most_famous_books": "Carrie, The Shining, It",
        "img": "/static/Stephen_King.png",
        "img_books": "/static/It.png",
        "title" : "It"
    },#
    {
        "name": "George Orwell",
        "description": "Highly regarded for his lasting impact on literature and popular culture.",
        "most_famous_books": "1984, Animal Farm, Homage to Catalonia",
        "img": "/static/George_Orwell.png",
        "img_books": "/static/1984.png",
        "title" : "1984"
    }
]

authors_by_sales = [
   {
        "author": "William Shakespeare",
        "min_estimated_sales": "2 billion",
        "max_estimated_sales": "4 billion",
        "original_language": "English",
        "genre_and_or_major_works": "Plays and poetry, e.g. Romeo and Juliet, Macbeth, and Hamlet",
        "number_of_books": 42,
        "nationality": "British",
        "img": "/static/William_Shakespeare.png"
    },
    {
        "author": "Agatha Christie",
        "min_estimated_sales": "2 billion",
        "max_estimated_sales": "4 billion",
        "original_language": "English",
        "genre_and_or_major_works": "Whodunits, including the Miss Marple and Hercule Poirot series",
        "number_of_books": 86,
        "nationality": "British",
        "img": "/static/Agatha_Christie.png"
    },
    {
        "author": "Barbara Cartland",
        "min_estimated_sales": "500 million",
        "max_estimated_sales": "1 billion",
        "original_language": "English",
        "genre_and_or_major_works": "Romance, e.g A Hazard of Hearts, The Wicked Marquis, Jigsaw",
        "number_of_books": 723,
        "nationality": "British",
        "img": "/static/Barbara_Cartland.png"
    }
]

def main(request):
    book_html = "".join([
        f"""<li>
            <div class="author-header"><b>#{i+1}</b><h3>{b['author']}</h3></div>
            <div class="author-genre">{b['genre_and_or_major_works']}</div>
            <img src="{b['img']}" width="150" alt="Cover photo of {b['author']}">
        </li>"""
        for i,b in enumerate(authors_by_sales)
    ])
    
    return HttpResponse(f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Online Library</title>
            <link rel = "stylesheet" href = "/static/styles.css">
        </head>
        <body>
            <header>
                <h3>Online Library</h3>
                {NAV}     
            </header>
            <main>
                <h1>Top authors with the biggest amount of books:</h1>
                <ol>{book_html}</ol>
            </main>
        </body>
        </html>
    """, content_type="text/html")


def authors(request):
    book_html = "".join([
        f"""<li>
            <div class="author-header"><b>#{i+1}</b><a href='/authors_detail/{i+1}'>{b['name']}</a></div>
            <div class="author-genre">{b['most_famous_books']}</div>
            <img src="{b['img']}" width="150" alt="Cover photo of {b['name']}">
            <h1>The Book:</h1>
            <img src="{b['img_books']}" width="150" alt="Cover photo of {b['title']}">
        </li>"""
        for i,b in enumerate(authors_list)
    ])
    
    return HttpResponse(f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Online Library</title>
            <link rel = "stylesheet" href = "/static/styles.css">
        </head>
        <body>
            <header>
                <h3>Online Library</h3>
                {NAV}     
            </header>
            <main>
            <h1>Authors</h1>
                <ol>{book_html}</ol>
            </main>
        </body>
        </html>
    """, content_type="text/html")
    
def writers_detail(request, rank):
    rank = int(rank)
    
    if rank <1 or rank > len(authors_list):
        return HttpResponseRedirect("/authors")
    writer = authors_list[rank - 1]
    return HttpResponse(f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>{writer['name']}</title>
            <link rel="stylesheet" href="/static/styles.css">
        </head>
        <body>
            <header>
                <h3>Online Library</h3>
                {NAV}
            </header>
            <main>
                <h1>{writer['name']}</h1>
                <img src="{writer['img']}" width="200" alt="{writer['name']}">
                <p>{writer['description']}</p>
                <h2>Most Famous Books:</h2>
                <p>{writer['most_famous_books']}</p>
                <h2>Featured Book: {writer['title']}</h2>
                <img src="{writer['img_books']}" width="150" alt="{writer['title']}">
                <br><br>
            </main>
        </body>
        </html>
    """, content_type="text/html")

def books(request):
    book_html = "".join([
        f"""<li>
             <div class="author-header">
                <b>#{i+1}</b>
                <span style="font-size:20px; font-weight:600;">{b['title']}</span>
            </div>
            <h2>Author:</h2>
            <h3>{b['author']}</h3>
            <img src="{b['img']}" width="350" alt="Cover photo of {b['title']}">
            <h2>Description:</h2>
            <p>{b['description']}</p>
            <a href="/books/{i+1}" class="btn-buy">Buy</a>
        </li>"""
        for i,b in enumerate(books_list)
    ])
    return HttpResponse(f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Online Library</title>
            <link rel = "stylesheet" href = "/static/styles.css">
        </head>
        <body>
            <header>
                <h3>Online Library</h3>
                {NAV}     
            </header>
            <main>
            <h1>Authors</h1>
                <ol>{book_html}</ol>
            </main>
        </body>
        </html>
    """, content_type="text/html")