
# Bikeshare Data Analytics

This project offers an interactive Python-based **analytics tool for bikeshare usage patterns** across three major U.S. cities: **Chicago, New York City, and Washington D.C.**, based on data provided by _Motivate_.
The objective of this project is to help understanding customer behavior in urban mobility.

## Information how to use this project

The program runs entirely in an interactive terminal session.

### Setup & Execution

- Clone this repository
- Ensure dataset files (.csv) are available
- Run the program: **python3 bikeshare_starter.py**

### Usage Info
- Select a city
- Select filters _(month, day, ..)_
- View statistical results

### Code Examples

Pre-defined statistical functions are defined in the code to analyze the provided data in a certain way, e.g. _popular travel times_ or _trip duration statistics_.

```python
city, month, day = get_filters()
df = load_data(city, month, day)
time_stats(df)
station_stats(df)
trip_duration_stats(df)
user_stats(df, city)
```

## Contribution guidelines

You're welcome to contribute in order to enhance this project, e.g. to add more statistical functions.

- **Fork** this project repository, so you have a remote repository in **your** GitHub account. 
- **Clone** the remote repository to your local machine.
- Create a new feature branch.
- Commit your changes with descriptive messages
- Submit a **pull request**.

Please ensure your code is clean, well‑documented, and includes meaningful commit messages.
If you plan larger changes, please open an issue first to discuss your idea.

## Credits

The dataset used in the project has been provided by _Motivate_, a bike sharing provider for many major cities in the United States.
Special thanks to _Motivate_ and all the _contributors_ who help to improve the software over time.

## Created
This project was created on March 19th, 2026 by **Norbert Kroth**, who is also the maintainer of the code.