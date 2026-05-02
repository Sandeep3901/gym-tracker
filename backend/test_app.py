import unittest
import json
from main import app, state

class GymTrackerTestCase(unittest.TestCase):
    
    def setUp(self):
        # Configure the app for testing
        app.config['TESTING'] = True
        self.client = app.test_client()

        # Reset the in-memory state before each test to ensure they run independently
        state["current_occupancy"] = 0
        state["max_capacity"] = 50
        state["total_entries_today"] = 0
        state["total_exits_today"] = 0
        state["peak_count_today"] = 0
        state["activity_log"] = []

    def test_1_get_status_initial(self):
        """Test the initial state of the gym."""
        response = self.client.get('/api/status')
        data = json.loads(response.data)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['current_occupancy'], 0)
        self.assertEqual(data['status_level'], 'Low')
        self.assertEqual(len(data['activity_log']), 0)

    def test_2_log_entry(self):
        """Test logging a member entry."""
        response = self.client.post('/api/entry', json={"member_name": "Sandeep"})
        data = json.loads(response.data)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['current_occupancy'], 1)
        self.assertEqual(data['total_entries_today'], 1)
        self.assertEqual(data['peak_count_today'], 1)
        self.assertEqual(data['activity_log'][0]['name'], "Sandeep")
        self.assertEqual(data['activity_log'][0]['action'], "entry")

    def test_3_log_exit(self):
        """Test logging a member exit."""
        # First, add a user so the gym isn't empty
        self.client.post('/api/entry', json={"member_name": "Sandeep"})
        
        # Now, log an exit
        response = self.client.post('/api/exit', json={"member_name": "Sandeep"})
        data = json.loads(response.data)
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['current_occupancy'], 0) # Should go back to 0
        self.assertEqual(data['total_exits_today'], 1)
        self.assertEqual(data['activity_log'][0]['action'], "exit")

    def test_4_prevent_negative_occupancy(self):
        """Test that occupancy doesn't drop below 0 if someone exits an empty gym."""
        response = self.client.post('/api/exit')
        data = json.loads(response.data)
        
        self.assertEqual(data['current_occupancy'], 0)
        self.assertEqual(data['total_exits_today'], 0) # Shouldn't count as an exit

    def test_5_capacity_limit(self):
        """Test that occupancy doesn't exceed the max capacity."""
        # Artificially fill the gym
        state["current_occupancy"] = 50
        
        # Try to add one more person
        response = self.client.post('/api/entry', json={"member_name": "Overflow User"})
        data = json.loads(response.data)
        
        # Occupancy should stay at 50, but we still log the entry attempt
        self.assertEqual(data['current_occupancy'], 50)
        self.assertEqual(data['total_entries_today'], 1) 

    def test_6_clear_logs(self):
        """Test clearing the activity history."""
        self.client.post('/api/entry', json={"member_name": "Test User"})
        self.assertEqual(len(state["activity_log"]), 1)
        
        response = self.client.post('/api/clear_logs')
        data = json.loads(response.data)
        
        self.assertEqual(len(data['activity_log']), 0)

if __name__ == '__main__':
    unittest.main(verbosity=2)