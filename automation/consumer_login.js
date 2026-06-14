const { chromium } = require('playwright');
const readline = require('readline');

function waitForEnter(message) {
  return new Promise((resolve) => {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });

    rl.question(message, () => {
      rl.close();
      resolve();
    });
  });
}

(async () => {
  try {
    const browser = await chromium.launch({
      headless: false,
      slowMo: 1000
    });

    const page = await browser.newPage();

    await page.goto(
      'https://consumer.pmsuryaghar.gov.in/consumer/#/login',
      { waitUntil: 'networkidle' }
    );

    console.log('Page Loaded');

    // Mobile Number
    await page.getByRole('spinbutton', {
      name: 'Enter Mobile Number'
    }).fill('7877767521');

    // Checkbox
    await page.locator('.p-checkbox-box').click();

    console.log('\nCaptcha manually enter karo.');

    await waitForEnter(
      'Captcha bharne ke baad ENTER press karo: '
    );

    // Verify Mobile
    await page.getByRole('button', {
      name: 'Verify'
    }).click();

    console.log('Verify button clicked.');

    // Mobile OTP Manual
    await waitForEnter(
      '\nMobile OTP bharne ke baad ENTER press karo: '
    );

    // Login
    await page.getByRole('button', {
      name: /Login/i
    }).click();

    console.log('Login clicked.');

    // Profile Form Wait
    await page.getByRole('textbox', {
      name: 'Name*'
    }).waitFor({
      state: 'visible',
      timeout: 30000
    });

    console.log('Profile form opened.');

    // Name
    await page.getByRole('textbox', {
      name: 'Name*'
    }).fill('Sandeep Jha');

    // Email
    await page.getByRole('textbox', {
      name: 'Email'
    }).fill('your_email@gmail.com');

    // Address
    await page.getByRole('textbox', {
      name: 'Communication Address'
    }).fill('Agra, Uttar Pradesh');

    // State
    await page.getByRole('combobox', {
      name: 'Select State'
    }).click();

    await page.getByRole('option', {
      name: 'UTTAR PRADESH'
    }).click();

    // District
    await page.getByRole('combobox', {
      name: 'Select District'
    }).click();

    await page.getByText('Agra', {
      exact: true
    }).click();

    // Pin Code
    await page.getByRole('spinbutton', {
      name: 'Enter Pin Code'
    }).fill('282001');

    console.log('Profile details filled.');

    // First Save
    await page.locator('div').filter({
      hasText: /^Save$/
    }).click();

    console.log('First Save clicked.');

    // Get OTP
    await page.getByRole('button', {
      name: 'Get OTP'
    }).waitFor({
      state: 'visible',
      timeout: 30000
    });

    await page.getByRole('button', {
      name: 'Get OTP'
    }).click();

    console.log('Email OTP sent.');

    // Email OTP Manual
    await waitForEnter(
      '\nEmail OTP fill karne ke baad ENTER press karo: '
    );

    // Verify Email OTP
    await page.getByText('Verify').click();

    console.log('Email OTP verified.');

    await page.waitForTimeout(2000);

    // Final Save
    await page.getByRole('button', {
      name: 'Save'
    }).click();

    console.log('Final Save clicked.');

    // Vendor Selection Popup
    await page.getByRole('button', {
      name: 'Yes'
    }).waitFor({
      state: 'visible',
      timeout: 30000
    });

    await page.getByRole('button', {
      name: 'Yes'
    }).click();

    console.log('Vendor = YES selected.');

    await page.waitForLoadState('networkidle');

    console.log('\nProcess completed successfully.');
    console.log('Current URL:', page.url());

    // Next page inspect karne ke liye
    await page.pause();

  } catch (err) {
    console.error('\nERROR OCCURRED:\n');
    console.error(err);
  }
})();