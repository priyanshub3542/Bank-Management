# Banking System

A secure and efficient command-line banking system built with Python.

## Features

- Create new bank accounts with secure PINs
- Deposit and withdraw money with transaction validation
- Transfer funds between accounts
- View account details with proper authentication
- Admin functionality to view all accounts
- Data persistence using JSON
- Clean and intuitive command-line interface

## Prerequisites

- Python 3.7 or higher
- No additional packages required

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/banking-system-python.git
   cd banking-system-python
   ```

2. Run the application:
   ```bash
   python banking_system.py
   ```

## Usage

1. **Main Menu**
   - Choose from various banking operations (1-7)
   - Follow the on-screen prompts for each operation

2. **Default Admin Access**
   - Admin PIN: `1234` (change this in production)
   - Access the admin menu to view all accounts

## File Structure

- `banking_system.py` - Main application code with all banking operations
- `bank_data.json` - Database file (auto-generated, stores all account information)
- `README.md` - This documentation file

## Security Note

For production use, please consider:
- Changing the default admin PIN in the code
- Implementing proper password hashing
- Using environment variables for sensitive data
- Setting up a proper database system for better security
- Implementing rate limiting for login attempts

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with Python's standard library
- Uses JSON for data persistence