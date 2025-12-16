#declating the dictionary

my_movies={"action":{
    "Mad Max":{"year":"2015","rating":"8.2"},
    "13 Assassins":{"year":"2010","rating":"7.9"}
},
           "horror":{
               "conjuring":{"year":"2013","rating":"8.6"},
               "A quiet place":{"year":"2018","rating":"9.6"},               
           },
           "commedy":{
               "Deadpool":{"year":"2016","rating":"8.4"},
               "jojo rabbit":{"year":"2019","rating":"8.0"}
           }
           
}
'''
for genre in my_movies.keys():
    print(genre)
    for movie,details in my_movies[genre].items():
        print(movie,details)
    print()
print()
'''

#create functions

def addmovie():
    addgenre = input("enter the movie genre: ").lower()
    
    #checks if the genre exists, if yes it asks for thr movie details if not a user can create a new genre or leave it.
    if addgenre not in my_movies:
        choice = input("do you want to enter the new genre(yes/no): ").lower()
        
        
        if choice == "yes":
            my_movies[addgenre] = {} 
        else:
            print("movie not added")
            return
        
    #asking for details to store   
    movie_name = input("enter the name of the movie you wish to add:  ")
    year = input("enter the year of the movie: ")
    rating = input("enter the rating of the movie: ")
    my_movies[addgenre][movie_name] = {"year": year, "rating": rating}
    
def view_movies():
    print("====== MOVIE LIST ======")
    for i,genre in enumerate(my_movies, start=1):
        print(i,".", genre)
        
        for j,(movies,details) in enumerate(my_movies[genre].items(),start=1):
            print(" ",j,".", movies, "- year: ",details["year"],", rating: ",details["rating"])
        print()
        

def searchmovie():
    searchname = input("enter the movie to be searched: ")
    found= False
    for genre in my_movies:
        for movie, details in my_movies[genre].items():
            if movie.lower() == searchname.lower():
                found=True
                print( movie, "- year: ",details["year"],", rating: ",details["rating"])
       
        if not found:
            
            print("movie not found!!")
                
        
        
def deletemovie():
    del_genre = input("enter the genre you wish to access: ")
    if del_genre in my_movies:
        movietodelete = input("enter the movie you wish to delete: ")
        removed = my_movies[del_genre].pop(movietodelete,None)
        if removed:
            print("successfully removed!!")
        else: 
            print("movie not found!! cannot delete")

def updatemovie():
    upd_genre=input("enter the genre of the movie whose data you wish to update: ")
    if upd_genre in my_movies:
        upd_movie=input("which movie do you wish to update?: ")
        if upd_movie in my_movies[upd_genre]:
            choice=input("do you want to update year, rating, or both?").lower()
            if choice == "year":
                new_year = int(input("enter the updated year: "))
                my_movies[upd_genre][upd_movie]["year"] = new_year
            elif choice == "rating":
                new_rating = float(input("enter the updated rating: "))
                my_movies[upd_genre][upd_movie]["rating"] = new_rating
            elif choice == "both":
                new_year = int(input("enter the updated year: "))
                new_rating = float(input("enter the updated rating: "))
                my_movies[upd_genre][upd_movie]["year"] = new_year
                my_movies[upd_genre][upd_movie]["rating"] = new_rating
                


#creating a main menu for the user to use


choice = ""
while choice != "exit":
    # menu code here
    
    choice = input("add movie?(add), view movies?(view), delete movies?(delete), update movies?(update),quick search or exit to end ").lower()
    if choice == "quick search":
        searchmovie()
        
    if choice == "add":
      addmovie()
        
    elif choice == "view":
      view_movies()
        
    elif choice == "delete movies":
        deletemovie()
    
    
    elif choice == "update":
        updatemovie()
        
    elif choice == "exit":
        break
    
    else:
        print("invalide choice!! try again")
    
    