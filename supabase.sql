-- Carry : table de synchronisation de la progression (une ligne par compte)
create table if not exists public.progress (
  user_id uuid primary key references auth.users on delete cascade default auth.uid(),
  data jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.progress enable row level security;
drop policy if exists "chacun sa progression" on public.progress;
create policy "chacun sa progression" on public.progress
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);
