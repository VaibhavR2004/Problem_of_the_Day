# Movie Rating Aggregator
# List of Dicts + Sorting + Filtering + Comprehension
def movie_rating_aggregator(review):
    movie_rate={}
    for r in review:
        movie_rate.setdefault(r['movie'],[]).append(r["rating"])
    avg_rate={m:sum(r)/len(r) for m,r in movie_rate.items() }
    top_movie=None
    rating=-1
    for m,r in avg_rate.items():
        if rating<r:
            top_movie=m
            rating=r
    must_watch=list( m for m,r in avg_rate.items() if r >=8.5)
    user_max={}
    for r in review:
        user_max.setdefault(r["user"],[]).append(r)
    user_favs={user: max(movie, key=lambda x: x["rating"])["movie"] for user, movie in user_max.items()}
    print(f"avg_ratings  = {avg_rate}")
    print(f"top_movie    = '{must_watch}'")
    print(f"must_watch   = {top_movie}")
    print(f"user_favs    ={user_favs}")

def main():
    reviews = [
        {"movie": "Inception",  "user": "alice", "rating": 9},
        {"movie": "Dune",       "user": "bob",   "rating": 8},
        {"movie": "Inception",  "user": "bob",   "rating": 7},
        {"movie": "Interstellar","user":"alice",  "rating": 10},
        {"movie": "Dune",       "user": "charlie","rating": 9},
        {"movie": "Interstellar","user":"charlie","rating": 8},
    ]
    movie_rating_aggregator(reviews)

if __name__=="__main__":
    main()

# OUTPUT
# avg_ratings  = {'Inception': 8.0, 'Dune': 8.5, 'Interstellar': 9.0}
# top_movie    = '['Dune', 'Interstellar']'
# must_watch   = Interstellar
# user_favs    ={'alice': 'Interstellar', 'bob': 'Dune', 'charlie': 'Dune'}