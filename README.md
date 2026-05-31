## This repository contains sample code for spinning up an Oracle NoSQL container and running a Python script to access the database.

## Feel free to add more functions as needed.

### Setup Locally

To run the code on your local machine, follow these steps:

1. **Clone the Repository:**

   ```
   git clone https://github.com/vaibbhavk/oracle-nosql-python-integration.git
   cd oracle-nosql-python-integration
   ```

2. **Start the Database Container:**

   ```
   docker compose up -d
   ```

3. **Create and Activate the Virtual Environment:**

   For Windows:

   ```
   py -3 -m venv venv
   venv\Scripts\activate.bat
   ```

   For Unix/MacOS:

   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install Dependencies:**

   ```
   pip install -r requirements.txt
   ```

5. **Run the Script:**

   ```
   python run.py
   ```
