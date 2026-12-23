import { test, expect } from '@playwright/test';

test('create and inspect a fixture experiment',async({page})=>{
  await page.goto('/');
  await page.getByRole('button',{name:'Experiments',exact:true}).click();
  await expect(page.getByRole('heading',{name:'New experiment'})).toBeVisible();
  await page.getByLabel('Start date',{exact:true}).fill('2024-01-01');
  await page.getByLabel('End date',{exact:true}).fill('2024-01-10');
  await page.getByLabel('Tickets per model per drawing').fill('2');
  await page.getByRole('button',{name:'Preview experiment'}).click();
  await expect(page.locator('.preview-numbers')).toContainText('40');
  await expect(page.getByText('Date-only reconstruction · 0 excluded')).toBeVisible();
  if(process.env.LOTTERY_SCREENSHOT)await page.screenshot({path:process.env.LOTTERY_SCREENSHOT,fullPage:true});
  await page.getByRole('button',{name:'Run experiment'}).click();
  await expect(page.locator('.comparison-table tbody tr')).toHaveCount(4,{timeout:90000});
  await expect(page.getByRole('heading',{name:'White match distribution'})).toBeVisible();
  await expect(page.getByText('5 paired drawings · 10 tickets per model')).toBeVisible();
  const date=page.getByRole('button',{name:'2024-01-01',exact:true});
  await date.focus();await page.keyboard.press('Enter');
  await expect(page.getByText('Actual result',{exact:true})).toBeVisible();
  await expect(page.locator('.prediction-card')).toHaveCount(4);
  await expect(page.locator('.prediction-ticket')).toHaveCount(8);
  await expect(page.locator('.ticket-evaluation')).toHaveCount(8);
  await page.getByRole('button',{name:'Red',exact:true}).click();
  await page.getByRole('button',{name:'Rolling 30',exact:true}).click();
  await expect(page.getByRole('img',{name:'red pool rolling Brier skill for each model'})).toBeVisible();
  await page.setViewportSize({width:390,height:844});
  await expect(page.getByRole('heading',{name:'Experiments',exact:true})).toBeVisible();
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBeTruthy();
});

test('inspect stored comparison from real history',async({page})=>{
  await page.goto('/');
  await page.getByRole('button',{name:'Experiments',exact:true}).click();
  await expect(page.locator('.comparison-table tbody tr')).toHaveCount(4,{timeout:45000});
  await expect(page.getByText('157 paired drawings · 157 tickets per model')).toBeVisible();
  await expect(page.getByRole('heading',{name:'Skill over time'})).toBeVisible();
  await expect(page.locator('.skill-canvas')).toBeVisible();
  // Verify that the data-driven graph was actually drawn.
  await expect.poll(async()=>page.locator('canvas.skill-canvas').evaluate((canvas:HTMLCanvasElement)=>{
    const context=canvas.getContext('2d');
    if(!context)return false;
    return context.getImageData(0,0,canvas.width,canvas.height).data.some((v,i)=>i%4===3&&v>0);
  })).toBeTruthy();
  if(process.env.LOTTERY_SCREENSHOT){
    await page.locator('.experiment-comparison').screenshot({path:process.env.LOTTERY_SCREENSHOT});
  }
  await page.getByRole('button',{name:'2024-01-01',exact:true}).click();
  await expect(page.getByText('Actual result',{exact:true})).toBeVisible();
  await expect(page.locator('.prediction-card')).toHaveCount(4);
  await expect(page.locator('.ticket-evaluation')).toHaveCount(4);
  if(process.env.LOTTERY_EXPERIMENT_DETAIL_SCREENSHOT){
    await page.locator('.replay-detail').screenshot({path:process.env.LOTTERY_EXPERIMENT_DETAIL_SCREENSHOT});
  }
  await page.setViewportSize({width:390,height:844});
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth)).toBeTruthy();
});
