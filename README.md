# AI Studio থেকে Android অ্যাপ

## প্রথমবার GitHub-এ সেটআপ

1. এই কিটের ZIP আনজিপ করো। নতুন Private রিপো তৈরি করে README চালু রাখো।
2. Code → Add file → Upload files থেকে **game code** আর **app details** ফোল্ডার দুটো একসঙ্গে টেনে ছেড়ে Commit changes করো। বাইরের ফোল্ডারটি আপলোড কোরো না।
3. Code → Add file → Create new file দিয়ে ঠিক এই পথ লেখো – `.github/workflows/android.yml`। কিটের একই পথের ফাইলটি Notepad-এ খুলে সম্পূর্ণ লেখা কপি করে সেখানে পেস্ট করো। ডিফল্ট ব্রাঞ্চে Commit changes করো। Windows-এ View → Show → Hidden items চালু করলে .github দেখা যাবে। আগের android.yml থাকলে তার লেখাটি বদলে দাও।
4. GitHub Desktop ব্যবহার করলে আনজিপ করা সব ফাইল ও .github সহ তিনটি ফোল্ডার রিপোর মূল স্তরে কপি করে commit ও push করলেই হবে। তখন ২ ও ৩ নম্বর ধাপ লাগবে না।

## প্রতিবার বিল্ড

1. Code → game code → Add file → Upload files থেকে AI Studio-এর ZIP আপলোড করো। নাম যেকোনো হতে পারে। একটিই ZIP রাখো। পরেরবার একই নামে বদলে দিলে সুবিধা। বড় ZIP হলে GitHub Desktop দিয়ে আনজিপ করা প্রোজেক্ট এই ফোল্ডারে রাখো এবং আগের ZIP সরাও। ZIP থাকলে সেটাই আগে নেওয়া হবে। নিজের বিশ্বস্ত কোড ব্যবহার করো। .env, গোপন কী ও node_modules বাদ দাও।
2. Code → app details খুলে প্রতিটি ফাইলে পেন্সিল চাপো। পুরোনো লেখার জায়গায় শুধু নিজের মান লিখে Commit changes করো।

| ফাইল | উদাহরণ | নিয়ম |
|---|---|---|
| app name.txt | Colour Bus Rush | ফোনে এই নাম দেখাবে |
| package name.txt | com.rajsarkar.colourbusrush | নিজের আলাদা প্যাকেজ দাও। আপডেটে একই রাখো। প্রতিটি অংশ ছোট ইংরেজি অক্ষর দিয়ে শুরু করো। Java keyword এড়াও। |
| version code.txt | 1 | শুধু পূর্ণসংখ্যা ১ থেকে ২১০০০০০০০০ পর্যন্ত ইংরেজি অঙ্কে। আগের প্রকাশিত কোডের চেয়ে বড় দাও। |

3. Actions → Build Android → Run workflow → Run workflow চাপো। আর কোনো তথ্য লাগবে না। আপলোড বা সম্পাদনায় নিজে থেকে বিল্ড চলবে না।
4. রান শেষ হলে Artifacts থেকে Android-রাননম্বর ডাউনলোড করে আনজিপ করো। test.apk ফোনে পরীক্ষার জন্য। নতুন debug key হলে পুরোনো টেস্ট অ্যাপ আনইনস্টল করতে হতে পারে। এতে অ্যাপের ডেটা মুছে যাবে। unsigned.aab সরাসরি Play Store-এ জমা দিও না।
5. version code 1, 2, 3 হলে ফোনে দেখানো version name যথাক্রমে 1.0.0, 1.0.1, 1.0.2 হবে। আগের কিটে 1.0.0 প্রকাশ করলে তার কোড ছিল 1000000। সেক্ষেত্রে পরের কোড অন্তত 1000001 দাও।

## Play Store-এর জন্য ঐচ্ছিক একবারের সেটআপ

আগে প্রকাশিত অ্যাপ হলে সেই অ্যাপের নিবন্ধিত upload key ব্যবহার করো। নতুন অ্যাপের জন্য JDK ইনস্টল করা Windows কম্পিউটারে PowerShell খুলে নতুন ফাইলে কী বানাতে পারো।

```powershell
keytool -genkeypair -keystore upload.jks -storetype JKS -alias upload -keyalg RSA -keysize 2048 -validity 10000
```

প্রশ্নগুলোর উত্তর দাও। শক্তিশালী পাসওয়ার্ড রাখো। কী ফাইল ও পাসওয়ার্ডের নিরাপদ ব্যাকআপ রাখো। একই ফোল্ডারে চালাও।

```powershell
[Convert]::ToBase64String([IO.File]::ReadAllBytes((Resolve-Path .\upload.jks).Path)) | Set-Clipboard
```

GitHub রিপো → Settings → Secrets and variables → Actions → New repository secret দিয়ে চারটি secret আলাদাভাবে যোগ করো।

| Name | Value |
|---|---|
| KEYSTORE_BASE64 | ক্লিপবোর্ড থেকে পেস্ট করো |
| STORE_PASSWORD | keystore পাসওয়ার্ড |
| KEY_ALIAS | upload অথবা পুরোনো alias |
| KEY_PASSWORD | key পাসওয়ার্ড। একই হলে store পাসওয়ার্ড আবার দাও |

কী বা Base64 কখনও রিপোর ফাইলে রেখো না। ক্লিপবোর্ড পরিষ্কার করো। এবার আবার বিল্ড করে Signed-AAB থেকে signed.aab নাও। Play Console-এর অন্যান্য শর্তও পূরণ করতে হবে।

## সমস্যা হলে

Actions-এর লাল ধাপ খুলে প্রথম error দেখো। package.json থাকলে npm run build থেকে dist, build অথবা out ফোল্ডারে index.html তৈরি হতে হবে। একটিমাত্র ওয়েব প্রোজেক্ট রাখো। প্যাকেজ ছাড়া সাধারণ HTML হলে index.html-এর পাশে প্রয়োজনীয় ফাইল রাখো। ব্রাউজারে চলা ফাইলগুলোই Android অ্যাপে যায়। সার্ভার, গোপন Gemini API key, নিজস্ব আইকন, Firebase native config বা AdMob নিজে থেকে যুক্ত হয় না। ডিফল্ট Capacitor আইকন থাকবে। প্রকাশের আগে ফোনে পরীক্ষা করো।
