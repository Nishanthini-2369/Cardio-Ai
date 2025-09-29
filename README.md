# Heart Sound Analyzer 🏥

A web-based application for detecting and analyzing heart sounds with automatic caretaker notifications for abnormal readings.

## Features

- 🎵 **Real-time Heart Sound Recording** - Record heart sounds using device microphone
- 📊 **Heart Rate Analysis** - Advanced signal processing to extract heart rate from audio
- 👥 **Age-Specific Analysis** - Normal ranges adjusted for different age groups
- 📱 **SMS Notifications** - Automatic alerts to caretakers for abnormal readings
- 🎨 **Modern Web Interface** - Responsive design with audio visualization
- 📋 **Patient Management** - Store patient and caretaker information

## Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript (Web Audio API)
- **Backend**: Python Flask
- **Audio Processing**: NumPy, SciPy
- **SMS Service**: Twilio API
- **Visualization**: HTML5 Canvas

## Installation (Windows)

1. **Clone or download the project files**

2. **Use Python 3.11 (recommended)**
   - Install Python 3.11 from python.org if not already installed.
   - Create and activate a virtual environment in the project folder:
     ```cmd
     py -3.11 -m venv .venv
     .venv\Scripts\activate
     ```

3. **Install Python dependencies**:
   ```cmd
   python -m pip install --upgrade pip setuptools wheel
   python -m pip install -r requirements.txt
   ```

4. **Set up Twilio for SMS notifications** (optional):
   - Sign up at [Twilio](https://www.twilio.com)
   - Get your Account SID, Auth Token, and phone number
   - Set environment variables:
     ```bash
     export TWILIO_ACCOUNT_SID='your_account_sid'
     export TWILIO_AUTH_TOKEN='your_auth_token'
     export TWILIO_PHONE_NUMBER='+1234567890'
     ```

5. **Run the application**:
   ```cmd
   python app.py
   ```

6. **Open your browser** and go to `http://localhost:5000`

## Usage

1. **Enter Patient Information**:
   - Patient name, age, and gender
   - This information is used for age-appropriate heart rate analysis

2. **Add Emergency Contact**:
   - Caretaker name and phone number
   - Relationship to patient

3. **Record Heart Sound**:
   - Click "Start Recording" and place microphone near chest
   - Keep quiet during 10-15 second recording
   - Click "Stop Recording" when done

4. **Analyze Results**:
   - Click "Analyze Heart Sound" to process the recording
   - View heart rate and analysis results
   - Automatic SMS notification sent if abnormal

## Heart Rate Analysis

The system uses advanced signal processing techniques:

- **Bandpass Filtering**: Isolates heart sound frequencies (20-200 Hz)
- **Peak Detection**: Identifies individual heartbeats
- **Age-Specific Ranges**: Adjusts normal ranges based on patient age
- **Gender Considerations**: Accounts for physiological differences

### Normal Heart Rate Ranges

| Age Group | Normal Range (BPM) |
|-----------|-------------------|
| Infants (0-1 year) | 100-160 |
| Toddlers (1-3 years) | 90-150 |
| Preschool (3-6 years) | 80-140 |
| School Age (6-13 years) | 70-120 |
| Adolescents (13-18 years) | 60-100 |
| Adults (18-65 years) | 60-100 |
| Elderly (65+ years) | 50-90 |

## SMS Notifications

When an abnormal heart rate is detected:
- Automatic SMS sent to registered caretaker
- Includes patient name, heart rate, and timestamp
- Provides immediate alert for urgent situations

## File Structure

```
cardio ai/
├── app.py                 # Main Flask application
├── index.html             # Web interface served from project root
├── requirements.txt       # Python dependencies
├── setup_environment.py   # Setup helper
└── README.md              # This file
```

## Medical Disclaimer

⚠️ **Important**: This application is for demonstration and educational purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for medical concerns.

## Browser Compatibility

- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge

**Note**: Requires microphone access and modern browser with Web Audio API support.

## Troubleshooting

### Microphone Issues
- Ensure microphone permissions are granted
- Check browser security settings
- Use HTTPS in production for microphone access

### SMS Not Working
- Verify Twilio credentials are set correctly
- Check phone number format (+1234567890)
- Ensure Twilio account has sufficient balance

### Audio Analysis Issues
- Record in quiet environment
- Keep microphone close to chest
- Ensure recording is at least 5 seconds long

## Development

To extend the application:

1. **Improve Audio Processing**: Add more sophisticated heart sound analysis
2. **Database Integration**: Store patient records and history
3. **Multiple Caretakers**: Support multiple emergency contacts
4. **Web Dashboard**: Add admin interface for managing patients
5. **Mobile App**: Create companion mobile application

## License

This project is for educational purposes. Please ensure compliance with medical device regulations if used in clinical settings.
