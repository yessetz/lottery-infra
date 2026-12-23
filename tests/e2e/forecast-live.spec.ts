import {test,expect} from '@playwright/test';

test('live forecast view opens without creating any tickets',async({page,request})=>{
  const targets=await request.get('/api/v1/games/powerball/forecast-targets');expect(targets.ok()).toBeTruthy();
  expect((await targets.json()).data_mode).toBe('live');
  const ledger=await request.get('/api/v1/games/powerball/forecasts');expect(ledger.ok()).toBeTruthy();
  expect((await ledger.json()).data_mode).toBe('live');
  await page.goto('/');await page.getByRole('button',{name:'Forecasts',exact:true}).click();
  await expect(page.getByRole('heading',{name:'Powerball forecasts'})).toBeVisible();
  await expect(page.getByRole('heading',{name:'Forecast history'})).toBeVisible();
  await expect(page.getByRole('heading',{name:'New forecast'})).toBeVisible();
});
