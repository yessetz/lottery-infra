import { defineConfig } from '@playwright/test';
export default defineConfig({testDir:'.',testMatch:'*.spec.ts',timeout:60000,retries:0,workers:1,use:{baseURL:process.env.LOTTERY_WEB_URL??'http://localhost:8082',headless:true,viewport:{width:1440,height:1000}},reporter:'line'});
