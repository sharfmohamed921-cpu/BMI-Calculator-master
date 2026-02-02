const express = require('express');
const fs = require('fs');
const path = require('path');
const XLSX = require('xlsx');
const app = express();
const port = 3000;

// Middleware لتحليل JSON
app.use(express.json());

// مسار لحفظ بيانات الـ BMI
app.post('/save-bmi', (req, res) => {
  const data = req.body;

  // إنشاء ملف Excel
  const workbook = XLSX.utils.book_new();
  const worksheet = XLSX.utils.json_to_sheet([data]);
  XLSX.utils.book_append_sheet(workbook, worksheet, 'BMI Data');

  // حفظ الملف في مجلد "data" على الخادم
  const filePath = path.join(__dirname, 'data', 'bmi_data.xlsx');
  XLSX.writeFile(workbook, filePath);

  res.json({ message: 'Data saved successfully!' });
});

// تشغيل الخادم
app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});