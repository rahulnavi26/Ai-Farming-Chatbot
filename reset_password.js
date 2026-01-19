import mongoose from "mongoose";
import bcrypt from "bcryptjs";
import dotenv from "dotenv";
dotenv.config();

const MONGO_URL = process.env.MONGO_URL;

// Define user schema
const userSchema = new mongoose.Schema({
  first_name: String,
  middle_name: String,
  last_name: String,
  email: { type: String, unique: true },
  phone: String,
  dob: String,
  age: Number,
  location: String,
  state: String,
  land_size: Number,
  current_crop: String,
  password: String,
  role: { type: String, default: "user" },
});

// Create User model
const User = mongoose.model("users", userSchema);

// Reset password function
async function resetPassword(email, newPassword) {
  try {
    // Connect to MongoDB
    await mongoose.connect(MONGO_URL);
    console.log("✅ Connected to MongoDB");

    // Hash the new password
    const hashed = await bcrypt.hash(newPassword, 10);

    // Update user's password
    const result = await User.updateOne(
      { email },
      { $set: { password: hashed } }
    );

    if (result.matchedCount === 0) {
      console.log("❌ No user found with that email");
    } else {
      console.log("✅ Password reset successfully");
    }

  } catch (err) {
    console.error("❌ Error resetting password:", err);
  } finally {
    // Disconnect from MongoDB
    await mongoose.disconnect();
    console.log("🔌 Disconnected from MongoDB");
  }
}

// Call the function
resetPassword("rahulnavi92@gmail.com", "Kavitanavi22@");
