# Deploy the backend on Render

Create a Render Blueprint from this repository and select the branch containing `render.yaml`. For `DJANGO_ALLOWED_HOSTS`, enter the Render service hostname without `https://`. Update it to match the assigned URL if Render adds a suffix. The Blueprint uses Gunicorn and starts the existing loopback-only synthetic provider for the public demo. It keeps the demo catalog independent of the restricted OPIS inputs.

The production settings enable Django's HTTPS redirect. Enable `SPOTTER_TRUST_PROXY_SSL` only behind a trusted proxy that sets the forwarded protocol header itself. The Render Blueprint sets it for Render's HTTPS edge.

## Verify the backend

Send a POST to the service's assigned HTTPS URL. Replace the hostname in this PowerShell example.

```powershell
$body = @{
  start = @{ latitude = 36.154; longitude = -95.9928 }
  finish = @{ latitude = 39.1031; longitude = -84.512 }
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri 'https://YOUR-SERVICE.onrender.com/api/v1/fuel-routes/' -ContentType 'application/json' -Body $body
```

The synthetic example returns `catalog_mode: synthetic`, 620 modeled miles, 12 gallons to buy, and a $36.00 purchase cost. Keep the endpoint's trailing slash. The free instance may take time to wake after inactivity.

For an authorized live deployment, switch `SPOTTER_DEPLOY_SYNTHETIC` to `0` and provide `PILOT_CSV`, `PRICE_CSV`, and `OSRM_URL`. CSV paths must refer to files available on the Render instance. Keep private CSVs outside Git and confirm permission before serving any restricted fuel data through a public API.

When the separate React frontend is deployed, configure Vercel to rewrite `/api/:path*` to `https://YOUR-SERVICE.onrender.com/api/:path*`. The existing relative API request can then stay the same.

## Direct frontend requests

The stateless API accepts cross-origin requests from any origin, including the Vercel frontend. CORS applies to `/api/` and leaves credentialed requests disabled. The Vercel rewrite also works and keeps browser API calls same-origin. Set `DJANGO_ALLOWED_HOSTS` to the Render backend hostname, such as `spotter-assessment-wfb6.onrender.com`, without a scheme or path. CORS does not change Django's host validation.
