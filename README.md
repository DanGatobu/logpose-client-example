# logpose-client-example

A small Python example for the [LogPose](https://logposervices.com) web scraping API. It submits a job, waits for it with long polling, then fetches the JSON result. Standard library only.

```bash
export LOGPOSE_API_KEY=your_key
python logpose_client.py
```

The job flow is: call an endpoint, get a `job_id`, poll `/api/v1/jobs/{id}`, then read `/api/v1/jobs/{id}/result`. Webhooks can replace polling. See the [API docs](https://logposervices.com/docs) for every endpoint (Amazon, eBay, Etsy, Instagram, Zillow, TripAdvisor and more).

You need an API key from your LogPose account.

MIT licence. Made by Cipherzero.
