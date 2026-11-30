import json


class StorageError(Exception):
	"""Raised when the movie database cannot be read or saved."""


def get_movies():
	"""
	Returns a dictionary of dictionaries that
	contains the movies information in the database.

	The function loads the information from the JSON
	file and returns the data.
	"""
	try:
		with open("data.json", "r") as file:
			return json.load(file)
	except FileNotFoundError as error:
		raise StorageError("data.json is missing. Create it with {} to start an empty collection.") from error
	except (json.JSONDecodeError, UnicodeDecodeError) as error:
		raise StorageError("data.json cannot be decoded. Repair the file before trying again.") from error
	except OSError as error:
		raise StorageError(f"Cannot read data.json: {error}") from error



def save_movies(movies):
	"""
	Gets all your movies as an argument and saves them to the JSON file.
	"""
	try:
		with open("data.json", "w") as file:
			json.dump(movies, file, indent = 4)
	except OSError as error:
		raise StorageError(f"Cannot save data.json: {error}") from error


def add_movie(title, year, rating):
	"""
	Adds a movie to the movies' database.
	Loads the information from the JSON file, add the movie,
	and saves it. The function doesn't need to validate the input.
	"""
	movies = get_movies()
	movies[title] = {
		"year": year,
		"rating": rating
	}
	save_movies(movies)


def delete_movie(title):
	"""
	Deletes and saves a movie, returning False if the title is missing.
	"""
	movies = get_movies()
	if title not in movies:
		return False
	del movies[title]
	save_movies(movies)
	return True


def update_movie(title, rating):
	"""
	Updates and saves a rating, returning False if the title is missing.
	"""
	movies = get_movies()
	if title not in movies:
		return False
	movies[title]["rating"] = rating
	save_movies(movies)
	return True
