import random
from datetime import datetime
import movie_storage

def main():
    """Run the menu and report storage errors without ending the app."""
    while True:
        run_menu()
        user_choice = input("Enter choice (0-8): ")

        if user_choice == "0":
            print("Bye!")
            break

        try:
            if user_choice == "1":
                list_all_movies()

            elif user_choice == "2":
                add_new_movie()

            elif user_choice == "3":
                delete_movie()

            elif user_choice == "4":
                update_movie_rate()

            elif user_choice == "5":
                movies_stats()

            elif user_choice == "6":
                random_movie()

            elif user_choice == "7":
                search_movies()

            elif user_choice == "8":
                movies_sorted()

            else:
                print("Invalid choice. Try again.")
        except movie_storage.StorageError as error:
            print(f"Storage error: {error}")
            input("\nPress Enter to go back to the main menu...")


def run_menu():
    """Display the available movie actions."""
    print("********** My Movies Database **********")
    print("""
Menu:
0. Exit
1. List movies
2. Add movie
3. Delete movie
4. Update movie
5. Stats
6. Random movie
7. Search movie
8. Movies sorted by rating

    """)


def get_valid_rating(prompt="Enter movie rating (1-10): "):
    """Prompt for a rating from 1 to 10 with at most two decimal places."""
    while True:
        user_input = input(prompt)

        try:
            rating = float(user_input)

            if 1 <= rating <= 10 and round(rating, 2) == rating:
                return rating

            print("Invalid rating! Enter a number from 1 to 10 with at most 2 decimal places.")

        except ValueError:
            print("Invalid input! Enter a valid number.")



def get_valid_year():
    """Prompt for a release year between 1888 and five years from now."""
    current_year = datetime.now().year

    while True:
        user_input = input("Enter movie release year: ").strip()

        try:
            year = int(user_input)

            if 1888 <= year <= current_year + 5:
                return year

            print(f"Enter a year between 1888 and {current_year + 5}.")

        except ValueError:
            print("Invalid input! Enter a valid year.")



def list_all_movies():
    """Load and display all saved movies."""
    movies = movie_storage.get_movies()
    if len(movies) == 0:
        print("There are no movies to display")
    else:
        total_movies = len(movies)
        print(f"\n------- {total_movies} movies in total -------")

        for title, data in movies.items():
            rating = data["rating"]
            year = data["year"]
            print(f"- {title}: {rating} - {year}")

    input("\nPress Enter to go back to the main menu...")


def add_new_movie():
    """Validate the title, rating, and year, then save a new movie."""
    movies = movie_storage.get_movies()
    while True:
        new_movie_name = input("Enter new movie name: ").strip()

        if not new_movie_name:
            print("Movie name cannot be empty! Try again.")
            continue

        if new_movie_name in movies:
            print("Movie already exists! Try again.")
            continue

        break

    new_movie_rating = get_valid_rating()
    new_movie_year = get_valid_year()

    movie_storage.add_movie(
        new_movie_name,
        new_movie_year,
        new_movie_rating
    )

    print(f"Movie {new_movie_name} with rating: {new_movie_rating} and year: {new_movie_year} successfully added")

    input("\nPress Enter to go back to the main menu...")


def delete_movie():
    """Delete a saved movie by its exact title."""
    ask_user_delete = input("Enter movie name to delete: ").strip()

    if movie_storage.delete_movie(ask_user_delete):
        print(f"{ask_user_delete} successfully deleted")

    else:
        print(f"{ask_user_delete} doesn't exist!")

    input("\nPress Enter to go back to the main menu...")


def update_movie_rate():
    """Validate and save a new rating for an existing movie."""
    movies = movie_storage.get_movies()
    ask_user_update_name = input("Enter movie name: ").strip()

    if ask_user_update_name not in movies:
        print(f"Movie {ask_user_update_name} doesn't exist!")
    else:
        new_movie_rating = get_valid_rating()

        if movie_storage.update_movie(ask_user_update_name, new_movie_rating):
            print(f"Movie {ask_user_update_name} successfully updated")
        else:
            print(f"Movie {ask_user_update_name} doesn't exist!")

    input("\nPress Enter to go back to the main menu...")



def print_movies_with_rating(movies, rating):
    """Display every movie with the given rating."""
    for title, data in movies.items():
        if data["rating"] == rating:
            print(f"  {title}, {data['rating']}")


def movies_stats():
    """Load movies and display rating statistics, including all ties."""
    movies = movie_storage.get_movies()
    if len(movies) == 0:
        print("There are no movies in the list to display their stats")
    else:
        ratings = [movie["rating"] for movie in movies.values()]

        highest_rating = max(ratings)
        lowest_rating = min(ratings)
        rating_average = sum(ratings) / len(ratings)

        values = sorted(ratings)
        n = len(values)
        rating_median = (values[(n-1)//2] + values[n//2]) / 2

        print(f"- Average rating: {rating_average:.2f}")
        print(f"- Median rating: {rating_median:.2f}")

        print("- Best movies:")
        print_movies_with_rating(movies, highest_rating)

        print("- Worst movies:")
        print_movies_with_rating(movies, lowest_rating)

    input("\nPress Enter to go back to the main menu...")

def random_movie():
    """Load saved movies and display a random selection."""
    movies = movie_storage.get_movies()
    if len(movies) == 0:
        print("There are no movies to choose from")
    else:
        movie = random.choice(list(movies.keys()))
        print(f"Random movie: {movie}, {movies[movie]['rating']} ({movies[movie]['year']})")

    input("\nPress Enter to go back to the main menu...")


def search_movies():
    """Search saved movie titles without regard to capitalization."""
    movies = movie_storage.get_movies()
    ask_user_search_movies = input("Enter part of movie name: ").strip().lower()

    if not ask_user_search_movies:
        print("Search cannot be empty!")
        input("\nPress Enter to go back to the main menu...")
        return

    if len(movies) == 0:
        print("There are no movies to choose from")
    else:
        found = False
        for title, data in movies.items():
            if ask_user_search_movies in title.lower():
                print(f"{title}, {data['rating']} ({data['year']})")
                found = True

        if not found:
            print("No matching movies found!")

    input("\nPress Enter to go back to the main menu...")


def movies_sorted():
    """Load movies and display them in descending rating order."""
    movies = movie_storage.get_movies()
    if len(movies) == 0:
        print("There are no movies in the list to show!")
    else:
        sorted_movies = sorted(
            movies.items(),
            key = lambda item: item[1]["rating"],
            reverse = True
        )

        for title, data in sorted_movies:
            print(f"{title}, {data['rating']}")

    input("\nPress Enter to go back to the main menu...")


if __name__ == "__main__":
    main()
