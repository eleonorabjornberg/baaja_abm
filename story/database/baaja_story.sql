-- Dedicated story records. Existing schemas, tables, policies and data are outside this migration.
create schema baaja_story;
revoke all on schema baaja_story from public, anon, authenticated;
grant usage on schema baaja_story to authenticated;

create table baaja_story.ai_requests (
  operator_id uuid not null,
  day_utc date not null,
  slot smallint not null check (slot between 1 and 5),
  primary key (operator_id, day_utc, slot)
);
create table baaja_story.approved_comparisons (
  operator_id uuid not null,
  proposal_id uuid not null,
  story text not null check (story in ('pjm', 'permit', 'court', 'grid', 'certainty', 'control', 'supply')),
  reference_case text not null check (length(reference_case) between 1 and 35),
  comparison_case text not null check (length(comparison_case) between 1 and 35),
  approved_at timestamptz not null default now(),
  primary key (operator_id, proposal_id)
);
alter table baaja_story.ai_requests enable row level security;
alter table baaja_story.approved_comparisons enable row level security;
grant select, insert on baaja_story.ai_requests, baaja_story.approved_comparisons to authenticated;
create policy baaja_read_own_usage on baaja_story.ai_requests for select to authenticated
  using (operator_id = (select auth.uid()));
create policy baaja_add_own_usage on baaja_story.ai_requests for insert to authenticated
  with check (operator_id = (select auth.uid()) and day_utc = (now() at time zone 'UTC')::date
             and not coalesce((select (auth.jwt() ->> 'is_anonymous')::boolean), false));
create policy baaja_read_own_comparisons on baaja_story.approved_comparisons for select to authenticated
  using (operator_id = (select auth.uid()));
create policy baaja_add_own_comparisons on baaja_story.approved_comparisons for insert to authenticated
  with check (operator_id = (select auth.uid()) and not coalesce((select (auth.jwt() ->> 'is_anonymous')::boolean), false));

create function public.baaja_story_consume_request()
returns smallint language plpgsql security invoker set search_path = '' as $$
declare
  who uuid := auth.uid();
  today date := (now() at time zone 'UTC')::date;
  position smallint;
  entered smallint;
begin
  if who is null or coalesce((auth.jwt() ->> 'is_anonymous')::boolean, false) then
    raise insufficient_privilege using message = 'Sign in to use the investigator';
  end if;
  for position in 1..5 loop
    insert into baaja_story.ai_requests values (who, today, position)
      on conflict do nothing returning slot into entered;
    if entered is not null then return 5 - entered; end if;
  end loop;
  return -1;
end;
$$;

create function public.baaja_story_approve_comparison(
  proposal uuid, story_id text, from_case text, to_case text
) returns boolean language plpgsql security invoker set search_path = '' as $$
begin
  if auth.uid() is null or coalesce((auth.jwt() ->> 'is_anonymous')::boolean, false) then
    raise insufficient_privilege using message = 'Sign in to approve a comparison';
  end if;
  insert into baaja_story.approved_comparisons(operator_id,proposal_id,story,reference_case,comparison_case)
    values (auth.uid(),proposal,story_id,from_case,to_case) on conflict do nothing;
  return true;
end;
$$;
revoke all on function public.baaja_story_consume_request() from public, anon, authenticated;
revoke all on function public.baaja_story_approve_comparison(uuid,text,text,text) from public, anon, authenticated;
grant execute on function public.baaja_story_consume_request() to authenticated;
grant execute on function public.baaja_story_approve_comparison(uuid,text,text,text) to authenticated;
