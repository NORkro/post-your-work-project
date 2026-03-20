import time
import pandas as pd
import numpy as np

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
    # get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs


    # get user input for month (all, january, february, ... , june)


    # get user input for day of week (all, monday, tuesday, ... sunday)


    print('-'*40)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """


    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    months = ['january', 'february', 'march', 'april', 'may', 'june']

    print('\nCalculating The Most Frequent Times of Travel ...\n')
    start_time = time.time()

    # TO DO: display the most common month and count
    popular_month = int(df['month'].mode()[0])
    # print('Most Popular Start Month: {}'.format(months[popular_month-1].capitalize()))
    count = df['month'].value_counts()[popular_month]
    month_name = months[popular_month - 1].capitalize()
    print(f'Most Popular Start Month: {month_name}, Count: {count}')

    # TO DO: display the most common day of week and count
    popular_day = df['day_of_week'].mode()[0]
    # print('Most Popular Start Day:', popular_day) 
    count = df['day_of_week'].value_counts()[popular_day]
    print(f'Most Popular Start Day: {popular_day}, Count: {count}')

    # TO DO: display the most common start hour and count
    df['hour'] = df['Start Time'].dt.hour
    popular_hour = df['hour'].mode()[0]
    # print('Most Popular Start Hour:', popular_hour)
    count = df['hour'].value_counts()[popular_hour]
    print(f'Most Popular Start Hour: {popular_hour}, Count: {count}')

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # TO DO: display most commonly used start station and count
    popular_start_station = df['Start Station'].mode()[0]
    # print('Most Popular Start Station:', popular_start_station)
    count = df['Start Station'].value_counts()[popular_start_station]
    print(f'Most Popular Start Station: {popular_start_station}, Count: {count}')


    # TO DO: display most commonly used end station and count
    popular_end_station = df['End Station'].mode()[0]
    # print('Most Popular End Station:', popular_end_station)
    count = df['End Station'].value_counts()[popular_end_station]
    print(f'Most Popular End Station: {popular_end_station}, Count: {count}')


    # TO DO: display most frequent combination of start station and end station trip and count
    popular_combinations = df.groupby(['Start Station', 'End Station']).size().idxmax()
    # print('Most Popular Combination of Start-End Station:', popular_combinations)
    count = df.groupby(['Start Station', 'End Station']).size().max()
    print(f'Most Popular Combination of Start-End Station: {popular_combinations}, Count: {count}')


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # display total travel time


    # display mean travel time


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Display counts of user types


    # Display counts of gender


    # Display earliest, most recent, and most common year of birth


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break

# Makes sure, that main () is only executed when directly started, and not if code is imported as a module in another script
if __name__ == "__main__":
	main()
