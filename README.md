# ISS Watch Alert

An automated alert system that notifies you when the International Space Station (ISS) passes over your location during nighttime.

## Features

- Fetches real-time ISS location data from the Open Notify API
- Determines local sunrise and sunset times
- Checks if ISS is within range of your location (±5 degrees latitude/longitude)
- Only sends alerts during nighttime hours
- Email notifications via Gmail SMTP

## Requirements

- Python 3.x
- `requests` library

## Installation

1. Clone the repository or download the files
2. Install dependencies:
   ```bash
   pip install requests
   ```

## Configuration

Edit `main.py` and update the following variables:

- `MY_LAT`: Your latitude
- `MY_LNG`: Your longitude
- `USERNAME`: Your Gmail address
- `PASSWORD`: Your Gmail app-specific password (not your regular password)

## Usage

Run the application:
```bash
python main.py
```

The script will:
1. Get your local sunrise/sunset times
2. Check the current ISS position
3. Send an email alert if the ISS is overhead during nighttime

## Notes

- For Gmail authentication, use an [app-specific password](https://support.google.com/accounts/answer/185833)
- The ISS position check uses a ±5 degree radius around your location
- Alerts are only sent when it's dark outside (between sunset and sunrise)

## API References

- [Open Notify API](http://open-notify.org/) - ISS location data
- [Sunrise-Sunset API](https://sunrise-sunset.org/) - Sunrise/sunset times

## License

This project is open source and available under the MIT License.
