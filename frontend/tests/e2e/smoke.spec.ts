import { expect, test } from '@playwright/test'

test('renders ReviewLens AI foundation shell and handles 404 route', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByRole('heading', { name: 'ReviewLens AI', exact: true })).toBeVisible()
  await expect(page.getByRole('heading', { name: 'Backend Connectivity', exact: true })).toBeVisible()
  await expect(page.getByRole('heading', { name: 'Database Readiness', exact: true })).toBeVisible()
  await expect(
    page.getByRole('heading', { name: 'AI Service Availability', exact: true }),
  ).toBeVisible()
  await expect(page.getByRole('heading', { name: 'AI Model Status', exact: true })).toBeVisible()

  await page.goto('/non-existent-route')
  await expect(page.getByRole('heading', { name: 'Page Not Found', exact: true })).toBeVisible()
})
