# Scienaptic integration

We call Scienaptic's decisions endpoint from `los/integrations/scienaptic/client.py`
and map the response onto `Application` in `mapper.py`.

## API versions
- **v1**: response includes `appId`, `score`, `grade`, `decision`, `reasons`.
- **v2** (current; v1 sunset by vendor): vendor release notes say the
  application identifier field was renamed from `appId` to `applicationRef`.
  `score` and `grade` are unchanged.
