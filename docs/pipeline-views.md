# Pipeline list views

Columns for each pipeline are defined in `los/pipelines/views.py`. There is no
self-serve column editing; changing a view is a code change and deploy.

Reviewer queues (e.g. "<Name> - marked for review") are the
`intake_marked_for_review` pipeline filtered by `assigned_reviewer`.

Fields that exist on `Application` can be added to a view with a config change.
Fields that are not tracked (see comments in `los/models/application.py`)
need new data capture before they can be displayed.
