-- Métré de chantier — base Supabase
-- À coller une fois dans Supabase > SQL Editor > New query > Run.
-- Principe : le propriétaire (toi) possède les projets et seul lui peut les modifier.
-- Les artisans sont membres d'un projet pour UN métier : ils lisent le projet,
-- et ne peuvent qu'ajouter des « retours » de leur propre métier.
-- Le propriétaire intègre ensuite ces retours dans l'appli (seule la partie du métier est reprise).

create table if not exists public.projects (
  id uuid primary key default gen_random_uuid(),
  owner uuid not null references auth.users(id) on delete cascade default auth.uid(),
  title text not null default '',
  data jsonb not null default '{}'::jsonb,       -- le projet complet tel que l'appli le garde
  updated_at timestamptz not null default now()
);

create table if not exists public.project_members (
  project_id uuid not null references public.projects(id) on delete cascade,
  email text not null,                          -- e-mail de l'artisan (connexion par lien magique)
  metier text not null check (metier in ('menuisier','alu','platre','peintre')),
  primary key (project_id, email, metier)
);

create table if not exists public.retours (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  author uuid not null references auth.users(id) default auth.uid(),
  author_email text not null default (auth.jwt() ->> 'email'),
  metier text not null check (metier in ('menuisier','alu','platre','peintre')),
  data jsonb not null,                          -- uniquement les champs du métier
  merged boolean not null default false,
  created_at timestamptz not null default now()
);

create table if not exists public.photos (
  id uuid primary key default gen_random_uuid(),
  project_id uuid not null references public.projects(id) on delete cascade,
  room_id text not null,
  path text not null,                           -- chemin dans le bucket « photos »
  author uuid not null references auth.users(id) default auth.uid(),
  created_at timestamptz not null default now()
);

alter table public.projects enable row level security;
alter table public.project_members enable row level security;
alter table public.retours enable row level security;
alter table public.photos enable row level security;

create or replace function public.is_member(pid uuid, m text default null)
returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from project_members
                 where project_id = pid
                   and lower(email) = lower(auth.jwt() ->> 'email')
                   and (m is null or metier = m));
$$;

-- Projets : le propriétaire fait tout, un membre ne fait que lire.
create policy "projets_proprio" on public.projects for all
  using (owner = auth.uid()) with check (owner = auth.uid());
create policy "projets_lecture_membre" on public.projects for select
  using (public.is_member(id));

-- Membres : gérés par le propriétaire ; un artisan voit ses propres invitations.
create policy "membres_proprio" on public.project_members for all
  using (exists (select 1 from projects p where p.id = project_id and p.owner = auth.uid()))
  with check (exists (select 1 from projects p where p.id = project_id and p.owner = auth.uid()));
create policy "membres_lecture_soi" on public.project_members for select
  using (lower(email) = lower(auth.jwt() ->> 'email'));

-- Retours : un artisan n'ajoute que pour SON métier ; il relit les siens ; le propriétaire voit et marque tout.
create policy "retours_ajout_artisan" on public.retours for insert
  with check (author = auth.uid() and public.is_member(project_id, metier));
create policy "retours_lecture_auteur" on public.retours for select
  using (author = auth.uid());
create policy "retours_proprio" on public.retours for all
  using (exists (select 1 from projects p where p.id = project_id and p.owner = auth.uid()));

-- Photos : propriétaire et membres du projet.
create policy "photos_lecture" on public.photos for select
  using (exists (select 1 from projects p where p.id = project_id and (p.owner = auth.uid() or public.is_member(p.id))));
create policy "photos_ajout" on public.photos for insert
  with check (author = auth.uid() and exists (select 1 from projects p where p.id = project_id and (p.owner = auth.uid() or public.is_member(p.id))));

-- Bucket privé pour les photos (à créer aussi dans Storage si la ligne échoue).
insert into storage.buckets (id, name, public) values ('photos', 'photos', false)
  on conflict (id) do nothing;
create policy "photos_storage_lecture" on storage.objects for select
  using (bucket_id = 'photos' and auth.role() = 'authenticated');
create policy "photos_storage_ajout" on storage.objects for insert
  with check (bucket_id = 'photos' and auth.role() = 'authenticated');
