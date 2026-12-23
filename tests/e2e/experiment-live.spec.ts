import { test,expect } from '@playwright/test';

test('live Experiments view previews stored history without starting a run',async({page,request})=>{
  const before=await (await request.get('/api/v1/games/powerball/replays')).json();
  await page.goto('/');
  await page.getByRole('button',{name:'Experiments',exact:true}).click();
  await expect(page.getByRole('heading',{name:'New experiment'})).toBeVisible();
  await page.getByRole('button',{name:'Preview experiment'}).click();
  await expect(page.locator('.preview-numbers')).toContainText('157',{timeout:15000});
  await expect(page.locator('.preview-numbers')).toContainText('628');
  const after=await (await request.get('/api/v1/games/powerball/replays')).json();
  expect(after.data_mode).toBe('live');
  expect(after.items.map((r:{run_id:number})=>r.run_id)).toEqual(before.items.map((r:{run_id:number})=>r.run_id));
});
