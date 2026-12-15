# Android Game Builder

Use this template → Create a new repository দিয়ে নিজের Private কপি বানাও। নিজের কপিতে নিচের ধাপগুলো করো।

1. **game code** ফোল্ডারে একটি AI Studio ZIP রাখো। নতুন গেম দিলে আগের ZIP বদলে দাও।
2. **app details** ফোল্ডারে নাম, প্যাকেজ ও ভার্সন কোড রাখো। আপডেটে প্যাকেজ একই রেখে ভার্সন কোড বাড়াও।
3. **app-icon/icon.png** ফাইলটি ফোনে লঞ্চার আইকন হিসেবে ব্যবহৃত হবে।
4. Actions → Build Android খুলে Run workflow → main → Run workflow চাপো।
5. Artifacts থেকে ফোনের জন্য Signed-APK এবং Play Console-এর জন্য Signed-AAB নাও। Android আর্টিফ্যাক্টে পরীক্ষার test.apk ও সাইনবিহীন ফাইল থাকে।

## সাইনিং

নতুন অ্যাপের জন্য Settings → Secrets and variables → Actions → New repository secret থেকে SIGNING_PASSWORD নামে অন্তত ২০ অক্ষরের শক্তিশালী র‍্যান্ডম ইংরেজি অক্ষর ও সংখ্যার পাসওয়ার্ড রাখো। প্রথমবার main ব্রাঞ্চে বিল্ড চালালে এনক্রিপ্ট করা কী তৈরি হবে। আগের প্রকাশিত অ্যাপের ক্ষেত্রে নিবন্ধিত upload key ব্যবহার করো।

নিজের রিপোর signing-backup/upload.jks.enc এবং SIGNING_PASSWORD একই রাখো। পাসওয়ার্ড বা খোলা কী GitHub-এ দিও না। এনক্রিপ্ট করা ব্যাকআপ আলাদা জায়গায় রাখো। আগের কী ব্যবহার করতে KEYSTORE_BASE64, STORE_PASSWORD, KEY_PASSWORD ও KEY_ALIAS সিক্রেট দাও। KEYSTORE_BASE64 সেট করা থাকলে সেটিই আগে ব্যবহার হবে। সাইনিং সিক্রেট ছাড়া শুধু পরীক্ষার ও সাইনবিহীন ফাইল পাওয়া যাবে।

## গেমের কোড

React/Vite বা সাধারণ HTML গেমের জন্য। বিল্ডার গেমের নিজস্ব লিংক ও স্ক্রিপ্ট রেখে দেয়। কোনো বিজ্ঞাপন SDK, ব্রিজ বা পলিসি লিংক যোগ করে না। গেমের ZIP-এ সেগুলো সম্পূর্ণ আছে কি না প্রকাশের আগে ফোনে পরীক্ষা করো। কেবল বিশ্বস্ত সোর্স ব্যবহার করো।
