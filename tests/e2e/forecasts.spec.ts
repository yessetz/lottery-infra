import {test,expect} from '@playwright/test';

test('lock manual and generated forecasts',async({page})=>{
  await page.goto('/');
  await page.getByRole('button',{name:'Forecasts',exact:true}).click();
  await expect(page.getByRole('heading',{name:'Powerball forecasts'})).toBeVisible();
  await page.getByLabel('Target drawing').selectOption('2026-12-19');
  await page.getByLabel('Label (optional)').fill('Fixture prediction');
  for(const [index,number] of [4,12,24,42,61].entries())await page.getByLabel(`Ticket 1 white ${index+1}`).fill(String(number));
  await page.getByLabel('Ticket 1 red').fill('9');
  await page.getByRole('button',{name:'Lock forecast',exact:true}).click();
  const manual=page.locator('.forecast-card').filter({hasText:'Fixture prediction'});
  await expect(manual).toBeVisible();await expect(manual.getByText('Awaiting result').first()).toBeVisible();
  await page.getByLabel('Seeded random generator').check();
  await page.getByLabel('Label (optional)').fill('Seeded fixture');
  await page.getByLabel('Ticket count').fill('2');
  await page.getByLabel('Seed (optional)').fill('42');
  await page.getByRole('button',{name:'Generate and lock forecast'}).click();
  const generated=page.locator('.forecast-card').filter({hasText:'Seeded fixture'});
  await expect(generated).toBeVisible({timeout:45000});await expect(generated.getByText('Awaiting result').first()).toBeVisible();
  await expect(generated.locator('.forecast-ticket')).toHaveCount(2);
  if(process.env.LOTTERY_SCREENSHOT)await page.screenshot({path:process.env.LOTTERY_SCREENSHOT,fullPage:true});
});

test('display scored and corrected forecasts',async({page})=>{
  await page.goto('/');await page.getByRole('button',{name:'Forecasts',exact:true}).click();
  const manual=page.locator('.forecast-card').filter({hasText:'Fixture prediction'});
  await expect(manual.getByText('Evaluated',{exact:true})).toBeVisible({timeout:45000});
  await expect(manual.getByText('83.33%',{exact:true}).first()).toBeVisible();
  await expect(manual.getByText('4/5 white · Red hit')).toBeVisible();
  const history=manual.getByText('Ticket 1 evaluation history (2)',{exact:true});await history.focus();await page.keyboard.press('Enter');
  await expect(manual.getByText('66.67%',{exact:true})).toBeVisible();
  const generated=page.locator('.forecast-card').filter({hasText:'Seeded fixture'});
  await expect(generated.locator('.forecast-ticket')).toHaveCount(2);
  await expect(generated.getByText('Mean ticket match')).toBeVisible();
  if(process.env.LOTTERY_SCREENSHOT)await page.screenshot({path:process.env.LOTTERY_SCREENSHOT,fullPage:true});
  await page.setViewportSize({width:390,height:844});
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBeTruthy();
});
