# Will McAuley

# Album release information sheet

# Prints prompts for basic album info
print("=" * 50)
print("Hello Artist! \nWelcome to your album release information sheet.")
print("=" * 50)
artist_name = input("What is your name? ")
album_name = input("What is your album name? ")
num_tracks = int(input("How many tracks on this album? "))
if num_tracks == 1:
    print("This is a single release.")
elif num_tracks > 1:
    print("This is a multi-track album.")

# check if the number of tracks is greater than 0
while num_tracks <= 0:
    print("Number of tracks must be greater than 0.")
    num_tracks = int(input("How many tracks on this album? "))
print("=" * 50)
print("Let's enter the track information.")
print("=" * 50)

# Initialize variables for track information
total_length = 0
track_names = []
# Loop through each track to get its name and length
for track in range(num_tracks):
    track_name = input("What is the name of track " + str(track + 1) + "? ")
    # Add the track name to the list of track names
    track_names.append(track_name)
    track_length = int(input("How long is track " +
                       str(track + 1) + " in seconds? "))
    while track_length <= 0:
        print("Track length must be greater than 0 seconds.")
        track_length = int(input("How long is track " +
                           str(track + 1) + " in seconds? "))
    # Add the track length to the total length of the album
    print()
    total_length += track_length
avg_length = total_length // num_tracks

print("Average track length: " + str(avg_length) + " seconds")
num_artists = int(input("How many artists on this album? "))
while num_artists <= 0:
    print("Number of artists must be greater than 0.")
    num_artists = int(input("How many artists on this album? "))
# reminds user to credit artists
if num_artists > 1:
    print("Don't forget to credit all artists.")
artist_names = []
for artist in range(num_artists):
    contributing_artist = input(
        "What is the name of artist " + str(artist + 1) + "? ")
    artist_names.append(contributing_artist)

# Calculates the total runtime in minutes from total length in seconds


def calculate_runtime(total_length):
    # total length in seconds is used directly to calculate runtime
    runtime_seconds = total_length
    # // finds the number of minutes of runtime
    runtime_minutes = runtime_seconds // 60
    # % finds remainder of seconds
    leftover_seconds = runtime_seconds % 60
    # returns the calculated runtime in minutes and leftover seconds
    return runtime_minutes, leftover_seconds


# * repeats a string
print("=" * 50)

total_cost = 0

# Prints prompts for budget info
recording_cost = float(input("What is the cost of recording? "))
total_cost += recording_cost
artwork_cost = float(input("What is the cost of artwork? "))
total_cost += artwork_cost
mixing_cost = float(input("What is the cost of mixing? "))
total_cost += mixing_cost
promo_cost = float(input("What is the cost of promotion? "))
total_cost += promo_cost
money_saved = float(input("How much money have you saved? "))
artwork_done = input("Is the artwork ready? (yes/no) ")
# Check if the artwork is ready
if artwork_done.lower() != "yes" and artwork_done.lower() != "y":
    print("Make sure that artwork is ready.")

print("=" * 50)
print("Total cost: $", format(total_cost, '.2f'), sep='')
print("Have enough saved: ", money_saved >= total_cost)
print("=" * 50)

print("ALBUM RELEASE REPORT")
print("=" * 50)
print("Album: " + album_name + " - " + artist_name)
print("Tracks", num_tracks, sep=': ')
print("TRACKLIST")
# Print the tracklist of the album
for track in range(len(track_names)):
    print(f"{track + 1}. {track_names[track]}")
# Print the list of artists
print("ARTIST LIST")
for artist in range(len(artist_names)):
    print(f"{artist + 1}. {artist_names[artist]}")
# calls the function to calculate the total runtime of the album
runtime_minutes, leftover_seconds = calculate_runtime(total_length)
print("Runtime: " + str(runtime_minutes), "min and", end=' ')
print(leftover_seconds, "sec")
print("Total budget: $", format(total_cost, '.2f'), sep='')
money_still_needed = total_cost - money_saved
# Calculate the amount of money still needed to meet the budget
if money_still_needed > 0:
    print("Still needed: $", format(money_still_needed, '.2f'), sep='')
elif money_still_needed == 0:
    print("The budget is exactly met!")
else:
    print("You have $", format(-money_still_needed, '.2f'), " left over.", sep='')
print("=" * 50)

# Check if the album is ready for release based on artwork and budget
artwork_ready = artwork_done.lower() == "yes" or artwork_done.lower() == "y"
if artwork_ready and money_saved >= total_cost:
    print("Artwork is ready and budget is met.")
release_ready = artwork_ready and money_saved >= total_cost
if not release_ready:
    print("There are still things to finish before release.")
else:
    print("The album is ready for release.")
print("Keep it up! This album is taking shape.")
