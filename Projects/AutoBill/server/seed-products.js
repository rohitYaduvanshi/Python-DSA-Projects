const mongoose = require("mongoose");
require("dotenv").config();

const productSchema = new mongoose.Schema({ name: String, price: Number });
const Product = mongoose.model("Product", productSchema);

const products = [
  // Fruits - YOLO commonly detects these
  { name: "apple", price: 50 },
  { name: "banana", price: 20 },
  { name: "orange", price: 40 },
  { name: "mango", price: 80 },
  { name: "grapes", price: 60 },
  { name: "watermelon", price: 30 },
  { name: "pineapple", price: 70 },
  { name: "strawberry", price: 100 },
  { name: "lemon", price: 10 },
  { name: "pomegranate", price: 90 },
  { name: "papaya", price: 35 },
  { name: "guava", price: 25 },
  // Vegetables
  { name: "carrot", price: 30 },
  { name: "potato", price: 20 },
  { name: "tomato", price: 25 },
  { name: "onion", price: 15 },
  { name: "broccoli", price: 60 },
  { name: "cucumber", price: 20 },
  { name: "capsicum", price: 40 },
  { name: "cabbage", price: 25 },
  // Generic
  { name: "product1", price: 100 },
  { name: "product2", price: 200 },
];

async function seedProducts() {
  // ─── Check if .env is loaded ───
  if (!process.env.MONGODB_URI) {
    console.error("❌ ERROR: MONGODB_URI not found!");
    console.error("👉 Make sure you have created 'server/.env' file.");
    console.error("👉 Copy 'server/.env.example' → rename to 'server/.env' → fill your MongoDB URI.");
    process.exit(1);
  }

  // ─── Warn about special characters in password ───
  const uri = process.env.MONGODB_URI;
  const passwordMatch = uri.match(/mongodb\+srv:\/\/[^:]+:([^@]+)@/);
  if (passwordMatch) {
    const password = passwordMatch[1];
    const specialChars = ['@', '#', '!', '$', '%', '&', '+', ',', '/', ':', ';', '=', '?', ' '];
    const hasSpecial = specialChars.some(c => password.includes(c));
    if (hasSpecial) {
      console.warn("⚠️  WARNING: Your MongoDB password contains special characters!");
      console.warn("   These characters must be URL-encoded in your connection string:");
      console.warn("   @ → %40  |  # → %23  |  ! → %21  |  $ → %24  |  & → %26");
      console.warn("   Example: if password is 'my@pass', use 'my%40pass' in the URI");
      console.warn("   OR: Use a simpler password (only letters + numbers) in MongoDB Atlas.");
      console.warn("");
    }
  }

  try {
    console.log("🔄 Connecting to MongoDB...");
    await mongoose.connect(uri);
    console.log("✅ DB Connected!");

    await Product.deleteMany({});
    console.log("🗑️  Old products cleared");

    const inserted = await Product.insertMany(products);
    console.log(`✅ ${inserted.length} products seeded successfully!`);
    inserted.forEach(p => console.log(`   - ${p.name}: ₹${p.price}`));

    await mongoose.disconnect();
    console.log("✅ Done! DB disconnected.");
  } catch (err) {
    if (err.message.includes("bad auth") || err.message.includes("authentication failed")) {
      console.error("\n❌ Authentication Failed! Your MongoDB username or password is wrong.");
      console.error("\n📋 HOW TO FIX:");
      console.error("   1. Go to https://cloud.mongodb.com");
      console.error("   2. Click 'Database Access' in the left sidebar");
      console.error("   3. Find your user → click 'Edit' → set a NEW simple password");
      console.error("      (Use ONLY letters and numbers - NO special characters like @#!$)");
      console.error("   4. Update MONGODB_URI in your server/.env file with the new password");
      console.error("   5. Run this command again: node seed-products.js");
      console.error("\n   Example of a SAFE password: MyPass1234");
      console.error("   Example of UNSAFE password:  My@Pass#123 (has @ and # - AVOID)");
    } else if (err.message.includes("ECONNREFUSED") || err.message.includes("timed out")) {
      console.error("\n❌ Connection Failed! Cannot reach MongoDB Atlas.");
      console.error("\n📋 HOW TO FIX:");
      console.error("   1. Go to https://cloud.mongodb.com");
      console.error("   2. Click 'Network Access' in the left sidebar");
      console.error("   3. Click 'ADD IP ADDRESS' → 'ALLOW ACCESS FROM ANYWHERE' → Confirm");
    } else {
      console.error("❌ Seed error:", err.message);
    }
    process.exit(1);
  }
}

seedProducts();
